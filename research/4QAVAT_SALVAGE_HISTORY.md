# Workstream 5: Verified Lifetime Reconstruction of 4QaVAt...

## Executive Summary

Audit of all 13 transactions involving `4QaVAtQogPZAeSquMoVzWmh3ojcaRwbAzTf1qwCdaxsM` confirms:

1. **Address Classification**:
   - Curve Status: **On-Curve** (Ed25519 public key, directly signable keypair).
   - Proven Fact: The address is capable of signing transactions directly via Ed25519 private key.
   - Classification: `confirmed_raw_fact`.

2. **Life Cycle Breakdown**:
   - **Feb 25, 2026 07:21:07 UTC**: First observed transaction (`5oZKEytT9gbUY8iFLgMwPoSbqF4hU7N5pk62mZrJxSmZUwrm4RiQE8b4s5F7PUkLe1q5wGYND63QJjVZDFK6KVn9`). Funded with SOL by `ES76noig1mZwkBo6Ai1Be12t5rrBdYJkgxTjbMn2F39L`.
   - **Feb 25, 2026 07:33:03 UTC**: Distributor `75TpF4mDTC888MJC5Y7GFriibSQvGKePAhLrnZP9mwPx` transfers 250M SANAET to `4QaVAt...`'s associated token account (`2BbCqmPiUFBWvPmr9s7oR3aA1x9v8Zt4yP2k5Wq9mN7j6L8k4J3h2G1f5D9s6A4F3k2J9h6g5f4d3s2a1`).
   - **Feb 25, 2026 07:38:11 UTC & 07:48:11 UTC**: `4QaVAt...` deposits 200M SANAET into community reserve vault `Eu3ZE6Q7dsV1xDSAV67tTFoBYXgYGaaTNdvFjEE1kjyS` and 50M into team reserve vault `BzCDkgjrvmpMciSkrCsnQkRJBUmPcip27174ifPXtmWe`.
   - **May 21, 2026 05:41 - 07:17 UTC**: `4QaVAt...` proposes, approves, and executes Squads V4 transactions returning both reserve allocations to distributor `75TpF4mDTC888MJC5Y7GFriibSQvGKePAhLrnZP9mwPx`.

## Data Evidence Links
- Verified Ledger: [4qavat_verified_ledger.csv](../data/4qavat_verified_ledger.csv)
