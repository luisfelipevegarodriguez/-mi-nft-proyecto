#!/usr/bin/env python3
"""Withdraw guardian deliberately disabled.

This entry point performs no network access, reads no credentials, and cannot
construct, sign, or broadcast transactions. Any future withdrawal capability
must be implemented as a separately reviewed, explicitly human-controlled
process; an LLM response is never authorization.
"""

import sys

BLOCKED_EXIT_CODE = 2
BLOCKED_MESSAGE = (
    "BLOQUEADO (FAIL-CLOSED): withdraw_guardian está desactivado; "
    "no se conectará a la red ni se firmarán o transmitirán transacciones."
)


def main() -> int:
    print(BLOCKED_MESSAGE, file=sys.stderr)
    return BLOCKED_EXIT_CODE


if __name__ == "__main__":
    raise SystemExit(main())
