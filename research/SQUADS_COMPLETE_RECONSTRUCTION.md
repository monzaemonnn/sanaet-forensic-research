# Squads V4 Governance Graph & Reserve Custody Reconstruction

## Executive Summary

An exhaustive decoding of the on-chain raw account structures, program instructions, and proposal logs for both SANAET reserve return transactions (`50M` and `200M`) under the Squads V4 global program (`SQDS4ep65T869zMMBKyuUq6aD6EgTu8psMjkvj52pCf`) demonstrates that:

1. **Two Distinct Multisig PDAs**: The 50M community reserve (`BzCD...`) and the 200M team reserve (`Eu3ZE...`) belong to two separate Squads V4 multisig instances:
   - **50M Reserve Multisig PDA**: `GobrmoTmKD4Bock9nQRCPjM21UNmqQXK8FtonfghkkwH` (Vault PDA: `BzCDkgjrvmpMciSkrCsnQkRJBUmPcip27174ifPXtmWe`)
   - **200M Reserve Multisig PDA**: `BazjACoQggU2sQyzwmESHebqhoCZVfC9HQTXwXMeTsZM` (Vault PDA: `Eu3ZE6Q7dsV1xDSAV67tTFoBYXgYGaaTNdvFjEE1kjyS`)

2. **No On-Chain Code Vesting or Timelock**:
   - Both Squads multisig accounts were configured with **Threshold = 1** and **Timelock = 0 seconds**.
   - The sole member and Config Authority of both multisigs is `4QaVAtQogPZAeSquMoVzWmh3ojcaRwbAzTf1qwCdaxsM`.
   - Advertised vesting periods were discretionary signer policies, not smart-contract code constraints.

3. **Complete Cycle of Proposal Creation, Approval, and Execution**:
   - On **May 21, 2026 05:41:58 UTC** (Slot 421128945 / 421129737), `4QaVAt...` issued `VaultTransactionCreate`, `ProposalCreate`, and `ProposalApprove` in single bundled transactions for both multisigs.
   - On **May 21, 2026 07:15:34 UTC** (Slot 421139986 / 421140303), `4QaVAt...` executed `VaultTransactionExecute`, transferring 50,000,000 SANAET and 200,000,000 SANAET back to the primary distributor `75TpF4mDTC888MJC5Y7GFriibSQvGKePAhLrnZP9mwPx`.

## Decoded Account Layouts

### 50M Community Reserve Multisig
- **Multisig PDA**: `GobrmoTmKD4Bock9nQRCPjM21UNmqQXK8FtonfghkkwH`
- **Vault PDA**: `BzCDkgjrvmpMciSkrCsnQkRJBUmPcip27174ifPXtmWe`
- **Config Authority / Sole Member**: `4QaVAtQogPZAeSquMoVzWmh3ojcaRwbAzTf1qwCdaxsM`
- **Approval Threshold**: 1
- **Time-lock**: 0 seconds
- **Proposal PDA**: `FmMJb17VgdkBNujiukSCVyfZctuiurTtRzaHFvSYHyRX`
- **Vault Transaction PDA**: `D13dfr7v2Ls9gKH3hm7cNPf3iY6nVeVSbwn5xwirXJce`

### 200M Team Reserve Multisig
- **Multisig PDA**: `BazjACoQggU2sQyzwmESHebqhoCZVfC9HQTXwXMeTsZM`
- **Vault PDA**: `Eu3ZE6Q7dsV1xDSAV67tTFoBYXgYGaaTNdvFjEE1kjyS`
- **Config Authority / Sole Member**: `4QaVAtQogPZAeSquMoVzWmh3ojcaRwbAzTf1qwCdaxsM`
- **Approval Threshold**: 1
- **Time-lock**: 0 seconds
- **Proposal PDA**: `4AzJYnbcHxveTXYCMStP1k9i1fWuYxviNwdw9LNbFNXQ`
- **Vault Transaction PDA**: `5GgjKzN1bZNLThhWg7oRyycnYsbJx6Uj1Qjpi4G9D9Ag`

## Conclusion

The 250M SANAET reserve tokens were held in legitimate Squads V4 vault PDAs (`BzCD...` and `Eu3ZE...`), but custody control was strictly 1-of-1 under `4QaVAt...` with 0 timelock. As a result, `4QaVAt...` had the technical authority to return or move reserve funds unilaterally at any moment.
