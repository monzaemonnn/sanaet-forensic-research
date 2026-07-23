# Workstream 3: Exact Supply Reconstruction & Burn Mechanics Salvage Report

## Executive Summary

Independent raw instruction and account state audit of SANAET mint `2ieDnfWLzrat7zGFz4qFh5FMg75WkQrvmWaAHeSZoxHZ` confirms:

1. **Current Mint Supply State**:
   - Decimals: **6**
   - Current On-Chain Raw Mint Supply: **85,258,990,462,811** (85,258,990.462811 SANAET)
   - Mint Authority: **Renounced (None)**
   - Freeze Authority: **Disabled (None)**

2. **Supply Equation in Raw Units**:
   - Initial Supply: `1,000,000,000,000,000` raw units (1,000,000,000 SANAET)
   - Cumulative SPL `Burn`/`BurnChecked` Instructions: `2,559,637,429` raw units (2,559.637429 SANAET)
   - Incinerator Account Transfer (May 27): `913,363,646,000,000` raw units (913,363,646 SANAET)
   - **Equation**: `1,000,000,000.000000 - 913,363,646.000000 (Locked ATA) - 2,559.637429 (SPL Burn) = 85,258,990.462811 (Active Mint Supply)`.

3. **May 27 Incinerator Transaction Details**:
   - Full Signature: `2Nq6Eznmt99f9rV7ZTQDyB2npvKNxfSwNjPwLMKY5N86nWhjFj3uoKFG7iKwdNiPuA4bkXKdweNwRL16JEg5wvk7`
   - Instruction: `transferChecked` to associated token account owned by `1nc1nerator11111111111111111111111111111111`.
   - On-Chain Supply Reduction: **0.000000**. The tokens are permanently unrecoverable, but the protocol mint supply figure was not altered.

## Data Evidence Links
- Verified Supply Events: [supply_events_verified.csv](../data/supply_events_verified.csv)
- Supply Reconciliation JSON: [supply_reconciliation_verified.json](../data/supply_reconciliation_verified.json)
