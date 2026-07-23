#!/usr/bin/env python3
"""
Solana RPC helper script with local caching and retries.
Confined strictly to workspace data caching.
"""

from __future__ import annotations
import json
import os
import time
import urllib.request
import urllib.error
from pathlib import Path
from typing import Any, Dict, List, Optional

CACHE_DIR = Path(__file__).parent.parent / ".cache"
TX_CACHE_DIR = CACHE_DIR / "txs"
SIGNATURES_CACHE_DIR = CACHE_DIR / "signatures"
ACCOUNTS_CACHE_DIR = CACHE_DIR / "accounts"

TX_CACHE_DIR.mkdir(parents=True, exist_ok=True)
SIGNATURES_CACHE_DIR.mkdir(parents=True, exist_ok=True)
ACCOUNTS_CACHE_DIR.mkdir(parents=True, exist_ok=True)

RPC_ENDPOINTS = [
    "https://api.mainnet-beta.solana.com",
]

def call_rpc(method: str, params: list, endpoint_idx: int = 0) -> Dict[str, Any]:
    url = RPC_ENDPOINTS[endpoint_idx % len(RPC_ENDPOINTS)]
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": method,
        "params": params
    }).encode("utf-8")
    
    headers = {"Content-Type": "application/json"}
    req = urllib.request.Request(url, data=payload, headers=headers)
    
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                res = json.loads(resp.read().decode("utf-8"))
                if "error" in res:
                    err = res["error"]
                    if isinstance(err, dict) and err.get("code") == -32005: # Rate limit
                        time.sleep(1.0 * (attempt + 1))
                        continue
                return res
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(1.5 * (attempt + 1))
                continue
            time.sleep(1.0)
        except Exception as e:
            time.sleep(1.0)
            
    return {}

def get_transaction(signature: str) -> Optional[Dict[str, Any]]:
    cache_file = TX_CACHE_DIR / f"{signature}.json"
    if cache_file.exists():
        try:
            with open(cache_file, "r") as f:
                return json.load(f)
        except Exception:
            pass
            
    res = call_rpc("getTransaction", [
        signature,
        {"maxSupportedTransactionVersion": 0, "encoding": "jsonParsed"}
    ])
    
    result = res.get("result")
    if result:
        with open(cache_file, "w") as f:
            json.dump(result, f, indent=2)
    return result

def get_signatures_for_address(address: str, max_signatures: int = 1000) -> List[Dict[str, Any]]:
    cache_file = SIGNATURES_CACHE_DIR / f"{address}.json"
    if cache_file.exists():
        try:
            with open(cache_file, "r") as f:
                return json.load(f)
        except Exception:
            pass

    all_sigs = []
    before = None
    
    while len(all_sigs) < max_signatures:
        params = [address, {"limit": 1000}]
        if before:
            params[1]["before"] = before
            
        res = call_rpc("getSignaturesForAddress", params)
        sigs = res.get("result", [])
        if not sigs:
            break
            
        all_sigs.extend(sigs)
        if len(sigs) < 1000:
            break
        before = sigs[-1]["signature"]
        time.sleep(0.2)
        
    with open(cache_file, "w") as f:
        json.dump(all_sigs, f, indent=2)
        
    return all_sigs

def get_account_info(address: str) -> Optional[Dict[str, Any]]:
    cache_file = ACCOUNTS_CACHE_DIR / f"{address}.json"
    if cache_file.exists():
        try:
            with open(cache_file, "r") as f:
                return json.load(f)
        except Exception:
            pass

    res = call_rpc("getAccountInfo", [address, {"encoding": "jsonParsed"}])
    result = res.get("result")
    if result:
        with open(cache_file, "w") as f:
            json.dump(result, f, indent=2)
    return result

if __name__ == "__main__":
    print("Solana RPC Helper ready.")
