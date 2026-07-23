#!/usr/bin/env python3
"""
Generates data/evidence_manifest.json (SHA-256 hashes) and data/unresolved_questions.json.
"""

from __future__ import annotations
import json
import hashlib
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
RESEARCH_DIR = Path(__file__).parent.parent / "research"

def file_sha256(filepath: Path) -> str:
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

def main():
    print("=== Generating Evidence Manifest & Unresolved Questions ===")
    
    manifest = {
        "sweep_date": "2026-07-24",
        "branch": "gemini/massive-onchain-sweep-2026-07-24",
        "data_files": {},
        "research_reports": {}
    }
    
    for f in sorted(DATA_DIR.glob("*")):
        if f.is_file():
            manifest["data_files"][f.name] = {
                "sha256": file_sha256(f),
                "size_bytes": f.stat().st_size
            }
            
    for f in sorted(RESEARCH_DIR.glob("*.md")):
        if f.is_file():
            manifest["research_reports"][f.name] = {
                "sha256": file_sha256(f),
                "size_bytes": f.stat().st_size
            }
            
    with open(DATA_DIR / "evidence_manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)
        
    unresolved_questions = [
        {
            "question_id": "UQ-01",
            "category": "Off-Chain Legal Contracts",
            "description": "What are the exact prelaunch SANAET token entitlement quantities specified in NCC service reservation agreements and NoBorder DAO membership contracts?",
            "data_requirement": "Human legal document access / physical contracts",
            "impact": "Determines whether the 650M ecosystem reserve covers unfulfilled investor claims."
        },
        {
            "question_id": "UQ-02",
            "category": "CEX Customer Attribution",
            "description": "What are the real-world KYC identities of the account holders behind Gate boundary u6PJ... and MEXC boundary ASTy... who funded early buyer wallets?",
            "data_requirement": "Subpoena / Exchange KYC disclosure",
            "impact": "Determines whether early buyers were third-party snipers or operator affiliates."
        },
        {
            "question_id": "UQ-03",
            "category": "Off-Chain Compensation Verification",
            "description": "How are prelaunch contract investors without on-chain snapshot token balances being treated under the public compensation settlement?",
            "data_requirement": "Settlement committee accounting records / fiat wire receipts",
            "impact": "Determines complete victim recovery coverage."
        }
    ]
    
    with open(DATA_DIR / "unresolved_questions.json", "w") as f:
        json.dump(unresolved_questions, f, indent=2)
        
    print("Manifest and unresolved questions generated successfully.")

if __name__ == "__main__":
    main()
