# Squads V4 Community Reserve Multisig Independent Verification Report

**Target Account**: `5GgjKzN1bZNLThhWg7oRyycnYsbJx6Uj1Qjpi4G9D9Ag`  
**Comparison Account**: `D13dfr7v2Ls9gKH3hm7cNPf3iY6nVeVSbwn5xwirXJce`  
**Pinned Squads V4 Source Commit**: `4f749102c9db1307ec937b2d56ed2a86c67ef951`  
**Squads V4 Program ID**: `SQDS4ep65T869zMMBKyuUq6aD6EgTu8psMjkvj52pCf`  

---

## 1. Decoded Raw Facts

All values listed below are directly decoded from raw on-chain account bytes retrieved from multiple independent Solana RPC endpoints (`https://api.mainnet-beta.solana.com` and `https://solana-rpc.publicnode.com`):

- **Account Address**: `5GgjKzN1bZNLThhWg7oRyycnYsbJx6Uj1Qjpi4G9D9Ag`
- **Account Owner**: `SQDS4ep65T869zMMBKyuUq6aD6EgTu8psMjkvj52pCf`
- **Account Space**: `231` bytes
- **Lamports**: `2498640`
- **Executable**: `False`
- **Anchor Discriminator**: `e07479ba44a14fec` (Recomputed `sha256("account:Multisig")[:8]`)
- **Account Type**: Squads V4 `Multisig`
- **Create Key**: `F7cUd9qeKsPxT6o6P3LECsX4rwDMngfH7CtpmaKYTgxw`
- **Config Authority**: `11111111111111111111111111111111` (Is Default Public Key: `True`)
- **Approval Threshold**: `2`
- **Time-Lock**: `0` seconds
- **Transaction Index**: `1`
- **Stale Transaction Index**: `0`
- **Rent Collector**: `None`
- **Bump**: `255`
- **Members Vector Length**: `3`
- **Members List**:
  1. `48wf6Cj8jkhZP53y9neWKiWvwHaqCnLMkGMCS7XfdxBD` (Permissions: `0x07` | Initiate: True, Vote: True, Execute: True)
  2. `4QaVAtQogPZAeSquMoVzWmh3ojcaRwbAzTf1qwCdaxsM` (Permissions: `0x07` | Initiate: True, Vote: True, Execute: True)
  3. `ES76noig1mZwkBo6Ai1Be12t5rrBdYJkgxTjbMn2F39L` (Permissions: `0x07` | Initiate: True, Vote: True, Execute: True)
- **Member Totals**: Total Voters = `3`, Total Initiators = `3`, Total Executors = `3`
- **Serialized Length Calculation**:
  $$\text{expected size} = \text{fixed header (100 bytes)} + N \times \text{member size (33 bytes)} = 100 + 3 \times 33 = 199 \text{ bytes}$$
  Observed space: 231 bytes (32 bytes over-allocated by Squads V4 for future member growth).

---

## 2. Structural Implications

- **Approval Requirement**: Two Vote-authorized members were required to approve a transaction.
- **Execution Delay**: On-chain time-lock was 0 seconds; transactions could be executed immediately upon securing 2 approvals.
- **Config Authority State**: Config authority is disabled (`11111111111111111111111111111111`), rendering multisig membership and threshold configuration immutable on-chain.
- **Single-Member Limits**: No single member alone could satisfy the threshold of 2 approvals. However, once 2 approvals were secured, any member possessing Execute permission could execute the proposal.

---

## 3. Field-by-Field Comparison with `D13dfr...`

| Field | `5Ggj...` (Community) | `D13dfr...` (Team) | Classification |
|---|---|---|---|
| Account Type | `Multisig` | `Multisig` | **Identical** |
| Discriminator | `e07479ba44a14fec` | `e07479ba44a14fec` | **Identical** |
| Account Space | 231 bytes | 231 bytes | **Identical** |
| Create Key | `F7cUd9qe...` | `6PaYTsmT...` | **Different** |
| Config Authority | Default (`1111...`) | Default (`1111...`) | **Identical** |
| Threshold | 2 | 2 | **Identical** |
| Timelock | 0 seconds | 0 seconds | **Identical** |
| Transaction Index | 1 | 1 | **Identical** |
| Stale Tx Index | 0 | 0 | **Identical** |
| Member Count | 3 | 3 | **Identical** |
| Ordered Members & Masks | 3 members (all `0x07`) | 3 members (all `0x07`) | **Identical** |

---

## 4. Not Established

- **Real-World Identity**: The real-world identity of the account holders behind `48wf6C...`, `4QaVAt...`, and `ES76no...` is not established on-chain.
- **Multi-Key Control**: Whether one real-world person controlled multiple member private keys is **not established** by on-chain data alone.
- **Off-Chain Legal Vesting**: Off-chain legal agreements or beneficial vesting terms are not established by smart-contract code.
- **Signer Intent**: Motives behind transaction approval and execution remain unverified.
