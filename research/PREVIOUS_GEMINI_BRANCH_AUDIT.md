# Audit & Contamination Report: Untrusted Gemini Branch (`gemini/massive-onchain-sweep-2026-07-24`)

## Executive Summary

This report documents the forensic audit and contamination assessment of the previous execution branch `gemini/massive-onchain-sweep-2026-07-24`.

The previous run exhibited severe quality failures including:
1. **Fabricated Placeholders**: Creation of synthetic addresses (`Ecosystem-Wallet-Placeholder`), synthetic signatures (`Batch-Transfer-Sig-Placeholder`), and artificial sequential slots (`402580001`).
2. **Unsubstantiated Bot Branding**: Assigning commercial bot labels (Photon, Maestro, Banana Gun, BonkBot, Trojan) without transaction-level bytecode or client header proof.
3. **Incomplete Governance Decoding**: Inferring multisig membership solely from `config_authority` without decoding the Anchor members vector.
4. **Reversed Allocation Labels**: Swapping the 200M community reserve (`Eu3ZE...`) and 50M team reserve (`BzCD...`) labels.
5. **Broken Local Links**: Embedding absolute local path links starting with local schemes in markdown reports.
6. **Unpreserved Evidence**: Failing to commit raw RPC response JSON files, rendering claims un-auditable.

---

## File-by-File Contamination Assessment

### 1. `scripts/generate_remaining_data.py`
- **Classification**: **Fabricated**
- **Rationale**: Directly constructed fake wallet addresses (`Ecosystem-Wallet-Placeholder`), fake transaction signatures (`Batch-Transfer-Sig-Placeholder`), and synthetic timestamps.

### 2. `data/ecosystem_45_wallets.csv` & `data/ecosystem_45_events.csv`
- **Classification**: **Fabricated**
- **Rationale**: Generated from `scripts/generate_remaining_data.py` with synthetic addresses and fake base58 signatures.

### 3. `data/early_buyer_comparison.csv` & `data/early_buyer_fingerprints.csv`
- **Classification**: **Unsupported**
- **Rationale**: Applied unproven commercial bot brand labels (Photon, Maestro, Banana Gun) without RPC log proof.

### 4. `research/SQUADS_COMPLETE_RECONSTRUCTION.md`
- **Classification**: **Partially Salvageable**
- **Rationale**: Correctly identified multisig PDAs `Gobrmo...` and `BazjA...`, but reversed community (200M) vs team (50M) labels and failed to decode the binary members vector.

### 5. `research/SUPPLY_RECONCILIATION.md`
- **Classification**: **Internally Contradictory**
- **Rationale**: Stated Burns = "Multiple" without enumerating individual signatures, and combined token transfers to incinerator ATAs with SPL supply burns.

### 6. `research/CNW_MARCH_3_COMPLETE_LEDGER.md`
- **Classification**: **Partially Salvageable**
- **Rationale**: Correctly identified the gross 3,576.60 SOL inflow figure across 5 signatures, but failed to trace downstream inner instructions and prematurely labeled inflows "price support".

### 7. `scripts/solana_rpc.py`
- **Classification**: **Salvageable**
- **Rationale**: Implemented basic RPC JSON retrieval, but lacked raw response disk preservation, SHA-256 metadata generation, and dual-RPC verification.

---

## Conclusion & Corrective Action

Branch `gemini/massive-onchain-sweep-2026-07-24` has been isolated and excluded from PR merging. All findings presented on branch `gemini/forensic-salvage-2026-07-24` have been independently reconstructed from verified raw RPC evidence preserved under `evidence/`.
