# Off-chain Corporate and Compensation Update — 2026-07-23

This note preserves the off-chain findings from the July 23 research pass. It does not replace the on-chain reconstruction. Claims are classified as direct observation, authoritative external attribution, supported inference, or unresolved lead.

## 1. `neu.inc` is publishing copied template legal pages

### Direct observation

As retrieved on 2026-07-23:

- `neu.inc/legal/terms-of-service` is titled **“Terms of Service - My Framer Site.”**
- The page repeatedly names the service provider as **Deformo**, describes design and branding services, and reserves portfolio rights for Deformo.
- The text matches the public Deformo Framer template terms page, apart from the contact details and date formatting.
- `neu.inc/legal/privacy-policy` likewise matches the Deformo template privacy page and describes generic design/development services rather than Web3, token, wallet, DAO-member, or KYC data processing.
- Both neu legal pages still expose a “Buy Template” link.

### What this establishes

This does **not** prove fraud or misconduct. It does establish that the live pages are unfinished template material and should not be treated as reliable evidence of neu's operative contractual terms, privacy practices, or historical business activities. Their displayed “last updated” dates do not establish when neu adopted legally reviewed policies.

### Preservation action

Archive the live HTML, screenshots, response headers, linked assets, and an asset manifest with SHA-256 hashes before the pages are corrected.

Sources:

- [neu Terms of Service](https://neu.inc/legal/terms-of-service)
- [neu Privacy Policy](https://neu.inc/legal/privacy-policy)
- [Deformo template Terms of Service](https://deformo.framer.website/legal/terms-of-service)
- [Deformo template Privacy Policy](https://deformo.framer.website/legal/privacy-policy)

## 2. neu appears closer to the formal center of NoBorderDAO than an outside contractor

### Confirmed corporate-number data

- 株式会社NoBorder — corporate number `9010401190579`; corporate-number assignment date 2025-05-26.
- 合同会社NoBorderDAO — corporate number `1010403035475`; corporate-number assignment date 2025-07-02.
- Both are listed at 東京都港区芝2丁目2番12号5階.

These dates show that both legal entities existed before the February 2026 public token launch.

### Authoritative external attribution

Bunshun identifies Ken Matsui as the representative of 株式会社neu and describes neu as a representative member of NoBorderDAO. Related Bunshun coverage says Matsui handled the token's conception, development, and issuance.

This is materially stronger than the model that neu was merely an outside developer hired to issue a token. It is still not a substitute for the commercial registry.

### Required primary document

Obtain a certified `履歴事項全部証明書` for 合同会社NoBorderDAO. It should establish:

- all members;
- representative members;
- business-executing members;
- occupational executors;
- capital;
- purpose clauses;
- appointments, resignations, and amendments.

Until that document is obtained, do not promote social-media claims about WEiN, K Plan, or the complete membership structure to confirmed fact.

Sources:

- [株式会社NoBorder corporate-number record](https://houjin.jp/c/9010401190579)
- [合同会社NoBorderDAO corporate-number record](https://houjin.jp/c/1010403035475)
- [Bunshun: Matsui / neu and NoBorderDAO](https://bunshun.jp/articles/-/87454)
- [Bunshun background article](https://bunshun.jp/articles/-/87501?page=2)

## 3. Separate the legal entity, community product, and technical DAO

The current neu website describes code-governed DAO operations, smart-contract-linked proposals and voting, AI analysis of participation, and automatic token rewards. It also presents NoBorderDAO as an implementation/operation achievement.

The SANAET stack reproduced so far consists mainly of:

- an SPL token mint;
- a central distributor;
- operator-created reserve routing;
- probable Squads custody;
- Raydium liquidity and LP locking;
- standard transfers and swaps.

No repository evidence has yet identified:

- an on-chain proposal system;
- token-holder voting;
- a contribution-evaluation contract;
- automated contribution rewards;
- enforceable community or team vesting;
- autonomous treasury execution.

Absence of identification is not proof that none existed; relevant systems could be off-chain or still undiscovered. Publication should therefore distinguish:

| Layer | Current evidence |
| --- | --- |
| Japanese LLC named NoBorderDAO | Confirmed |
| Community/app participation | Publicly described |
| Decentralized autonomous on-chain governance | Not yet demonstrated |

Source:

- [neu corporate website](https://neu.inc/)

## 4. Compensation has a specific promised deliverable that is not yet publicly auditable

### Publicly announced sequence

- 2026-03-04: compensation, a token-name change, and an expert verification committee were announced.
- 2026-05-20: the compensation plan set a rate of `$0.01331` per eligible SANAET, payable in Solana USDC, and said a compensation smart contract would be published during July.
- 2026-06-10: the application site launched with wallet authentication and KYC.
- The original June 30 application deadline was later extended to July 31.
- Payments were described as beginning sequentially from July onward.

### Narrow current finding

As of 2026-07-23, this research pass did not find a publicly indexed:

- compensation program ID or smart-contract address;
- verified source-code repository;
- designated SANAET disposal address;
- funded USDC treasury;
- payout transaction ledger;
- completed-payment announcement;
- aggregate number or value of payments.

This does not prove that nobody has been paid. The deadline extension also makes post-July-31 settlement plausible. The precise finding is:

> A compensation smart contract was publicly promised for July, but no publicly disclosed address or verifiable implementation was located by this pass as of 2026-07-23.

The next direct questions are:

1. What is the compensation program ID or smart-contract address?
2. Who controls its upgrade and execution authorities?
3. What account funds the USDC payments?
4. What is the published payout ledger?

Sources:

- [ITmedia, 2026-03-04 announcement](https://www.itmedia.co.jp/news/articles/2603/04/news130.html)
- [Compensation application site](https://noborder-token-hosho.jp/)
- [Secondary report reproducing the 2026-06-10 official announcement](https://blog.esuteru.com/archives/10535808.html)
- [Secondary report describing the May 20 plan and July contract promise](https://jinacoin.ne.jp/sanaetoken-takaichi-20260608/)
- [July 14 Diet-session summary noting the July 31 extension](https://note.com/loyal_ivy9071/n/n36b89f893d7b)

## 5. The announced verification committee remains opaque

The March 4 announcement promised an expert verification committee to examine the facts and develop recurrence-prevention measures. This pass did not find a public:

- committee-member list;
- appointment document;
- terms of reference;
- meeting minutes;
- evidence register;
- interim findings;
- final report;
- notice that the committee was abandoned after project cancellation.

NoBorderNews later published extensive coverage while openly connected to project participants. Unless formally disclosed otherwise:

> NoBorderNews reporting is not the same thing as the promised expert verification committee.

Sources:

- [ITmedia report of the committee announcement](https://www.itmedia.co.jp/news/articles/2603/04/news130.html)
- [NoBorderNews project statement](https://nobordertokyo.com/posts/nobordernews-sanae)
- [NoBorderNews later coverage featuring Matsui](https://nobordertokyo.com/posts/matsui-ken-sanae-token-full-story-2026)

## 6. March 3 `CNw...` signatures are transaction-ready leads, not narrative proof

A Japanese tracing article supplied two exact signatures for exchange-origin funds entering `CNw...` on March 3:

- 700 SOL: `NDh35igZgMJQHfN32fNUikXjvL7WAxpkjYqAkcqsPzUiEteMcUdG156b1QTpGQj1dDgFjR9SCjiHMdjNUmCE87q`
- 600 SOL: `586tNNxH12RmfAcgPtT4f3E5G26bVBPXsGigqYZDvqpUvL6Fgaw4JW9g8r3N4HYY8PVetZ2efrVQDEW9VBXGtYGV`

The source's interpretive narrative is not adopted because earlier claims from the same analysis incorrectly treated reserve shards as retail buyers, liquidity provision as sales, CEX endpoints as ownership proof, and circumstantial routing as identity.

The signatures should be reproduced from raw transactions and used to enumerate every successful `CNw...` outflow:

- slot and block time;
- success/failure;
- fee payer and signers;
- native SOL and wSOL changes;
- SANAET swaps;
- USDC conversions;
- recipient accounts;
- CEX returns;
- newly created accounts;
- final residual balance.

Until complete, the evidence supports large operational funding entering an established project router during the crash, but not the claim that it was necessarily used for price support.

## 7. Deferred claims requiring primary documents

The following handoff claims are preserved but not promoted to confirmed findings in this repository update:

- neu's full officer/shareholder chronology;
- Yoichiro Aoki's exact role and reported 2024 resignation;
- reported capital of ¥84 million;
- reported Space View relationship;
- the complete NoBorderDAO three-member structure;
- WEiN and K Plan roles;
- historical NCC ownership or transfer.

Resolve these through certified registries, incorporation records, shareholder records, contracts, and contemporaneous archives.

## Updated organizational model

```text
neu existed before NoBorderDAO
        │
        ├── earlier corporate history requiring primary documents
        ├── reported NCC reservation contracts
        └── reported representative member of NoBorderDAO
                    │
                    ├── November token/investor materials
                    ├── February SANAET launch
                    ├── 650M operator-controlled ecosystem allocation
                    └── compensation and verification obligations
```

## Publication-safe bottom line

The reserve-dump theory continues to weaken: the visible reserves matched the published allocation structure, the known major reserve accounts did not sell, and the initial liquidity allocation was locked.

The stronger unresolved theory is that neu—reported by Bunshun as NoBorderDAO's representative member—may have connected SANAET entitlements to pre-existing off-chain contracts or LLC participation while the public launch presented the token primarily as a community incentive. That theory remains unproven until contracts, payment records, entitlement ledgers, and the certified NoBorderDAO registry are obtained.

Separately, the promised verification process and July compensation smart contract are not publicly auditable from the materials located as of 2026-07-23. The copied Deformo legal pages on `neu.inc` are a concrete transparency and evidence-quality problem, but not proof of token misconduct.
