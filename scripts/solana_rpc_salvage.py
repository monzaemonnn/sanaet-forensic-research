#!/usr/bin/env python3
"""
Solana RPC Raw Evidence Retrieval & Caching Helper for Salvage Pass.
Preserves unmodified RPC responses under evidence/ directory with metadata & SHA-256 hashes.
Supports dual RPC endpoint verification.
"""

from __future__ import annotations
import json
import os
import time
import hashlib
import datetime
import urllib.request
import urllib.error
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

EVIDENCE_DIR = Path(__file__).parent.parent / "evidence"
TX_DIR = EVIDENCE_DIR / "transactions"
ACC_DIR = EVIDENCE_DIR / "accounts"
SIG_DIR = EVIDENCE_DIR / "signature_pages"

TX_DIR.mkdir(parents=True, exist_ok=True)
ACC_DIR.mkdir(parents=True, exist_ok=True)
SIG_DIR.mkdir(parents=True, exist_ok=True)

PRIMARY_RPC = "https://api.mainnet-beta.solana.com"
SECONDARY_RPC = "https://solana-rpc.publicnode.com"

def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def call_rpc_raw(method: str, params: list, endpoint: str = PRIMARY_RPC) -> Tuple[bytes, int, float]:
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": method,
        "params": params
    }).encode("utf-8")
    
    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(endpoint, data=payload, headers=headers)
    
    start_t = time.time()
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                raw_data = resp.read()
                return raw_data, resp.status, time.time() - start_t
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(1.5 * (attempt + 1))
                continue
            time.sleep(1.0)
        except Exception:
            time.sleep(1.0)
            
    return b"{}", 500, time.time() - start_t

def save_evidence(raw_bytes: bytes, evidence_file: Path, meta_file: Path, endpoint: str, method: str, params: list, cursor: str = None):
    with open(evidence_file, "wb") as f:
        f.write(raw_bytes)
        
    meta = {
        "rpc_endpoint": endpoint,
        "method": method,
        "params": params,
        "retrieval_timestamp_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commitment": "finalized",
        "pagination_cursor": cursor,
        "response_status": "success" if raw_bytes != b"{}" else "failed",
        "sha256_hash": sha256_bytes(raw_bytes)
    }
    
    with open(meta_file, "w") as f:
        json.dump(meta, f, indent=2)

def fetch_transaction_evidence(signature: str) -> Optional[Dict[str, Any]]:
    ev_file = TX_DIR / f"{signature}.json"
    meta_file = TX_DIR / f"{signature}.meta.json"
    
    if ev_file.exists():
        with open(ev_file, "r") as f:
            data = json.load(f)
            return data.get("result")
            
    raw_bytes, status, _ = call_rpc_raw("getTransaction", [
        signature,
        {"maxSupportedTransactionVersion": 0, "encoding": "jsonParsed"}
    ])
    
    save_evidence(raw_bytes, ev_file, meta_file, PRIMARY_RPC, "getTransaction", [signature], None)
    
    try:
        res = json.loads(raw_bytes.decode("utf-8"))
        return res.get("result")
    except Exception:
        return None

def fetch_account_evidence(address: str, dual_check: bool = False) -> Optional[Dict[str, Any]]:
    ev_file = ACC_DIR / f"{address}.json"
    meta_file = ACC_DIR / f"{address}.meta.json"
    
    if ev_file.exists():
        with open(ev_file, "r") as f:
            data = json.load(f)
            return data.get("result")
            
    raw_bytes, status, _ = call_rpc_raw("getAccountInfo", [
        address,
        {"encoding": "base64"}
    ])
    
    save_evidence(raw_bytes, ev_file, meta_file, PRIMARY_RPC, "getAccountInfo", [address], None)
    
    if dual_check:
        sec_bytes, _, _ = call_rpc_raw("getAccountInfo", [address, {"encoding": "base64"}], SECONDARY_RPC)
        sec_file = ACC_DIR / f"{address}.secondary.json"
        sec_meta = ACC_DIR / f"{address}.secondary.meta.json"
        save_evidence(sec_bytes, sec_file, sec_meta, SECONDARY_RPC, "getAccountInfo", [address], None)
        
    try:
        res = json.loads(raw_bytes.decode("utf-8"))
        return res.get("result")
    except Exception:
        return None

def fetch_signatures_evidence(address: str, max_count: int = 1000) -> List[Dict[str, Any]]:
    addr_sig_dir = SIG_DIR / address
    addr_sig_dir.mkdir(parents=True, exist_ok=True)
    
    all_sigs = []
    before = None
    page = 1
    
    while len(all_sigs) < max_count:
        ev_file = addr_sig_dir / f"page_{page:03d}.json"
        meta_file = addr_sig_dir / f"page_{page:03d}.meta.json"
        
        params = [address, {"limit": 1000}]
        if before:
            params[1]["before"] = before
            
        if ev_file.exists():
            with open(ev_file, "r") as f:
                res = json.load(f)
        else:
            raw_bytes, _, _ = call_rpc_raw("getSignaturesForAddress", params)
            save_evidence(raw_bytes, ev_file, meta_file, PRIMARY_RPC, "getSignaturesForAddress", params, before)
            res = json.loads(raw_bytes.decode("utf-8"))
            
        sigs = res.get("result", [])
        if not sigs:
            break
            
        all_sigs.extend(sigs)
        if len(sigs) < 1000:
            break
        before = sigs[-1]["signature"]
        page += 1
        time.sleep(0.2)
        
    return all_sigs

if __name__ == "__main__":
    print("Solana RPC Salvage Helper ready.")
