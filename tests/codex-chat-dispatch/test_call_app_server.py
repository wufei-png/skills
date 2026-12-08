from __future__ import annotations

import base64
import hashlib
import json
import socket
import struct
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "skills/productivity/codex-chat-dispatch/scripts/call_app_server.py"
)


def read_request(reader):
    flags, size = reader.read(2)
    assert flags == 0x81 and size & 0x80
    size &= 0x7F
    if size == 126:
        size = struct.unpack("!H", reader.read(2))[0]
    elif size == 127:
        size = struct.unpack("!Q", reader.read(8))[0]
    mask = reader.read(4)
    return json.loads(
        bytes(byte ^ mask[i % 4] for i, byte in enumerate(reader.read(size)))
    )


def server_frame(opcode, data):
    assert len(data) < 126
    return bytes([opcode, len(data)]) + data


def serve(listener, count, respond):
    connection, _ = listener.accept()
    with connection, connection.makefile("rb") as reader:
        connection.settimeout(5)
        assert reader.readline() == b"GET / HTTP/1.1\r\n"
        headers = {}
        for line in reader:
            if line == b"\r\n":
                break
            name, _, value = line.partition(b":")
            headers[name.lower()] = value.strip()
        accept = base64.b64encode(
            hashlib.sha1(
                headers[b"sec-websocket-key"] + b"258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
            ).digest()
        )
        connection.sendall(
            b"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
            b"Sec-WebSocket-Accept: " + accept + b"\r\n\r\n"
        )
        assert read_request(reader)["method"] == "initialize"
        connection.sendall(server_frame(0x81, b'{"id":0,"result":{}}'))
        assert read_request(reader) == {"method": "initialized"}
        requests = [read_request(reader) for _ in range(count)]
        respond(connection, reader)
        return requests


@unittest.skipUnless(hasattr(socket, "AF_UNIX"), "requires Unix sockets")
class AppServerClientTest(unittest.TestCase):
    def exchange(self, requests, respond):
        with (
            tempfile.TemporaryDirectory(prefix="rpc-") as temporary,
            socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as listener,
            ThreadPoolExecutor(max_workers=1) as executor,
        ):
            path = Path(temporary) / "rpc.sock"
            listener.settimeout(5)
            listener.bind(str(path))
            listener.listen()
            count = 1 if isinstance(requests, dict) else len(requests)
            observed = executor.submit(serve, listener, count, respond)
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--socket", str(path), "--timeout", "5"],
                input=json.dumps(requests),
                capture_output=True,
                text=True,
                timeout=8,
                check=False,
            )
            return result, observed.result(timeout=5)

    def test_send_a_single_request(self):
        request = {
            "method": "turn/start",
            "params": {
                "threadId": "one",
                "input": [{"type": "text", "text": "请核对项目的当前状态。"}],
            },
        }

        def respond(connection, _reader):
            connection.sendall(server_frame(0x81, b'{"id":1,"result":{"turn":"one"}}'))

        result, observed = self.exchange(request, respond)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(observed, [{**request, "id": 1}])
        self.assertEqual(json.loads(result.stdout)["id"], 1)

    def test_requests_preserve_input_and_explicit_settings(self):
        first = {
            "threadId": "one",
            "input": [{"type": "text", "text": "请核对项目的当前状态。"}],
        }
        second = {
            "threadId": "two",
            "input": [{"type": "text", "text": "Another task"}],
            "permissions": ":workspace",
            "approvalPolicy": "on-request",
        }
        requests = [
            {"method": "turn/start", "params": params} for params in (first, second)
        ]

        def respond(connection, reader):
            connection.sendall(
                server_frame(0x81, b'{"method":"turn/started","params":{}}')
                + server_frame(0x81, b'{"id":2,"result":{"turn":"two"}}')
                + server_frame(0x01, b'{"id":1,')
                + server_frame(0x89, b"ping")
                + server_frame(0x80, b'"result":{"turn":"one"}}')
            )
            self.assertEqual(reader.read(2), b"\x8a\x84")
            mask = reader.read(4)
            pong = bytes(byte ^ mask[i] for i, byte in enumerate(reader.read(4)))
            self.assertEqual(pong, b"ping")

        result, observed = self.exchange(requests, respond)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            observed, [{**entry, "id": i} for i, entry in enumerate(requests, 1)]
        )
        self.assertEqual(
            [json.loads(line)["id"] for line in result.stdout.splitlines()], [2, 1]
        )

    def test_disconnect_retains_the_acknowledged_reply(self):
        requests = [{"method": "thread/start", "params": {}} for _ in range(2)]

        def respond(connection, _reader):
            connection.sendall(
                server_frame(0x81, b'{"id":1,"result":{"thread":{"id":"one"}}}')
                + server_frame(0x88, b"\x03\xe8")
            )

        result, observed = self.exchange(requests, respond)
        self.assertEqual(result.returncode, 1)
        self.assertEqual([request["id"] for request in observed], [1, 2])
        self.assertEqual(json.loads(result.stdout)["result"]["thread"]["id"], "one")
        self.assertIn("closed the WebSocket", result.stderr)


if __name__ == "__main__":
    unittest.main()
