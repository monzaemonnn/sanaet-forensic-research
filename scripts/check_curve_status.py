#!/usr/bin/env python3
"""Check whether Solana addresses decode to Ed25519 curve points."""

from __future__ import annotations

import argparse

ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
P = 2**255 - 19
D = (-121665 * pow(121666, P - 2, P)) % P
I = pow(2, (P - 1) // 4, P)


def b58decode(value: str) -> bytes:
    number = 0
    for char in value:
        try:
            number = number * 58 + ALPHABET.index(char)
        except ValueError as exc:
            raise ValueError(f"invalid base58 character: {char!r}") from exc
    raw = number.to_bytes((number.bit_length() + 7) // 8, "big") if number else b""
    zeros = len(value) - len(value.lstrip("1"))
    return b"\0" * zeros + raw


def is_on_curve(address: str) -> bool:
    encoded = b58decode(address)
    if len(encoded) != 32:
        return False
    y = int.from_bytes(encoded, "little") & ((1 << 255) - 1)
    if y >= P:
        return False
    y2 = y * y % P
    u = (y2 - 1) % P
    v = (D * y2 + 1) % P
    x2 = u * pow(v, P - 2, P) % P
    x = pow(x2, (P + 3) // 8, P)
    if (x * x - x2) % P:
        x = x * I % P
    return (x * x - x2) % P == 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("addresses", nargs="+")
    args = parser.parse_args()
    for address in args.addresses:
        print(f"{address}\t{'on-curve' if is_on_curve(address) else 'off-curve'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
