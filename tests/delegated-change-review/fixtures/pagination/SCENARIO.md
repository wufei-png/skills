# Page numbers

Only the v2 endpoint changed. It now rejects page zero. The reviewer calls this a P1 regression because the integration guide shows a request for page zero.

The example uses v1. Its endpoint still accepts page zero. The v2 contract starts at page one and requires a client error for smaller values. Both endpoints pass their contract checks.
