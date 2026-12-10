# openWallet Distributed Verification with Kaspa — Brainstorm

Status: brainstorm
Kind: architecture
Summary: Recommend how an optional Kaspa profile lets any verifier check wallet keys, agent composition, standing and revocation without depending on the registry operator, staged from anchored status checks to on-ledger standing outputs.
Topics: openwallet, kaspa, distributed-verification, revocation, transparency-log, anchoring, agent-profile
Repository context: opensoft/openWallet-spec with cross-product references to opensoft/openMFA-spec
Captured: 2026-12-09

## Possible feats

- Let an outside verifier check standing and revocation at exercise without calling the operator's service.
- Make it impossible for a registry operator to show different histories to different verifiers.
- Pilot agent standing as an unspent Kaspa output that any ordinary node can check.

This note is non-normative. It records a design conversation and a recommended direction. It changes no capability, contract, `kind:` value or finding code. Each stage needs an OpenSpec change in this leg before it is adopted.

In this note "ledger" means the Kaspa network. "Chain" is left to mean what it already means in openWallet: the derivation chain of grants.

## The problem

openWallet requires revocation to be checked at exercise, not trusted from issuance. Today the only place to check is the operator's own state. That works inside one organisation and weakens across organisations:

- A verifier in another organisation must call the operator and trust the answer.
- The operator can be unavailable, which forces a choice between refusing and trusting stale state.
- Nothing stops an operator, or someone who has compromised it, from giving verifier A one history and verifier B another. This split view is the characteristic weakness of a privately run registry.

"Distributed" here means that any party holding the wallet reference can establish the current declared keys, the agent's declared composition, the holder's standing and the state of a grant from public data and signatures, with the same answer for everyone.

## What Kaspa contributes, and what it does not

| Kaspa contributes | Kaspa does not contribute |
| --- | --- |
| One public ordering of events that no single party controls, so a split view is detectable | Proof of what is running; that remains composition evidence and behavioral checks in openMFA |
| Confirmation in seconds, so a revocation is publicly visible almost at once | Storage of history; ordinary nodes prune block data after roughly 30 hours |
| Current-state lookups from any ordinary node, because nodes keep the unspent-output state after pruning | Confidentiality; everything written is public |
| Native one-time spending, which gives one-time consumption without a shared database | A general-purpose contract runtime on layer 1 |

Facts as found on 2026-12-09, from Kaspa's improvement proposals and documentation:

| Fact | Status | Source |
| --- | --- | --- |
| Ordinary transactions may carry an arbitrary payload | Live since the Crescendo hard fork, 5 May 2025 | KIP-14, integration guide |
| Covenants: a script can constrain the successor output; outputs can carry a binding back to the input that authorised them | Live since the Toccata hard fork, 30 June 2026 | Toccata documentation |
| Consensus checks the covenant lineage link only; the script must enforce that each transition is correct | As documented | Toccata documentation |
| Application lanes: transactions tagged with a lane get a lane-local sequencing commitment, with proofs proportional to that lane's activity; inactive lanes are evicted from the active set and re-anchor when they reappear | KIP-21, status Active, created 2026-02-17 | KIP-21 |
| Storage mass penalises small outputs; wallets were advised to avoid outputs below about 0.2 KAS | KIP-9, status Active | KIP-9 |
| Proofs that a transaction was included, verifiable after pruning | KIP-6, status **Draft**; not available | KIP-6 |
| No general-purpose virtual machine on layer 1; the verifiable-programs track is a prototype | As reported | Secondary sources |

## Principles

1. **Kaspa is a profile, never the core.** openWallet's core stays holder-agnostic and ledger-neutral. Kaspa support arrives as a new capability over the same core, in its own contract family, the way the agent profile did. A domain that adopts no ledger remains conformant and is refused by nothing.
2. **An anchoring interface, not a hard dependency.** The profile is written against a small interface (commit a digest, read current state, read ordered events) so another ledger can implement it and Kaspa can be replaced.
3. **The wallet reference still attests and never identifies.** A ledger address or output is not a subject identifier and does not become a prerequisite for resolving a subject or reconstructing a record.
4. **Digests and events only.** No prompt contracts, tool manifests, templates, personal data, biometric data or keys are written to a log or to the ledger. Small components are salted before hashing.
5. **Revocation is the union.** A grant or standing is revoked if either the operator's state or the ledger says so. The ledger can make a verifier refuse; it can never make a verifier accept what the operator has revoked.
6. **Fail closed.** A verifier that cannot establish current state at the required confirmation depth refuses, as any exercise requiring current revocation already does.
7. **Every repository gate stays offline.** No validator or test reads the ledger. Ledger behavior is runtime verifier behavior; conformance is tested against recorded fixtures.
8. **No score enters revocation.** Composition change still revokes immediately with no threshold. Nothing statistical is written to the ledger as a revocation cause.

## Recommended path

| Stage | What it adds | Needs on Kaspa | Maturity | Recommendation |
| --- | --- | --- | --- | --- |
| 1. Anchored status checks | Verifiers read an append-only event log and check it against roots anchored on Kaspa | Transaction payloads only | Mature | **Do first** |
| 2. Standing outputs | An agent holder's standing is an unspent output; spent means revoked | Ordinary outputs; covenants optional | Outputs mature, covenants young | **Pilot next, agent wallets only** |
| 3. openWallet lane | All openWallet operations are layer-1 transactions in one lane with its own sequencing commitment | Lanes (KIP-21) | Young, oriented to zero-knowledge provers | Later |
| 4. Freshness beacon | Challenge nonces and probe selection draw on a recent block hash | Reading block headers | Mature | Optional at any stage |

### Stage 1 — Anchored status checks

The operator keeps an append-only Merkle log of events: key declared, key retired, composition declared, grant issued, grant revoked, standing revoked, re-issued. Each log root is written into a Kaspa transaction payload, per event or in short batches.

A verifier, at exercise:

1. Obtains the relevant log entries and inclusion proofs from the operator or from any mirror.
2. Checks issuer and custodian signatures on the entries.
3. Checks the inclusion proofs against a log root, and that root against the payload of a Kaspa transaction at the required confirmation depth.
4. Checks a consistency proof from the last root it accepted to the current one, which shows nothing was removed or reordered.
5. Applies the union rule with whatever the operator's service says, and refuses if it cannot reach the required depth.

What this achieves: the operator can no longer equivocate, because every verifier checks against the same public sequence of roots. What it does not achieve: availability. The log entries themselves are off the ledger, so at least one mirror outside the operator's control is needed for verification to survive the operator being offline.

The log design, the Kaspa payload, the daily OpenTimestamps commitment to Bitcoin, the monthly Bitcoin checkpoint and the archival Kaspa node are specified in [event log and ledger anchors](wallet-event-log-and-anchors.md). This stage reuses them unchanged and adds the verifier procedure above.

### Stage 2 — Standing outputs (pilot for agent wallets)

Idea: represent an agent holder's standing as one small output on Kaspa. While the output is unspent the standing is active. Spending it is the revocation. Because every node keeps the current unspent-output state even after pruning history, any ordinary node can answer "is this agent's standing active?" with no archival node and no log lookup.

| Aspect | Design |
| --- | --- |
| What gets an output | One per agent holder at first. Grants do not need their own: openWallet already revokes a holder's outstanding grants when its standing is revoked, so one lookup covers the derivation chain. |
| What the output commits to | A digest binding the wallet reference digest, the declared composition hash and the issuer. Nothing readable. |
| Who can spend it | The custodian or issuer key, to revoke. |
| Composition change | Spend the output and, on re-issuance, create a new one committing to the new composition hash. A changed agent is a different agent on the ledger as well. |
| Optional covenant | Restrict the output so it can only be spent to a "revoked" state or to a successor bound to the same lineage. Consensus checks only the lineage link, so the script must enforce the transition rules. Treat as an enhancement; plain outputs are enough for the pilot. |
| Cost | Fees are small, but storage mass penalises small outputs. Plan for each standing output to hold on the order of 0.2 KAS or more, recovered when it is spent. To be measured. |
| Ordering | Revoke in the operator's state first, then spend. Under the union rule a verifier refuses as soon as either is visible. |

What this achieves: a current-state check that does not depend on the operator, on a mirror, or on Kaspa's history. What it does not achieve: the history of when and why. That stays in the log with its Bitcoin commitments.

One-time consumption by the same mechanism, for example a receipt or a single-use grant that is consumed by being spent, is possible later. It is deliberately left out of the pilot because writing each use to a public ledger reveals usage patterns.

Why agent wallets only: an agent holder's composition and standing are operational facts about software. For any holder class that is or represents a person, public per-holder outputs raise privacy questions this note does not answer.

### Stage 3 — An openWallet lane

Kaspa lanes give an application its own ordered stream of layer-1 transactions with a lane-local sequencing commitment. Putting openWallet operations in one lane would let any verifier read and prove the ordered stream directly from Kaspa, without the operator's log as intermediary.

Reasons to wait: the feature is months old, it is designed around zero-knowledge provers, inactive lanes are evicted from the committed active set and re-anchor on reappearance, and stage 1 already removes equivocation with far less machinery.

### Stage 4 — Freshness beacon

A recent Kaspa block hash is a public value nobody could have predicted. Mixing it into a challenge nonce, and into the selection of behavioral probes in openMFA, lets anyone audit afterwards that the challenge was fresh and the probes were not chosen to suit the subject. It needs only block headers and can be adopted at any stage.

## Shipping model: complete by default, independently verifiable by design

Intent from the owner in the design conversation of 2026-12-09: openWallet ships every part of the Kaspa integration, so no adopting party has to build one, and the formats are open, so any party may build its own and check the results for itself.

What ships:

| Component | Role | Who runs it |
| --- | --- | --- |
| Log service | Appends events, issues inclusion and consistency proofs | Operator |
| Anchor writer | Writes log roots to Kaspa; runs the daily OpenTimestamps and monthly Bitcoin commitments | Operator |
| Standing-output manager (stage 2) | Creates and spends standing outputs | Operator |
| Verifier library and command-line tool | Walks the proof path and applies the authority rules | Any relying party |
| Mirror | Serves log entries and proofs | Operator, and at least one outside party |
| Node configuration | Archival Kaspa node set-up and monitoring | Operator |
| Specification and conformance vectors | Entry, payload and proof formats, with recorded fixtures | Published in this leg |

What a relying party needs:

- **To verify:** the shipped verifier and a Kaspa node endpoint. Reading is free; a verifier holds no KAS and no keys.
- **To issue or anchor:** the shipped writer, a fee balance and custody for the anchoring key.

What independence requires:

- Using the shipped verifier removes trust in the operator's server but not in the operator's software. A party that wants to depend on neither reads the published formats, writes or audits its own verifier, and points it at a Kaspa node and Bitcoin headers it controls.
- That is only possible if the formats are specified completely enough to implement from the document alone. The specification and conformance vectors are therefore deliverables, not documentation after the fact.
- A second, independent verifier implementation that agrees with the shipped one on the vectors is the strongest evidence that the specification is complete. Whether to require one before ratification is an open decision.

## Authority and failure rules

| Situation | Rule |
| --- | --- |
| Operator says revoked, ledger says active | Revoked |
| Operator says active, ledger says revoked | Revoked |
| Ledger unreachable or below confirmation depth | Refuse, for any exercise requiring current revocation |
| Operator unreachable, ledger and a mirror reachable | Proceed on ledger and log evidence, if the relying domain's policy allows ledger-only verification |
| Log root on ledger is inconsistent with the previous accepted root | Refuse, and treat as evidence of equivocation or compromise |
| A standing output is spent by an unexpected key | Revoked, and raise an incident; a spend cannot be undone |

Confirmation depth is a profile parameter to be set from measurement, not assumed.

## How this sits with existing openWallet rules

| Existing rule | Effect on this profile |
| --- | --- |
| Revocation is checked at exercise, not trusted from issuance | The profile's whole purpose: give outside verifiers a way to do this |
| Revoking standing revokes the holder's outstanding grants | One standing output per agent holder is sufficient in stage 2 |
| An agent is its composition; any change revokes immediately, with no tolerance band | A composition change spends the standing output; nothing statistical is recorded |
| A declared key's declaration is append-only; retirement is a state change | Key events are log entries; the log's append-only property is now publicly checkable |
| The capability is an authority control, never an identity substrate | A ledger address or output is never a subject identifier |
| Consumers pin and never fork; needs a profile cannot express go upstream | Kaspa support is a profile over the core |
| Every gate is offline | No gate reads Kaspa; fixtures only |
| Machine keys do not move casually | No existing capability id, `kind:` value or finding code is renamed or reused |

## Durability

Kaspa is used for ordering, speed and current state, not for keeping history.

- Ordinary nodes prune block data after roughly 30 hours, and native proofs of inclusion that survive pruning are still a draft proposal.
- History is therefore protected off Kaspa: the log is kept in several copies, its root is committed to Bitcoin daily through OpenTimestamps and monthly in the operator's own transaction, and an archival Kaspa node keeps the anchor transactions retrievable.
- Standing outputs avoid the problem for current state only.

## Risks

- **Young features.** Covenants and lanes went live in mid-2026. Stage 1 avoids both.
- **A smaller network.** Kaspa has far less accumulated work behind it than Bitcoin, which is why Bitcoin holds the durable commitments.
- **Irreversibility.** A mistaken or malicious spend of a standing output is a real revocation. Custody of the spending key matters as much as custody of an issuer key.
- **Public metadata.** Timing and frequency of events are visible even when contents are digests.
- **Operational load.** Fee balances, an archival node, mirrors and a verifier tool all have to be run and monitored.
- **Dependency.** A ledger outage or rule change must degrade to operator-only verification, never to acceptance.

## Open decisions

- Whether this is one capability or two (anchoring, and standing outputs).
- Whether a second, independent verifier implementation must agree on the conformance vectors before ratification.
- The anchoring interface, and whether a second ledger implementation is required before the first is ratified.
- Confirmation depth for status checks and for revocation.
- Who runs log mirrors, and what a mirror must serve.
- Whether stage 2 uses plain outputs or covenants, and the amount each output holds.
- Whether any non-agent holder class may ever have a standing output.
- Whether ledger-only verification is allowed when the operator is unreachable, and who decides per domain.
- Which key spends a standing output, and its custody ceiling.

## Limits of this note

- Nothing was tested against Kaspa. Costs, confirmation times and node interfaces are from documentation and proposals.
- That ordinary nodes retain the unspent-output state after pruning is from the protocol's design and secondary descriptions; the exact node interface for looking up one output was not checked.
- The 0.2 KAS figure is guidance in KIP-9 for avoiding large storage mass, not a measured minimum for this use.
- Covenant behavior is from the Toccata documentation as retrieved; no script was written.
- Legal and regulatory treatment of holding KAS and of publishing these events was not examined.

## Sources

Kaspa improvement proposals, read from `kaspanet/kips` at commit `d832dbd`:

- KIP-6, proof of chain membership (Draft): <https://github.com/kaspanet/kips/blob/master/kip-0006.md>
- KIP-9, storage mass (Active): <https://github.com/kaspanet/kips/blob/master/kip-0009.md>
- KIP-14, Crescendo hard fork and payloads: <https://github.com/kaspanet/kips/blob/master/kip-0014.md>
- KIP-15, sequencing commitment and accepted-transactions archival node: <https://github.com/kaspanet/kips/blob/master/kip-0015.md>
- KIP-21, partitioned sequencing commitment and lanes (Active): <https://github.com/kaspanet/kips/blob/master/kip-0021.md>

Kaspa documentation and secondary sources:

- Toccata transaction format, covenants and lanes: <https://docs.kaspa.org/toccata/transaction-v1>
- Transaction payload guide: <https://docs.kaspa.org/integrate/transaction-payload>
- Pruning and archival mode: <https://www.kaspalytics.com/learn/glossary>
- How Kaspa handles old history: <https://kaspa.news/articles/old-data-new-problem-how-five-blockchains-deal-with-their-own-history>
- Toccata activation and programmability status: <https://www.disruptionbanking.com/2026/07/25/kaspa-vs-quai-in-2026-too-early-to-call-despite-kaspas-head-start/>, <https://kaspaexplained.com/status>

openWallet artifacts in this leg:

- `openspec/specs/openxwallet/spec.md`
- `openspec/specs/openxwallet-agent-profile/spec.md`
- `openspec/changes/add-composition-drift-cascade/proposal.md`

## Relationships

[Wallet and MFA overview](wallet-mfa-overview.md) maps the authentication packet this profile extends. [Threats, operations and governance](wallet-kaspa-operations-and-risk.md) holds the threat model, runbook, legal questions, cost model, exit plan, licences and cryptographic agility for this profile. [Verification references and custody](wallet-mfa-verification-references.md) defines the custody ceiling that applies to any key spending a standing output. [Event log and ledger anchors](wallet-event-log-and-anchors.md) specifies the log, anchors, Bitcoin commitments and archival node. The agent certifier model that the log's certification events follow is in openMFA's agent authentication note, currently on a working branch: <https://github.com/opensoft/openMFA-spec/blob/claude/kind-hopper-f7vqdm/ideation/brainstorm/openmfa-agent-authentication.md>. Adopting any stage requires an OpenSpec change in this leg and a Speckit feature.
