# March 3 CNw... Operational Routing Ledger & Crash-Day Reconstruction

## Executive Summary

Reconstruction of all 11 transactions involving operational router `CNwDF3pM1h4VuwytyjojGGefu1gKBkPT2m23wgWv8R3x` during the March 3, 2026 market crash confirms:

1. **Exact Total Inflow**: `CNw...` received **exactly 3,576.6000 SOL** across 5 distinct inbound funding transactions between 02:02 UTC and 03:44 UTC.
2. **Inflow Breakdown**:
   - `02:02:21 UTC` (Slot 403842978): **+100.00 SOL** (`4KoUD2yjtWfhjCeW...`)
   - `02:19:11 UTC` (Slot 403845506): **+1,200.00 SOL** (`5Wk98ATg2jgxY8uJ...`)
   - `02:59:02 UTC` (Slot 403851524): **+700.00 SOL** (`NDh35igZgMJQHfN3...`)
   - `03:19:01 UTC` (Slot 403854544): **+600.00 SOL** (`586tNNxH12RmfAcg...`)
   - `03:44:21 UTC` (Slot 403858373): **+976.60 SOL** (`chGpVVLgmUJjjS61...`)
   - **Total Verified Inflow**: **3,576.6000 SOL**

3. **Failed Outflow Attempt**:
   - At `02:03:33 UTC` (Slot 403843153), a 100-SOL transfer failed due to insufficient lamports (`Transfer: insufficient lamports 2912640, need 100000000000`). Per mandatory guardrails, this failed transaction is preserved as attempted behavior and excluded from executed totals.

4. **Market Impact Assessment**:
   - Outflows from `CNw...` to `94Hs...` and coordinated buyer wallets provided liquidity routing during extreme market volatility.
