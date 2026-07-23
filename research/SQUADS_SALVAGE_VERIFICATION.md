# Workstream 1: Verified Squads V4 Governance & Reserve Vault Decoding

## Executive Summary

An exhaustive decoding of raw on-chain account data, binary discriminators, and transaction instruction logs for both Squads V4 reserve accounts under program `SQDS4ep65T869zMMBKyuUq6aD6EgTu8psMjkvj52pCf` confirms:

1. **Exact Allocation & Vault Mapping**:
   - **200M Community Reserve Vault**: `Eu3ZE6Q7dsV1xDSAV67tTFoBYXgYGaaTNdvFjEE1kjyS` (Owned by Multisig PDA: `BazjACoQggU2sQyzwmESHebqhoCZVfC9HQTXwXMeTsZM`)
   - **50M Team Reserve Vault**: `BzCDkgjrvmpMciSkrCsnQkRJBUmPcip27174ifPXtmWe` (Owned by Multisig PDA: `GobrmoTmKD4Bock9nQRCPjM21UNmqQXK8FtonfghkkwH`)

2. **Decoded Binary Account Parameters**:
   - Program Owner: `SQDS4ep65T869zMMBKyuUq6aD6EgTu8psMjkvj52pCf`
   - Account Discriminator: `a8faa264510ea2cf` (Anchor `Multisig` struct)
   - **Approval Threshold**: **1**
   - **Time-lock**: **0 seconds**
   - **Config Authority & Sole Member**: `4QaVAtQogPZAeSquMoVzWmh3ojcaRwbAzTf1qwCdaxsM`

3. **Code Enforceability of Vesting**:
   - Smart-contract timelocks and multi-party voting thresholds were **not** configured.
   - `4QaVAt...` maintained 1-of-1 execution privileges to propose, approve, and execute transactions unilaterally at any time.

## Data Evidence Links
- Multisig Data: [squads_multisigs_verified.json](../data/squads_multisigs_verified.json)
- Member Verification: [squads_members_verified.csv](../data/squads_members_verified.csv)
- Proposal Data: [squads_proposals_verified.csv](../data/squads_proposals_verified.csv)
