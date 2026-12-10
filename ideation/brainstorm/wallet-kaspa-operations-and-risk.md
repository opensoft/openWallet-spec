# openWallet Kaspa Profile — Threats, Operations and Governance — Brainstorm

Status: brainstorm
Kind: architecture
Summary: Record the threat model, incident and recovery procedures, legal and privacy questions, cost and treasury model, exit and upgrade plan, dependency licences and cryptographic agility for the optional Kaspa profile and its Bitcoin commitments.
Topics: openwallet, kaspa, threat-model, incident-response, legal, cost, licensing, cryptographic-agility
Repository context: opensoft/openWallet-spec with cross-product references to opensoft/openMFA-spec
Captured: 2026-12-09

## Possible feats

- Ratify the Kaspa profile against a written threat model and runbook, not only a mechanism.
- Keep the certification history verifiable if the operator stops operating.
- Leave Kaspa, or survive a Kaspa hard fork, without breaking verification.

This note is non-normative. It is the companion to [distributed verification with Kaspa](wallet-kaspa-distributed-verification.md), which defines the mechanism. Nothing here is legal advice; the legal section lists questions for counsel.

In this note "ledger" means the Kaspa network, and "chain" keeps its openWallet meaning of a derivation chain of grants.

## Threat model for the ledger layer

Keys in play, kept separate so that one compromise does not grant the others' powers:

| Key | Holder | Power |
| --- | --- | --- |
| Entry signing keys | Certifiers, issuers, custodians | Sign individual log entries: a certification, an issuance, a revocation |
| Log signing key | Log operator | Signs log roots |
| Anchoring key | Log operator | Spends fees to write roots to Kaspa and Bitcoin |
| Standing-output key | Custodian or issuer | Spends a standing output, which revokes |

| Threat | Effect if unmitigated | Mitigation | Residual |
| --- | --- | --- | --- |
| Operator shows different histories to different verifiers | Verifiers disagree about who is revoked | Every verifier checks roots against the same Kaspa sequence and a consistency proof | None for verifiers that check; verifiers that skip the ledger are exposed |
| Stolen anchoring key | Attacker writes bogus roots to Kaspa | Roots are also signed by the log key, and each must be consistent with the last; an inconsistent or unsigned root is an alarm, not a state change | Fee balance can be drained; noise on the ledger |
| Stolen log signing key | Attacker appends entries and signs roots | Entries carry their own certifier or issuer signatures, so a forged issuance fails verification; the fork is visible on the ledger | False "revoked" entries cannot be forged either, but the log's availability and reputation suffer until the key is rotated |
| Stolen entry signing key | Forged certifications or issuances | Certifier and issuer keys follow openWallet custody rules; withdrawal of a certifier or issuer cascades to what it signed | Entries signed before detection must be reviewed one by one |
| Stolen standing-output key | Attacker revokes agents by spending their outputs | Separate custody; optional covenant limiting the spend to a "revoked" successor; monitoring | Denial of service. A spend cannot be undone; recovery is re-issuance |
| Verifier is fed a false view of Kaspa by a dishonest or eclipsed node | Verifier accepts a stale or fabricated state | Use a node the verifier controls, or several independent nodes; check proof of work; cross-check against the daily Bitcoin commitment | A verifier relying on one third-party endpoint remains exposed |
| Revocation transaction delayed or censored | Outside verifiers see "active" for longer | Union rule: the operator's state revokes at once; broadcast through several nodes; pay priority fees; receipts and grants are short-lived | A ledger-only verifier is late by the delay. High-impact actions should require the operator check as well |
| Reorganisation near the tip | A just-seen state is replaced | A confirmation depth set from measurement; refuse below it | Latency equal to the depth |
| Operator withholds log entries | Verifiers cannot build proofs | Mirrors outside the operator; fail closed | Availability depends on at least one honest mirror |
| Compromised mirror | Serves wrong or partial data | Proofs are self-verifying against anchored roots | Denial of service only |
| Kaspa prunes the anchors | Anchors not retrievable from ordinary nodes | Daily Bitcoin commitment, archival node, anchors stored in the log | See the event log and anchors note |
| Kaspa outage or rule change | No new anchors, or anchors unreadable | Degrade to operator-only verification, never to acceptance; missed anchors are recorded and retried | Outside verifiers lose independence for the duration |
| Public metadata | Observers infer activity from timing and volume | Batching, digests only, pseudonymous references, agent holders only | Timing of revocations is inherently visible |
| Loss of the fee wallet or anchoring key | Anchoring stops | Key backup under custody rules; a new anchoring key is introduced by a signed log entry | A gap in anchors, visible in the log |
| Quantum-capable attacker, long term | Signatures forgeable | See cryptographic agility | Open |

## Incident and recovery runbook

Each incident is recorded as a log entry, so the response is itself part of the anchored history.

| Incident | Detected by | Immediate action | Recovery |
| --- | --- | --- | --- |
| Mistaken revocation | Operator or holder report | None can undo it. Record a "revoked in error" entry that references the revocation | Re-issue: new standing, new output if stage 2 is in use, grants re-issued. Decide by policy whether receipts issued before the error are honoured |
| Standing-output key compromise | Unexpected spends; monitoring | Treat every spend as a real revocation; rotate the key; move unspent outputs to the new key | Re-issue the affected agents; incident entry naming the window |
| Anchoring key compromise | Unsigned or inconsistent roots on the ledger; drained balance | Introduce a new anchoring key by signed log entry; stop honouring the old one from a stated tree size | Top up fees; publish the incident; verifiers ignore roots from the old key after that size |
| Log signing key compromise | Root signatures the operator did not make; a visible fork | Freeze issuance; rotate the key by an entry signed with a pre-declared recovery key | Verifiers follow the branch consistent with the Bitcoin commitments made before the incident |
| Certifier or issuer key compromise | Report, or entries the holder disputes | Withdraw the key; cascade to entries it signed after the stated time | Re-certify or re-issue what was legitimate |
| Equivocation detected | A verifier or witness finds two roots for one tree size | Publish both roots; halt reliance on the log | Independent review; the operator's standing as log operator is in question |
| Missed anchors | Monitoring; gap in the log | Retry; if the gap approaches the pruning window, use the operator's own Bitcoin transaction for that day | Record the gap |
| Archival node data loss | Comparison of node holdings with the log | None urgent: anchors are in the log and committed to Bitcoin | Re-sync from another archival source if one exists; record what could not be recovered |
| OpenTimestamps calendars unavailable | Daily job alert | Retry across calendars; fall back to the operator's own transaction before the window closes | Record the method used that day |
| Kaspa unavailable | Node and anchor failures | Continue issuing and revoking in operator state; queue anchors | Anchor the backlog with one root; outside verifiers are told the ledger was stale |
| A hosted model changes silently | Behavioral drift across many agents on one model identifier | Raise a model-level incident; do not auto-revoke | If confirmed, withdraw the model identifier, which cascades |

### Succession

If the operator can no longer operate the log:

- **History survives without the operator.** The log has mirrors, and every root older than a day is committed to Bitcoin. Anyone holding a copy can prove what was certified and revoked up to the last anchor.
- **Current state goes stale.** With no new anchors, a verifier cannot tell "still active" from "operator gone". The profile should define a staleness limit: after a stated time without a signed root, exercises that need current revocation are refused.
- **Handover.** A successor operator is introduced by an entry signed with the outgoing log key, or with a pre-declared recovery key held in separate custody, and anchored. The successor continues the same log.
- **Wind-down.** A final "log closed" entry is anchored on Kaspa and Bitcoin. Standing outputs are spent, or left with the closing entry stating that they no longer carry meaning.
- **Preparation that must exist beforehand:** the recovery key and its custodian, at least one mirror outside the operator, and a published statement of the staleness limit.

## Certifiers on the log

The certifier model is defined in openMFA's agent authentication note. Its ledger-facing part belongs here: certifier registered, certifier scope changed and certifier withdrawn are log entries like any other, so a verifier can establish from public data whether a certifier was in standing, and for which scope, at the time it signed. Which certifiers a relying party trusts stays that party's own configuration; the log records facts, not trust.

## Legal and privacy questions

Not legal advice. These are the questions to put to counsel before any stage is operated.

**Jurisdiction for holding and spending KAS and BTC**

- Mainland China: a joint notice of 6 February 2026 from the People's Bank of China and seven other bodies restates that virtual-currency-related business activity in the mainland is illegal financial activity, and replaces the 2021 notice. Until counsel advises otherwise, no fee wallet, anchoring job, standing-output key or ledger node should be operated by a mainland entity or from mainland infrastructure. Whether a mainland party may run the read-only verifier is a question for counsel, not an assumption.
- Elsewhere: the accounting and tax treatment of holding the fee balances and of each fee payment; whether any licensing regime treats writing data to a public ledger on behalf of customers as a regulated activity; sanctions and export considerations for the software.

**Personal data and erasure**

- The design writes digests and events only, restricts standing outputs to agent holders, and salts small values. That reduces exposure; it does not settle the legal question.
- The European Data Protection Board adopted the final version of its Guidelines 02/2025 on processing personal data through blockchain technologies on 7 July 2026. It stresses design-stage measures and a data protection impact assessment, and includes a section on the right to erasure. The public consultation recorded open questions on whether public keys, wallet addresses and other on-ledger identifiers are personal data.
- Questions: whether a digest of a wallet reference for an agent operated by an identifiable person is personal data; whether deleting the salt and the off-ledger record satisfies an erasure request; who is controller for entries written by an independent certifier.
- Working rule until answered: no holder class that is or represents a natural person is written to the ledger, and an impact assessment is completed before stage 1 goes live.

**Health-related deployments**

- No protected health information, and no reference derived from a patient or practitioner identifier, is written to the log or the ledger. Patient and practitioner holder classes are out of scope for this profile.

**Evidence value**

- Whether an anchored record is accepted as evidence of time and integrity varies by jurisdiction. The individual IETF draft on Bitcoin-anchored temporal proofs itself notes that such use implies no legal or evidentiary attestation in a jurisdictional sense.

## Cost and treasury model

Unit figures are those found on 2026-12-09 and will move. Quantities are for the operator to supply.

| Driver | Unit cost found | Scales with | Note |
| --- | --- | --- | --- |
| Kaspa anchor transactions | Average fee reported below $0.001 | Events per day, or batches per day | Negligible at any plausible volume |
| Daily OpenTimestamps commitment | Free | Fixed, one per day | No service guarantee; fallback is one Bitcoin fee |
| Monthly Bitcoin checkpoint | Average fee reported around $0.32 | Twelve a year | Bitcoin fees vary widely with congestion |
| Standing outputs (stage 2) | About 0.2 KAS or more held per output, recovered on spend | Number of agent holders | Capital locked, exposed to KAS price movement, not an expense |
| Archival Kaspa node | Not established. Kaspa's own wiki describes the data as huge | Time, network usage, block rate | Measure before committing; a second node doubles it |
| Mirrors and proof store | Ordinary hosting | Log size | Small |
| Verifier tool and SDK upkeep | Engineering time | Kaspa upgrades, format changes | Recurs at each hard fork |
| Monitoring and on-call | Staff time | Number of jobs and nodes | The largest real cost |
| Legal and privacy review | Professional fees | Jurisdictions | Before go-live and on change |

Treasury policy to define:

- A minimum and maximum fee balance for each asset, with a top-up threshold and an approver. Hold no more than operations need.
- Who may spend, under what custody, and how spends are reconciled against anchors in the log.
- How KAS locked in standing outputs is accounted for and reported.
- What happens when a balance runs out: anchoring pauses, issuance and revocation continue in operator state, and the gap is recorded.

## Exit and upgrade plan

**Upgrades.** Kaspa has changed consensus rules by hard fork roughly yearly: Crescendo in May 2025 and Toccata in June 2026, the second of which introduced a new transaction version.

- Track announced hard forks; upgrade nodes and the SDK before activation; rehearse an anchor and a verification on testnet first.
- Pin the SDK and node versions the shipped components were tested with, and publish them with the conformance vectors.
- The verifier must keep verifying anchors written under earlier transaction formats.

**Exit.** Leaving Kaspa must not break verification of what was anchored there.

1. Announce the change in a log entry, with a date.
2. Anchor to the new ledger and to Kaspa in parallel for an overlap period.
3. Write a final Kaspa anchor whose entry states the successor.
4. Spend the standing outputs, or leave them and rely on the closing entry.
5. Keep the archival node's holdings, or the anchor-only archive, for as long as old anchors may need to be shown.

The Bitcoin commitments run throughout and are independent of Kaspa, so history remains provable whatever happens to the fast anchor. This is the practical reason for the anchoring interface: the exit is a second implementation plus the steps above.

## Dependency licences

openWallet is Apache-2.0. Licences read from each repository on 2026-12-09:

| Dependency | Use | Licence | Compatibility note |
| --- | --- | --- | --- |
| `kaspanet/rusty-kaspa` (node, SDK, WASM bindings) | Node, anchor writer, verifier | ISC | Permissive |
| `opentimestamps/rust-opentimestamps` | Proof parsing and verification | MIT or Apache-2.0 | Permissive. Last commit 2023-04; check that it covers what is needed |
| `opentimestamps/python-opentimestamps` | Proof library | LGPL-3.0-or-later | Copyleft library licence |
| `opentimestamps/opentimestamps-client` | Command-line client | LGPL-3.0-or-later | Running it as a separate program is the simplest use |
| `opentimestamps/javascript-opentimestamps` | Proof library | LGPL-3.0 | Last commit 2022-03 |
| `opentimestamps/opentimestamps-server` | Private calendar, if run | LGPL-3.0-or-later | Operated as a service, not shipped |

Questions for the licence review:

- Whether shipped components link an LGPL library, and if so whether the obligations can be met, or whether the permissive Rust library or a separate-process client is used instead.
- The OpenTimestamps proof format is small and documented; an independent implementation of verification is an option and also serves the independence goal.
- Transitive dependencies of each were not examined.
- As with the model weights in openMFA, a dependency's code licence is not the last word: check any bundled data or generated artefacts.

## Cryptographic agility

| Element | Algorithm today | Fixed by | Replacement path |
| --- | --- | --- | --- |
| Wallet possession proof | Ed25519, in openMFA's `wallet-ed25519-possession.v0` | The method identifier | A new method identifier; both accepted during transition |
| Log hashing | SHA-256 in the illustrative payload | The payload version byte and log identifier | New version byte; a log entry declares the change and the tree size at which it applies |
| Entry and root signatures | To be chosen | A signature-suite identifier in each entry | New suite identifier; old entries stay verifiable under the old suite |
| Kaspa transaction identifiers | Kaspa's own; the current transaction version commits to the payload through a BLAKE3 digest | Kaspa consensus | Follows Kaspa hard forks; the verifier keeps older formats |
| Kaspa transaction signatures | Kaspa's own elliptic-curve signatures | Kaspa consensus | Follows Kaspa |
| OpenTimestamps and Bitcoin | SHA-256 based | Their protocols | Outside this project's control |

Rules:

- Every format carries a version or suite identifier; nothing is implied by position or length.
- A change of algorithm is itself a signed, anchored log entry stating where it takes effect.
- Old material stays verifiable. Verifiers never drop support for a suite while entries under it are still relied on.

On quantum-capable attackers, as design reasoning and not a tested claim: the commitments here are hash-based, and hashes are expected to weaken far less than signatures. Signatures are the exposure. A signature that was timestamped on Bitcoin before signature forgery became practical remains evidence that the entry existed then, which is a further reason for the daily commitment. A migration path for wallet keys and for Kaspa itself is outside this note.

## Open decisions

- The staleness limit after which a missing signed root means "refuse".
- The recovery key: who holds it and under what custody.
- Whether mistaken revocations invalidate receipts issued before the error.
- Whether witnesses outside the operator co-sign roots before they are anchored.
- Which entity, in which jurisdiction, operates the fee wallets and nodes.
- Treasury limits and the approver.
- Which OpenTimestamps implementation is shipped.
- The signature suite for entries and roots.

## Limits of this note

- The threat model is reasoned, not tested; no adversarial exercise was run.
- Legal points are a reading of secondary reports and one regulator's published guidelines by title and summary, not legal analysis.
- Cost figures are averages from single sources; the archival node's size was not established.
- Licences were read from top-level licence files only.
- Kaspa's signature scheme and the detailed behaviour of covenants were not verified from source.

## Sources

- Kaspa improvement proposals: <https://github.com/kaspanet/kips>
- Kaspa node software and licence: <https://github.com/kaspanet/rusty-kaspa>
- Kaspa wiki, archival node set-up: <https://wiki.kaspa.org/node>
- Toccata transaction format: <https://docs.kaspa.org/toccata/transaction-v1>
- OpenTimestamps repositories and licences: <https://github.com/opentimestamps>
- Bitcoin-anchored temporal proof, individual IETF draft: <https://datatracker.ietf.org/doc/html/draft-fassbender-scitt-time-anchor-07>
- Fee averages: <https://www.spark.money/tools/bitcoin-vs-kaspa>
- China, joint notice of 6 February 2026: <https://www.caixinglobal.com/2026-02-07/china-reinforces-crypto-ban-maps-rules-for-real-world-asset-tokens-102412498.html>, <https://hankunlaw.com/en/portal/article/index/cid/8/id/16362.html>, <https://www.reedsmith.com/articles/china-s-new-regulatory-framework-on-rwa-tokenisation-stablecoins-and-other-virtual-currency-activities/>
- European Data Protection Board, Guidelines 02/2025, version 2.0: <https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202502_blockchain_v2_en.pdf>
- European Data Protection Board, report on the public consultation: <https://www.edpb.europa.eu/system/files/2026-07/edpbreport_publicconsultaton_guidelines_blockchain_202502_en.pdf>

## Relationships

[Distributed verification with Kaspa](wallet-kaspa-distributed-verification.md) defines the mechanism, stages and authority rules this note supports. [Verification references and custody](wallet-mfa-verification-references.md) supplies the custody ceilings for the keys listed here. [Event log and ledger anchors](wallet-event-log-and-anchors.md) holds the log format and anchoring cadence. The certifier model is in openMFA's agent authentication note, currently on a working branch: <https://github.com/opensoft/openMFA-spec/blob/claude/kind-hopper-f7vqdm/ideation/brainstorm/openmfa-agent-authentication.md>. Adopting any of this requires an OpenSpec change in this leg.
