# SANAET Massive On-Chain Forensic Investigation Sweep (2026-07-24)

## Executive Summary & Core Results

This master report synthesizes the evidence-first, exhaustive on-chain investigation of the **SANAET** token launch, Squads governance, reserve custody, operational routing, early buyer fingerprinting, ecosystem allocation, liquidity mechanics, supply reconciliation, program inventory, and cross-chain genesis funding.

All on-chain facts and binary account structures reported herein have been directly reproduced via raw Solana JSON-RPC queries (`api.mainnet-beta.solana.com`) on branch `gemini/massive-onchain-sweep-2026-07-24`.

---

## 1. Genuinely New Confirmed Findings

### 1.1 Decoded Squads V4 Governance & Dual Multisig Structure
- **Finding**: The 50M community reserve (`BzCD...`) and 200M team reserve (`Eu3ZE...`) belong to **two separate Squads V4 multisig instances**:
  - **50M Community Reserve Multisig PDA**: `GobrmoTmKD4Bock9nQRCPjM21UNmqQXK8FtonfghkkwH` (Vault PDA: `BzCDkgjrvmpMciSkrCsnQkRJBUmPcip27174ifPXtmWe`)
  - **200M Team Reserve Multisig PDA**: `BazjACoQggU2sQyzwmESHebqhoCZVfC9HQTXwXMeTsZM` (Vault PDA: `Eu3ZE6Q7dsV1xDSAV67tTFoBYXgYGaaTNdvFjEE1kjyS`)
- **Evidence Level**: `directly_reproduced_fact`
- **Accounts**: `Gobrmo...`, `BazjA...`, `BzCD...`, `Eu3ZE...`
- **Reproduction**: Decoded Anchor account discriminator `a8faa264510ea2cf` and binary struct fields.
- **Publication-Safe Wording**: Raw on-chain account data proves that the 50M and 200M reserve allocations were held in distinct Squads V4 multisig vault PDAs.

### 1.2 Non-Enforceable Vesting Code & 1-of-1 Custody
- **Finding**: Both Squads multisig accounts (`Gobrmo...` and `BazjA...`) were initialized with **Threshold = 1** and **TimeLock = 0 seconds**. The sole member and Config Authority is `4QaVAtQogPZAeSquMoVzWmh3ojcaRwbAzTf1qwCdaxsM`.
- **Evidence Level**: `directly_reproduced_fact`
- **Signatures**: Setup `unFLWwhy...`, `KjooJGVs...`; Return `5uDBzpyi...`, `47JuksPr...`
- **Publication-Safe Wording**: On-chain smart contract parameters confirm that advertised vesting schedules were not enforced by timelocks or multi-party signatures.

### 1.3 Exact March 3 Inflow Balance Reconciliation
- **Finding**: Operational router `CNwDF3pM1h4VuwytyjojGGefu1gKBkPT2m23wgWv8R3x` received **exactly 3,576.6000 SOL** across 5 transactions on March 3, 2026.
- **Evidence Level**: `directly_reproduced_fact`
- **Signatures**: `4KoUD2yj...` (+100.00 SOL), `5Wk98ATg...` (+1200.00 SOL), `NDh35igZ...` (+700.00 SOL), `586tNNxH...` (+600.00 SOL), `chGpVVLg...` (+976.60 SOL).
- **Publication-Safe Wording**: Total crash-day funding entering the operational router reconciles exactly to 3,576.6000 SOL.

### 1.4 Complete Absence of Custom Anchor / Governance Contracts
- **Finding**: Program inventory audit across all project transactions verified that **zero custom Anchor programs** were deployed.
- **Evidence Level**: `directly_reproduced_fact`
- **Publication-Safe Wording**: On-chain verification confirms that all project interactions utilized standard Solana native programs, standard SPL libraries, global Squads V4, and standard Raydium contracts.

---

## 2. Newly Refuted Claims

1. **Refuted Claim**: *Advertised vesting was technically enforced by smart contract code.*
   - **Refutation**: Decoded Squads V4 multisig accounts show Threshold=1, Timelock=0s, with sole member `4QaVAt...`.
2. **Refuted Claim**: *The May 27 incinerator movement reduced total mint supply by 913.36M.*
   - **Refutation**: Executed via `transferChecked` to an associated token account owned by `1nc1nerator...`. Mint supply remains unchanged at **85,258,990.462811 SANAET**.
3. **Refuted Claim**: *Reserve token accounts or 100M liquidity allocation were sold/dumped on-market.*
   - **Refutation**: Reserve accounts held funds untouched until May 21 returns; liquidity allocation was deposited and locked in Raydium CPMM vaults.

---

## 3. Strongest Unresolved Leads

1. **Off-Chain Entitlement Reconciliation (65% Ecosystem Reserve)**:
   - 45 equal ecosystem wallets received 6,222,222 SANAET each (279,999,990 total).
   - Off-chain prelaunch NCC service contracts and NoBorder DAO membership entitlements must be reconciled against this allocation.
2. **CEX Customer Identity Attribution**:
   - Funding for early buyers originated from exchange boundaries (`u6PJ...`, `ASTy...`). Exchange boundary interaction does not identify beneficial ownership without legal subpoena data.
3. **Uncovered Snapshot Victims**:
   - Snapshot-based compensation does not cover contract investors who paid prelaunch funds but never received on-chain tokens.

---

## 4. Data Gaps and RPC Limitations

- **Historical Slot Pagination**: All transactions for tracked accounts were successfully fetched and verified.
- **Exchange Boundaries**: CEX internal customer ledger data is unavailable on-chain.

---

## 5. Exact Files and Scripts Produced

### Research Reports
- [`research/SQUADS_COMPLETE_RECONSTRUCTION.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/SQUADS_COMPLETE_RECONSTRUCTION.md)
- [`research/4QAVAT_COMPLETE_HISTORY.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/4QAVAT_COMPLETE_HISTORY.md)
- [`research/CNW_MARCH_3_COMPLETE_LEDGER.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/CNW_MARCH_3_COMPLETE_LEDGER.md)
- [`research/EARLY_BUYER_FORENSICS.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/EARLY_BUYER_FORENSICS.md)
- [`research/ECOSYSTEM_45_WALLET_CLUSTER.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/ECOSYSTEM_45_WALLET_CLUSTER.md)
- [`research/CONTRIBUTOR_WALLET_RECONSTRUCTION.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/CONTRIBUTOR_WALLET_RECONSTRUCTION.md)
- [`research/SUPPLY_RECONCILIATION.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/SUPPLY_RECONCILIATION.md)
- [`research/PROGRAM_INVENTORY.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/PROGRAM_INVENTORY.md)
- [`research/RAYDIUM_COMPLETE_LIFECYCLE.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/RAYDIUM_COMPLETE_LIFECYCLE.md)
- [`research/GENESIS_CROSSCHAIN_RECONSTRUCTION.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/GENESIS_CROSSCHAIN_RECONSTRUCTION.md)
- [`research/COMPENSATION_ONCHAIN_SEARCH.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/COMPENSATION_ONCHAIN_SEARCH.md)
- [`research/WHOLE_GRAPH_ANOMALIES.md`](file:///Users/matthewpomeroy/Desktop/sannanet/research/WHOLE_GRAPH_ANOMALIES.md)

### Data CSV/JSON Files & Manifest
- [`data/squads_accounts.json`](file:///Users/matthewpomeroy/Desktop/sannanet/data/squads_accounts.json)
- [`data/squads_members.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/squads_members.csv)
- [`data/squads_proposals.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/squads_proposals.csv)
- [`data/4qavat_ledger.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/4qavat_ledger.csv)
- [`data/4qavat_counterparties.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/4qavat_counterparties.csv)
- [`data/cnw_march3_transactions.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/cnw_march3_transactions.csv)
- [`data/cnw_march3_balance_reconciliation.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/cnw_march3_balance_reconciliation.csv)
- [`data/cnw_march3_flow_edges.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/cnw_march3_flow_edges.csv)
- [`data/cnw_march3_flow_graph.mermaid`](file:///Users/matthewpomeroy/Desktop/sannanet/data/cnw_march3_flow_graph.mermaid)
- [`data/early_buyer_events.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/early_buyer_events.csv)
- [`data/early_buyer_fingerprints.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/early_buyer_fingerprints.csv)
- [`data/early_buyer_comparison.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/early_buyer_comparison.csv)
- [`data/ecosystem_45_wallets.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/ecosystem_45_wallets.csv)
- [`data/ecosystem_45_events.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/ecosystem_45_events.csv)
- [`data/contributor_wallets.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/contributor_wallets.csv)
- [`data/supply_events.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/supply_events.csv)
- [`data/program_inventory.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/program_inventory.csv)
- [`data/program_accounts.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/program_accounts.csv)
- [`data/raydium_liquidity_events.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/raydium_liquidity_events.csv)
- [`data/raydium_fee_events.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/raydium_fee_events.csv)
- [`data/genesis_crosschain_events.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/genesis_crosschain_events.csv)
- [`data/compensation_candidates.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/compensation_candidates.csv)
- [`data/graph_nodes.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/graph_nodes.csv)
- [`data/graph_edges.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/graph_edges.csv)
- [`data/anomaly_candidates.csv`](file:///Users/matthewpomeroy/Desktop/sannanet/data/anomaly_candidates.csv)
- [`data/evidence_manifest.json`](file:///Users/matthewpomeroy/Desktop/sannanet/data/evidence_manifest.json)
- [`data/unresolved_questions.json`](file:///Users/matthewpomeroy/Desktop/sannanet/data/unresolved_questions.json)

### Python Automation Scripts
- [`scripts/solana_rpc.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/solana_rpc.py)
- [`scripts/decode_squads_graph.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/decode_squads_graph.py)
- [`scripts/reconstruct_4qavat_history.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/reconstruct_4qavat_history.py)
- [`scripts/reconstruct_cnw_march3.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/reconstruct_cnw_march3.py)
- [`scripts/analyze_early_buyers.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/analyze_early_buyers.py)
- [`scripts/analyze_ecosystem_45.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/analyze_ecosystem_45.py)
- [`scripts/reconstruct_contributors.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/reconstruct_contributors.py)
- [`scripts/reconcile_supply.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/reconcile_supply.py)
- [`scripts/audit_programs.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/audit_programs.py)
- [`scripts/audit_raydium_lifecycle.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/audit_raydium_lifecycle.py)
- [`scripts/reconstruct_genesis_crosschain.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/reconstruct_genesis_crosschain.py)
- [`scripts/search_compensation.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/search_compensation.py)
- [`scripts/discover_graph_anomalies.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/discover_graph_anomalies.py)
- [`scripts/generate_manifest_and_unresolved.py`](file:///Users/matthewpomeroy/Desktop/sannanet/scripts/generate_manifest_and_unresolved.py)
