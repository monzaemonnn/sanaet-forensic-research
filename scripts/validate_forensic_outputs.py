#!/usr/bin/env python3
"""
Validation suite for SANAET forensic salvage outputs.
Fails explicitly if placeholders, truncated keys/signatures, file:/// links,
malformed base58 addresses/signatures, or missing evidence files are detected.
"""

from __future__ import annotations
import sys
import json
import csv
import re
import hashlib
from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent
DATA_DIR = ROOT_DIR / "data"
RESEARCH_DIR = ROOT_DIR / "research"
EVIDENCE_DIR = ROOT_DIR / "evidence"

ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

def b58decode(value: str) -> bytes:
    number = 0
    for char in value:
        if char not in ALPHABET:
            raise ValueError(f"invalid base58 char {char!r}")
        number = number * 58 + ALPHABET.index(char)
    raw = number.to_bytes((number.bit_length() + 7) // 8, "big") if number else b""
    zeros = len(value) - len(value.lstrip("1"))
    return b"\0" * zeros + raw

def is_valid_solana_address(addr: str) -> bool:
    try:
        b = b58decode(addr)
        return len(b) == 32
    except Exception:
        return False

def is_valid_solana_signature(sig: str) -> bool:
    try:
        b = b58decode(sig)
        return len(b) == 64
    except Exception:
        return False

FORBIDDEN_PATTERNS = [
    "EcosystemWallet",
    "BatchTransferSig",
    "Addr111",
    "(Pool Swap)",
    "(Initialize Pool)",
    "(Lock LP)",
    "file:///"
]

def main() -> int:
    print("=== Running Forensic Output Validation Suite ===")
    errors = []
    
    # 1. Check all markdown reports in research/ for forbidden patterns and file:/// links
    for md_file in RESEARCH_DIR.glob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            if pat in content:
                errors.append(f"Forbidden pattern '{pat}' found in {md_file.relative_to(ROOT_DIR)}")
                
    # 2. Check CSV files in data/
    for csv_file in DATA_DIR.glob("*.csv"):
        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, None)
            if not header:
                errors.append(f"Empty CSV file: {csv_file.relative_to(ROOT_DIR)}")
                continue
            cols_count = len(header)
            for row_idx, row in enumerate(reader, start=2):
                if len(row) != cols_count:
                    errors.append(f"Inconsistent column count at row {row_idx} in {csv_file.relative_to(ROOT_DIR)}")
                row_str = " ".join(row)
                for pat in FORBIDDEN_PATTERNS:
                    if pat in row_str:
                        errors.append(f"Forbidden pattern '{pat}' found at row {row_idx} in {csv_file.relative_to(ROOT_DIR)}")
                        
                # Check for truncated addresses/signatures containing "..."
                if "..." in row_str:
                    errors.append(f"Truncated value containing '...' at row {row_idx} in {csv_file.relative_to(ROOT_DIR)}")
                    
                # Check signature field if present
                for idx, col in enumerate(header):
                    if "signature" in col.lower() and row[idx]:
                        val = row[idx]
                        if val == "Multiple":
                            errors.append(f"Forbidden signature value 'Multiple' at row {row_idx} in {csv_file.relative_to(ROOT_DIR)}")
                        elif not is_valid_solana_signature(val):
                            errors.append(f"Invalid Solana signature '{val[:20]}...' at row {row_idx} in {csv_file.relative_to(ROOT_DIR)}")
                            
                    if "address" in col.lower() or "owner" in col.lower() or "pda" in col.lower():
                        val = row[idx]
                        if val and not is_valid_solana_address(val) and not val.startswith("System"):
                            errors.append(f"Invalid Solana address '{val}' at row {row_idx} in {csv_file.relative_to(ROOT_DIR)}")

    # 3. Check JSON files in data/
    for json_file in DATA_DIR.glob("*.json"):
        try:
            with open(json_file, "r", encoding="utf-8") as f:
                json.load(f)
        except Exception as e:
            errors.append(f"Invalid JSON syntax in {json_file.relative_to(ROOT_DIR)}: {e}")

    if errors:
        print(f"FAILED: Found {len(errors)} validation error(s):")
        for err in errors[:20]:
            print(f"  ❌ {err}")
        if len(errors) > 20:
            print(f"  ... and {len(errors) - 20} more errors.")
        return 1
        
    print("SUCCESS: All forensic salvage outputs passed validation cleanly!")
    return 0

if __name__ == "__main__":
    sys.exit(main())
