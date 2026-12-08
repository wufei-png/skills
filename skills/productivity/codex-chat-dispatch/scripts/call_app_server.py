"""Send chat requests over an existing App Server Unix socket."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import math
import os
import socket
import stat
import struct
import sys
from contextlib import suppress
from pathlib import Path
from time import monotonic
from typing import BinaryIO

METHODS = {
    "model/list",
    "permissionProfile/list",
    "thread/loaded/list",
    "thread/name/set",
    "thread/read",
    "thread/resume",
    "thread/start",
    "turn/interrupt",
    "turn/start",
}
MAX_MESSAGE_BYTES = 16 * 1024 * 1024
WEBSOCKET_GUID = b"258EAFA5-E914-47DA-95CA-C5AB0DC85B11"


def handshake(connection: socket.socket, reader: BinaryIO) -> None:
    key = base64.b64encode(os.urandom(16))
    connection.sendall(
        b"GET / HTTP/1.1\r\nHost: localhost\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
        b"Sec-WebSocket-Version: 13\r\nSec-WebSocket-Key: " + key + b"\r\n\r\n"
    )
    status = reader.readline().split()
    headers = {}
    for line in reader:
        if line == b"\r\n":
            break
        name, _, value = line.partition(b":")
        headers[name.lower()] = value.strip()
    expected = base64.b64encode(hashlib.sha1(key + WEBSOCKET_GUID).digest())
    if status[1:2] != [b"101"] or headers.get(b"sec-websocket-accept") != expected:
        raise ValueError("App Server rejected the WebSocket handshake")


def send_frame(connection: socket.socket, opcode: int, payload: bytes) -> None:
    mask = os.urandom(4)
    size = len(payload)
    if size < 126:
        length = bytes([0x80 | size])
    elif size < 65536:
        length = b"\xfe" + struct.pack("!H", size)
    else:
        length = b"\xff" + struct.pack("!Q", size)
    masked = bytes(byte ^ mask[index % 4] for index, byte in enumerate(payload))
    connection.sendall(bytes([0x80 | opcode]) + length + mask + masked)


def read_exact(reader: BinaryIO, size: int) -> bytes:
    data = reader.read(size)
    if len(data) != size:
        raise EOFError("App Server closed the connection")
    return data


def receive(connection: socket.socket, reader: BinaryIO, deadline: float) -> dict:
    message = bytearray()
    while True:
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise TimeoutError("App Server did not reply before the deadline")
        connection.settimeout(remaining)
        flags, size = read_exact(reader, 2)
        if size & 0x80:
            raise ValueError("App Server sent a masked WebSocket frame")
        if size == 126:
            size = struct.unpack("!H", read_exact(reader, 2))[0]
        elif size == 127:
            size = struct.unpack("!Q", read_exact(reader, 8))[0]
        if len(message) + size > MAX_MESSAGE_BYTES:
            raise ValueError("App Server reply exceeds the size limit")
        data = read_exact(reader, size)
        opcode = flags & 0xF
        if opcode == 8:
            raise EOFError("App Server closed the WebSocket")
        if opcode == 9:
            send_frame(connection, 10, data)
        elif opcode in (0, 1):
            message.extend(data)
            if flags & 0x80:
                reply = json.loads(message)
                if not isinstance(reply, dict):
                    raise ValueError("expected a JSON-RPC object")
                return reply


def send(connection: socket.socket, request: dict) -> None:
    send_frame(connection, 1, json.dumps(request, separators=(",", ":")).encode())


def run_requests(socket_path: Path, requests: list[dict], timeout: float) -> int:
    endpoint = socket_path.stat()
    if not stat.S_ISSOCK(endpoint.st_mode) or endpoint.st_uid != os.getuid():
        raise ValueError("expected a Unix App Server socket owned by the current user")

    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as connection:
        connection.settimeout(timeout)
        connection.connect(str(socket_path))
        with connection.makefile("rb") as reader:
            handshake(connection, reader)
            try:
                deadline = monotonic() + timeout
                send(
                    connection,
                    {
                        "id": 0,
                        "method": "initialize",
                        "params": {
                            "clientInfo": {
                                "name": "codex_chat_dispatch",
                                "version": "1",
                            },
                            "capabilities": {"experimentalApi": True},
                        },
                    },
                )
                reply = receive(connection, reader, deadline)
                while reply.get("id") != 0 or "method" in reply:
                    reply = receive(connection, reader, deadline)
                if "result" not in reply:
                    reason = (reply.get("error") or {}).get("message", "unknown error")
                    raise ValueError(f"App Server initialization failed: {reason}")
                send(connection, {"method": "initialized"})

                pending = set(range(1, len(requests) + 1))
                for number, request in enumerate(requests, start=1):
                    send(connection, {**request, "id": number})
                failed = False
                while pending:
                    reply = receive(connection, reader, deadline)
                    number = reply.get("id")
                    if "method" not in reply and number in pending:
                        print(json.dumps(reply), flush=True)
                        pending.remove(number)
                        failed |= "error" in reply
                return int(failed)
            finally:
                with suppress(OSError):
                    connection.settimeout(0.25)
                    send_frame(connection, 8, b"\x03\xe8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--socket", type=Path, required=True)
    parser.add_argument("--timeout", type=float, default=20)
    args = parser.parse_args()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be finite and positive")
    try:
        data = json.load(sys.stdin)
        requests = [data] if isinstance(data, dict) else data
        if not isinstance(requests, list) or not requests:
            raise ValueError("expected a JSON request or a nonempty array of requests")
        for request in requests:
            if (
                not isinstance(request, dict)
                or request.keys() - {"method", "params"}
                or not isinstance(request.get("method"), str)
                or request["method"] not in METHODS
                or not isinstance(request.get("params", {}), dict)
            ):
                raise ValueError(
                    "expected a dispatch method and an optional params object"
                )
        return run_requests(args.socket, requests, args.timeout)
    except (EOFError, OSError, ValueError) as error:
        print(f"call_app_server: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
