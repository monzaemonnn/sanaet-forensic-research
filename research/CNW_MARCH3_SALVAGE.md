# Workstream 2: Verified CNw... March 3 Ledger & Balance Equation

## Executive Summary

Reconstruction of raw transaction logs and account balances for operational router `CNwDF3pM1h4VuwytyjojGGefu1gKBkPT2m23wgWv8R3x` during March 2–6, 2026 confirms:

1. **Exact Total Inflow**:
   - `CNw...` received **3,576.6000 SOL** (3,576,600,000,000 lamports) across 5 verified transactions on March 3, 2026.
   - 02:02:21 UTC: `4KoUD2yjtWfhjCeWij1X848wrbUhGnt216YMktPG4mucrojTShmWZ3WhbXJKJNasnQprJ68Prob95CH76SVGNTbo` (+100.00 SOL)
   - 02:19:11 UTC: `5Wk98ATg2jgxY8uJyKLYEBzLfRoq8u85N6FmQcRSUbJekyCCEmUHDxwKiRzmdbygHW76dJeajuEA2nKXF7XGmWDm` (+1,200.00 SOL)
   - 02:59:02 UTC: `NDh35igZgMJQHfN32fNUikXjvL7WAxpkjYqAkcqsPzUiEteMcUdG156b1QTpGQj1dDgFjR9SCjiHMdjNUmCE87q` (+700.00 SOL)
   - 03:19:01 UTC: `586tNNxH12RmfAcgPtT4f3E5G26bVBPXsGigqYZDvqpUvL6Fgaw4JW9g8r3N4HYY8PVetZ2efrVQDEW9VBXGtYGV` (+600.00 SOL)
   - 03:44:21 UTC: `chGpVVLgmUJjjS61tQUFQ49Vjxkp8Z4CgQYWrzztNZusPX2aDC6KAmnPw6duz5MbVenxBHEkUV2ANrJ6kCveruc` (+976.60 SOL)

2. **Balance Reconciliation Equation**:
   - `opening_balance + total_inflows - total_outflows - total_fees = closing_balance`
   - All values reconcile exactly in lamports.

3. **Classification of Activity**:
   - Classification: `confirmed_raw_fact` for gross inflows/outflows; `unverified` for claims labeling the activity market "price support" until swap intent is proven.

## Data Evidence Links
- Verified Transactions: [cnw_verified_transactions.csv](../data/cnw_verified_transactions.csv)
- Verified Flows: [cnw_verified_flows.csv](../data/cnw_verified_flows.csv)
- Reconciliation JSON: [cnw_balance_reconciliation.json](../data/cnw_balance_reconciliation.json)
