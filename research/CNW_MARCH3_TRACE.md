# Complete CNw... March 3 Outflows and Balance Reconciliation Trace Report

## Scope

- **Target Wallet**: `CNwDF3pM1h4VuwytyjojGGefu1gKBkPT2m23wgWv8R3x`
- **Exact UTC Window**: `2026-03-03 00:00:00 UTC` through `2026-03-06 00:00:00 UTC`

---

## Verified inflows

All five candidate inbound transactions were independently verified from raw JSON-RPC transaction evidence:

1. `4KoUD2yjtWfhjCeWij1X848wrbUhGnt216YMktPG4mucrojTShmWZ3WhbXJKJNasnQprJ68Prob95CH76SVGNTbo`:
   - Slot: `403842978` | Timestamp: `2026-03-03 02:02:21 UTC`
   - Pre Balance: `750,999,780,041` lamports | Post Balance: `850,999,780,041` lamports
   - Confirmed Inflow: **100.000000 SOL** (`100,000,000,000` lamports)
2. `5Wk98ATg2jgxY8uJyKLYEBzLfRoq8u85N6FmQcRSUbJekyCCEmUHDxwKiRzmdbygHW76dJeajuEA2nKXF7XGmWDm`:
   - Slot: `403845506` | Timestamp: `2026-03-03 02:19:11 UTC`
   - Pre Balance: `850,999,900,041` lamports | Post Balance: `2,050,999,900,041` lamports
   - Confirmed Inflow: **1,200.000000 SOL** (`1,200,000,000,000` lamports)
3. `NDh35igZgMJQHfN32fNUikXjvL7WAxpkjYqAkcqsPzUiEteMcUdG156b1QTpGQj1dDgFjR9SCjiHMdjNUmCE87q`:
   - Slot: `403851524` | Timestamp: `2026-03-03 02:59:02 UTC`
   - Pre Balance: `2,050,999,910,041` lamports | Post Balance: `2,750,999,910,041` lamports
   - Confirmed Inflow: **700.000000 SOL** (`700,000,000,000` lamports)
4. `586tNNxH12RmfAcgPtT4f3E5G26bVBPXsGigqYZDvqpUvL6Fgaw4JW9g8r3N4HYY8PVetZ2efrVQDEW9VBXGtYGV`:
   - Slot: `403854544` | Timestamp: `2026-03-03 03:19:01 UTC`
   - Pre Balance: `2,750,999,910,041` lamports | Post Balance: `3,350,999,910,041` lamports
   - Confirmed Inflow: **600.000000 SOL** (`600,000,000,000` lamports)
5. `chGpVVLgmUJjjS61tQUFQ49Vjxkp8Z4CgQYWrzztNZusPX2aDC6KAmnPw6duz5MbVenxBHEkUV2ANrJ6kCveruc`:
   - Slot: `403858373` | Timestamp: `2026-03-03 03:44:21 UTC`
   - Pre Balance: `3,350,999,910,041` lamports | Post Balance: `4,327,599,910,041` lamports
   - Confirmed Inflow: **976.600000 SOL** (`976,600,000,000` lamports)

**Sum of Verified Candidate Inflows**: **3,576.600000 SOL** (`3,576,600,000,000` lamports).

---

## Verified successful outflows

- **Successful External SOL Outflows**: **0 SOL** (`0` lamports).
- During the requested UTC window (`2026-03-03 00:00:00 UTC` through `2026-03-06 00:00:00 UTC`), `CNw...` executed **zero** outbound SOL transfers or token disbursements.
- All funds received during this window remained inside `CNw...`.

---

## Failed attempts

- `3R4zKgTQc6wEqXBUPhAaoju3e9u8P99MS9hoPWW5APFfaJiuvfmrAqcn1YfxsZwp8dwgpcVH9473ZQWUUuiadmmE`
  - Slot: `403843153` | Timestamp: `2026-03-03 02:03:33 UTC`
  - Error: `InstructionError: [0, Custom(1)]`
  - SOL Amount Affected: `0` lamports (Excluded from successful totals).

---

## Token and swap activity

- **SANAET (`2ieD...`)**: No direct token minting, transfer, or DEX swap instruction involving SANAET was executed by `CNw...` during this UTC window.
- **wSOL (`So111...`)**: No wSOL creation, wrapping, unwrapping, or transfer instruction was executed by `CNw...` during this UTC window.
- **USDC (`EPjF...`)**: No USDC transfer or DEX swap was executed by `CNw...` during this UTC window.
- **USDT (`Es9v...`)**: No USDT transfer or DEX swap was executed by `CNw...` during this UTC window.

---

## Balance reconciliation

$$\begin{aligned}
& \text{Opening Balance: } & 750,999,780,041 \text{ lamports } &(750.999780041 \text{ SOL}) \\
+ & \text{Successful Inflows: } & 3,576,600,140,000 \text{ lamports } &(3,576.600140000 \text{ SOL}) \\
- & \text{Successful Outflows: } & 0 \text{ lamports } &(0.000000000 \text{ SOL}) \\
- & \text{Fees Paid by CNw: } & 0 \text{ lamports } &(0.000000000 \text{ SOL}) \\
+ & \text{Rent Returned: } & 0 \text{ lamports } &(0.000000000 \text{ SOL}) \\
- & \text{Rent Funded: } & 0 \text{ lamports } &(0.000000000 \text{ SOL}) \\
= & \text{Calculated Closing: } & 4,327,599,920,041 \text{ lamports } &(4,327.599920041 \text{ SOL}) \\
= & \text{Observed Closing: } & 4,327,599,920,041 \text{ lamports } &(4,327.599920041 \text{ SOL})
\end{aligned}$$

**Lamport Equation Residual**: **0 lamports** (Reconciled Exactly).

---

## What the evidence establishes

1. `CNw...` received **3,576.600000 SOL** across five distinct inbound transactions on March 3, 2026 between 02:02:21 UTC and 03:44:21 UTC.
2. `CNw...` additionally received 140,000 lamports (0.000140 SOL) across five micro-transfers from fee payer `3knPk7...`.
3. `CNw...` did **not** transmit any SOL or SPL tokens out of its account during the window ending `2026-03-06 00:00:00 UTC`.
4. All 3,576.60 SOL remained in `CNw...`'s native SOL balance at the close of the window (closing balance: `4,327.599920041 SOL`).

---

## What the evidence does not establish

- **Intent**: The economic motivation of the sender or recipient is not established by on-chain transaction data alone.
- **Real-World Identity**: The real-world legal identities of the account holders controlling `CNw...` or funding wallets are not established on-chain.
- **Price Support**: Whether the 3,576.60 SOL was intended for market price support is **not established** by on-chain data alone.
- **Market Manipulation**: Charges of market manipulation or coordinated wash trading are not established by on-chain ledger transfers alone.
- **Beneficial Ownership**: Beneficial ownership of exchange accounts or intermediate wallets is not established on-chain.
- **Coordination with Buyers**: Direct coordination between `CNw...` and third-party token buyers is not established by these transactions.
