# SANAET Forensic Research

Evidence-first research repository for reconstructing the SANAET token launch, custody, liquidity, pre-announcement trading, off-chain investor obligations, and compensation process.

This repository is a clean continuation of `monzaemonnn/sanaet-forensic-audit`. It preserves the corrected working thesis and separates:

1. directly reproduced on-chain facts;
2. authoritative external attribution;
3. supported inference;
4. unverified allegations.

## Current thesis

The visible 200M and 50M reserve accounts and the 100M liquidity allocation do not support a conventional reserve-dump rug-pull narrative. The strongest unresolved issues are:

- an undisclosed, directly signable operational wallet (`4QaVAt...`) handled 25% of supply before likely Squads vault custody;
- advertised vesting may have been signer policy rather than enforceable code;
- `CNw...` funded both official liquidity and a coordinated post-launch buyer network;
- several wallets bought after pool creation but before social promotion, without a demonstrated operator link;
- off-chain NCC/DAO contracts may have created prelaunch token-delivery obligations inside the 65% ecosystem reserve;
- the public compensation system appears snapshot-based and may not cover contract investors who never received tokens.

Start with [`research/HANDOFF_2026-07-23.md`](research/HANDOFF_2026-07-23.md).

## Important guardrails

- `SQDS4ep...` is the global Squads V4 program, not the project-specific multisig.
- `GpMZ...` is Raydium vault infrastructure, not a private operator wallet.
- the May 27 transfer to the incinerator account was not an SPL `Burn` instruction and did not reduce mint supply;
- exchange hot wallets identify CEX boundaries, not customers;
- liquidity deposits must not be counted as token sales;
- failed transactions must be preserved as attempts and excluded from executed-flow totals.
