# openWallet Event Log and Ledger Anchors — Brainstorm

Status: brainstorm
Kind: architecture
Summary: Specify the append-only event log for wallet and agent-certification events and its anchors: Kaspa per event, a daily OpenTimestamps commitment and a monthly checkpoint on Bitcoin, and an archival Kaspa node.
Topics: openwallet, transparency-log, kaspa, bitcoin, opentimestamps, anchoring, revocation, agent-profile
Repository context: opensoft/openWallet-spec with cross-product references to opensoft/openMFA-spec
Captured: 2026-12-09

## Possible feats

- Publish wallet and certification events to an append-only log that anyone can check and nobody can backdate.
- Anchor the log on Kaspa within seconds, and commit it to Bitcoin daily and monthly.
- Keep every anchor retrievable and provable after Kaspa prunes it.

This note is non-normative. It changes no capability, contract, `kind:` value or finding code; adopting it requires an OpenSpec change in this leg.

**Ownership.** Decided by the owner in the design conversation of 2026-12-09: the log and its anchors belong to openWallet, because the log records wallet events. openMFA is a consumer that reads it. This design was first drafted in openMFA's agent authentication note and moved here on that decision.

In this note "ledger" means a public network such as Kaspa or Bitcoin. "Chain" keeps its openWallet meaning of a derivation chain of grants.

The aim is a record that a third party can check without trusting the registry operator, and that nobody, the operator included, can backdate or quietly edit.

## Immutable history, not an immutable fingerprint

An agent's composition changes and revocation must be immediate, so a single immutable fingerprint is the wrong shape. What should be immutable is the history: an append-only sequence of events in which each change is a new entry. openWallet already treats a declared key's declaration as append-only, with retirement recorded as a state change, so this extends an existing pattern instead of adding a new one.

| Anchoring gives | Anchoring does not give |
| --- | --- |
| Proof that composition hash H was certified for an agent on a date, checkable by anyone holding the record | Proof of what is running now; composition evidence and the behavioral challenge in openMFA still do that |
| A public, ordered trail when a model or harness is withdrawn and agents cascade | Storage of the records themselves; the ledger holds only a commitment |
| Protection against rewriting by the registry operator | Faster or more authoritative revocation than the wallet's own state |

## Design rules

- **Events and digests only.** Wallet events: key declared, key retired, composition declared, standing revoked, grant issued, grant revoked, re-issued. Agent certification events, whose content openMFA's certifier model defines: certifier registered, certifier scope changed, certifier withdrawn, component registered, component withdrawn, agent certified, certification ended, behavioral template enrolled. Each entry carries digests and signatures: composition hash, model and harness identifiers, certifier or issuer signature, scope digest, template digest.
- **Never on the log or the ledger:** prompt contracts, tool manifests, probe families, behavioral templates, transcripts, scores, drift signals or keys.
- **Salt small components.** A digest of a short parameter set or a small manifest can be found by brute force. Salt it, and keep the salt with the record.
- **Pseudonymous references.** A log entry names an agent by a digest of its wallet reference, so the log does not publish who was revoked to someone who does not already hold the reference.
- **The ledger is the audit record, not the authority for the operator's own verifiers.** At exercise time the wallet's revocation state decides, and a verifier that cannot read current state fails closed. For outside verifiers the union rule in the distributed verification note applies: revoked if either the operator's state or the ledger says so.

## Structure: a transparency log with three anchors

Chosen direction, from the owner in the design conversation of 2026-12-09. It stays non-normative until an OpenSpec change records it.

1. **Log.** An append-only Merkle log of the events above, as used for certificate transparency. It issues inclusion proofs for single entries and consistency proofs between successive roots, which is what demonstrates that nothing was removed or reordered.
2. **Fast anchor on Kaspa.** The log root is written to Kaspa per event or in short batches.
3. **Daily commitment to Bitcoin through OpenTimestamps.** Once a day the log root is timestamped on Bitcoin at no cost, inside Kaspa's pruning window.
4. **Monthly checkpoint on Bitcoin.** Once a month the root of the whole log is committed to Bitcoin in a transaction the operator controls.
5. **Archival Kaspa node.** The operator keeps an archival node so the Kaspa anchors themselves stay retrievable.

A third party verifies a record by following: entry → inclusion proof → log root → Kaspa transaction payload (recent, or from the archival node) → daily log root (consistency proof) → OpenTimestamps proof to a Bitcoin block → monthly Bitcoin checkpoint.

## Using Kaspa

Facts as found on 2026-12-09:

| Property | Finding | Consequence |
| --- | --- | --- |
| Arbitrary data | Since the Crescendo hard fork (5 May 2025, KIP-14), ordinary transactions may carry a payload. The official integration guide exposes it as one field on a wallet send and puts the practical ceiling near 25 KB. | A root commitment needs roughly 50 bytes: a tag, a version, the log size and a 32-byte root. |
| Speed | 10 blocks per second; Kaspa's own site describes full confirmation in about 10 seconds. | A revocation becomes publicly provable within seconds, which suits the revoke-immediately rule. |
| Cost | Average fee reported below $0.001. | Anchoring per event is affordable; batching is an optimisation, not a necessity. |
| **Pruning** | An ordinary node discards block data older than roughly 30 hours unless it runs in archival mode. | The payload is not retrievable from ordinary nodes after about a day. See below. |
| Programmability | Toccata (30 June 2026) added native covenants, zero-knowledge verification opcodes and consensus-level tokens. There is no general-purpose virtual machine on layer 1; the vProgs track is still a prototype. | Plain payload anchoring needs none of this. Covenants are an optional later step. |
| Layer 2 | Igra, an EVM layer 2, launched a public mainnet on 19 March 2026. | A registry contract could live there, with layer-2 risk added. |

Pruning is the constraint that shapes the design:

- Keep an archival Kaspa node under deployment control. See "Archival Kaspa node" below.
- Store every anchor transaction, its accepting block reference and whatever inclusion evidence is available inside the log itself, so the proof does not depend on a third party's node or explorer.
- Proofs of inclusion that survive pruning have been proposed for Kaspa (chain-membership proofs, and an accepted-transactions archival node built on the sequencing commitment). Whether they are usable on mainnet was not confirmed.
- This is why a Bitcoin commitment inside the pruning window is required and not merely a precaution.

Illustrative payload, not a contract:

```
magic      4 bytes   "OMFA"
version    1 byte
log_id     8 bytes
tree_size  8 bytes
root       32 bytes  SHA-256 Merkle root of the log at tree_size
```

Later options on Kaspa, not needed for a first version:

- **Covenant-carried records.** Each agent's record becomes a chain of outputs in which the spending rule enforces that the next state extends the previous one, so append-only history is enforced by consensus. The tooling is new.
- **Registry contract on Igra.** The place for an ERC-8004-compatible registry if discoverability outside the ecosystem matters.

## Monthly checkpoint on Bitcoin

Once a month the current log root is committed to Bitcoin. Because the log already records every Kaspa anchor, one 32-byte hash covers the whole month and everything before it.

| Method | How | Cost | Note |
| --- | --- | --- | --- |
| Own transaction | A 32-byte root in an OP_RETURN output, which fits the long-standing 80-byte standard | An ordinary transaction fee, reported around $0.32 on average | A transaction the operator controls and can point to |
| OpenTimestamps | Public calendar servers aggregate submitted hashes into a Merkle tree and commit its root to Bitcoin; the client keeps a small proof file | Free | Confirmation takes about an hour; the trust root is Bitcoin consensus, not the calendar server |

The monthly checkpoint uses the operator's own transaction, as the reference of record. OpenTimestamps is used for the daily commitment described below, and may also be applied to the monthly root as a redundant proof.

This is a second anchor, not a data backup. Bitcoin proves that the log existed in that state and has not been rewritten since, even if Kaspa's data is unavailable. The log itself still has to be kept in several copies.

## Cadence and the pruning gap

A Kaspa anchor will not still be on ordinary Kaspa nodes at the monthly mark. With pruning at roughly 30 hours, each anchor leaves ordinary nodes about a day after it is written. Kaspa's history cannot be rewritten after that, but showing that a particular transaction was part of it then depends on an archival node or on evidence saved at the time.

So with a monthly checkpoint alone, every record spends up to about 29 days provable only through the operator's own archival nodes and saved copies. If those are lost in that window, the Kaspa anchors for the period cannot be shown to a third party, unless someone else's archival node happens to hold them.

| Option | Effect | Cost |
| --- | --- | --- |
| Monthly Bitcoin checkpoint only | Leaves the gap above; relies on archival nodes in separate custody | Lowest |
| Daily OpenTimestamps commitment plus the monthly own transaction | Every record is committed to Bitcoin before Kaspa prunes it, so nothing depends on Kaspa retention | The daily commitment is free |
| Daily own Bitcoin transaction | Same coverage, with transactions the operator controls | About 30 ordinary fees a month |

Chosen: the second option, together with an archival Kaspa node. The monthly own transaction remains the checkpoint of record, a daily OpenTimestamps commitment of the log root is added, and an archival node is kept. The daily interval sits inside the pruning window, so Kaspa serves as the fast public signal and Bitcoin as the durable proof for everything older than a day. The 30-hour figure is from a secondary source and depends on node configuration; confirm it against Kaspa's own documentation before fixing the interval.

## Daily OpenTimestamps commitment

What it is: OpenTimestamps is an open timestamping protocol. A client submits a hash to public calendar servers, which aggregate many submissions into a Merkle tree and commit the root in a Bitcoin transaction. The client keeps a proof file that links its hash to a Bitcoin block header. Once the proof is complete, verification needs only the proof and Bitcoin's block headers; no calendar server has to be trusted or even reachable.

Procedure:

1. At a fixed time each day, take the current log root and tree size and record a "daily root" entry in the log.
2. Submit the daily root to several independent public calendar servers, so one outage does not block the stamp.
3. Store the returned pending proof immediately, next to the daily root.
4. After the calendar's Bitcoin transaction confirms, usually within about an hour, upgrade the pending proof to a complete one that reaches a Bitcoin block header, and store that in the log's proof store.
5. Verify each completed proof against Bitcoin block headers from a source the operator controls, and record the result.
6. Alert when a daily root has no completed proof within the pruning window. The fallback is the operator's own Bitcoin transaction for that day.

Properties and limits:

- **Cost:** none for the public calendars. They are run by volunteers and third parties with no service guarantee, which is why several are used and why the fallback exists. Running a private calendar server is possible and would then cost ordinary Bitcoin fees.
- **Privacy:** only a hash leaves the operator. The calendars learn that something was timestamped, not what.
- **Precision:** a timestamp proves existence before a given Bitcoin block, so its resolution is that of Bitcoin blocks, not seconds. Second-level timing comes from the Kaspa anchor.
- **Durability:** the proof files are small and must be kept with the log in every copy. A lost proof file may not be recoverable, since the public calendars give no retention guarantee.
- **Coverage:** one daily stamp covers every log entry up to that tree size, including that day's Kaspa anchor records.

## Archival Kaspa node

Purpose: keep the anchor transactions themselves retrievable from the Kaspa network's data after ordinary nodes have pruned them, so a third party can be shown the original payload on Kaspa and not only its Bitcoin commitment.

Requirements:

- Run the node in archival mode, under deployment control, from before the first anchor is written.
- Keep it online continuously and monitor it. An older issue in the Kaspa node software reports that an archival node left offline longer than the pruning period re-synced from a pruning proof and deleted its history. Whether current releases still behave this way was not checked, so treat any long outage as possible data loss and compare the node's holdings against the log afterwards.
- Plan for growth. Archival storage grows with time, usage and block rate, and has no upper bound.
- A second archival node in separate custody removes the single point of failure and is recommended once anchoring is in production.
- The node is not the only copy. Every anchor transaction is also stored in the log, and from one day old it is covered by a Bitcoin commitment. The archival node adds the ability to serve the transaction from Kaspa's own data.
- A lighter alternative, if full archival storage becomes a burden, is a small archiver that records only the operator's anchor transactions and their acceptance data as they are confirmed, in the manner of the accepted-transactions archival node described in KIP-15.

## ERC-8004 as an interoperability mirror

ERC-8004 ("Trustless Agents") is an Ethereum standard with three registries on Ethereum: identity, reputation and validation. The identity entry is an ERC-721 handle resolving to the agent's registration file, and a certification would be recorded as a validation entry. As found: the specification is still a draft, it has been live on Ethereum mainnet since early 2026, and its validation registry is under revision.

One reported measurement from that ecosystem: about 15,000 of roughly 165,000 registered agents were dead or uncallable by April 2026. Registration by itself carries no assurance; the value is in who signed the certification.

Recommendation: the transparency log with Kaspa and Bitcoin anchors is the default. Mirror to ERC-8004 only for agents that must be discoverable outside the ecosystem.

## Operations

- The anchoring keys and the fee balances in KAS and BTC are deployment custody, like signer keys.
- Kaspa is a much smaller network than Bitcoin, which is a further reason for the daily and monthly Bitcoin commitments.
- Daily and monthly jobs, the archival node and the proof store are monitored; a missing daily proof or a node outage raises an alert before the pruning window closes.
- A missed anchor does not block issuance or revocation; it is recorded and retried, and the gap is visible in the log.
- A relying party needs a small verifier tool that walks the proof path above. Without it, the anchors are not usable by third parties.

## Open decisions

- Anchor cadence on Kaspa (per event or batched).
- Who operates the archival Kaspa node, where a second one is held, and whether a lighter anchor-only archiver replaces full archival storage later.
- Which public OpenTimestamps calendars to use, and whether to run a private calendar.
- Whether log entries are pseudonymous by default, and who may resolve them.
- Whether to adopt an existing transparency-log standard for the log format and receipts.
- The signature suite for entries and roots, and the canonical serialization of an entry.

## Limits of this note

- Kaspa and Bitcoin facts come from documentation and secondary articles found by search on 2026-12-09. Nothing was tested against either network. Fees, retention periods and feature status change and must be re-checked before design.
- The status of pruning-resistant inclusion proofs on Kaspa mainnet, and the retention policies of public Kaspa explorers and APIs, were not established.
- The Kaspa fee and Bitcoin fee figures are averages from one comparison page.
- OpenTimestamps procedure details (pending and upgraded proofs, calendar behaviour, time to confirmation) are from its documentation and secondary descriptions and were not exercised.
- Archival-node behaviour after a long outage is from a 2021 issue against the earlier Go node; the current Rust node was not checked.
- Legal and regulatory treatment of holding KAS and BTC for fees, and of publishing certification events, was not examined.

## Sources

- Kaspa KIP-14, Crescendo hard fork and transaction payloads: <https://github.com/kaspanet/kips/blob/master/kip-0014.md>
- Kaspa integration guide, transaction payload: <https://docs.kaspa.org/integrate/transaction-payload>
- Kaspa integration guide, reading accepted transactions: <https://docs.kaspa.org/integrate/accepted-transactions>
- Kaspa KIP-15, sequencing commitment and accepted-transactions archival node: <https://github.com/kaspanet/kips/blob/master/kip-0015.md>
- Kaspa pruning and archival mode (glossary): <https://www.kaspalytics.com/learn/glossary>
- Kaspa confirmation time: <https://www.kaspa.org>
- Kaspa Toccata hard fork and programmability status: <https://www.disruptionbanking.com/2026/07/25/kaspa-vs-quai-in-2026-too-early-to-call-despite-kaspas-head-start/>, <https://kaspaexplained.com/status>
- Igra mainnet date: <https://coinstats.app/ai/a/fundamental-analysis-kaspa>
- Bitcoin and Kaspa average fees: <https://www.spark.money/tools/bitcoin-vs-kaspa>
- Bitcoin as a timestamp server, OP_RETURN limits: <https://www.spark.money/tools/bitcoin-timestamp-server-explained>
- OpenTimestamps: <https://en.wikipedia.org/wiki/OpenTimestamps>, <https://petertodd.org/2016/opentimestamps-announcement>, <https://petertodd.org/2025/opentimestamps-and-knots-ocean>
- OpenTimestamps calendar server software: <https://github.com/conscott/opentimestamps-server>
- Kaspa archival node behaviour after an outage (2021 issue): <https://github.com/kaspanet/kaspad/issues/1959>
- Bitcoin-anchored temporal proof for transparency logs (individual IETF draft): <https://datatracker.ietf.org/doc/html/draft-fassbender-scitt-time-anchor-07>
- ERC-8004 specification: <https://eips.ethereum.org/EIPS/eip-8004>
- ERC-8004 empirical study: <https://arxiv.org/abs/2606.26028>
- ERC-8004 registry status and agent liveness figure: <https://github.com/sudeepb02/awesome-erc8004>, <https://coinpaprika.com/zh/education/erc-8004-explained-trust-standard-for-blockchain-ai-agents/>

## Relationships

[Distributed verification with Kaspa](wallet-kaspa-distributed-verification.md) defines how outside verifiers use this log, the staged Kaspa profile and the authority rules. [Threats, operations and governance](wallet-kaspa-operations-and-risk.md) holds the threat model, runbook, legal questions, cost model, exit plan, licences and cryptographic agility. [Wallet and MFA overview](wallet-mfa-overview.md) maps the authentication packet. The certifier model and the content of certification events are defined in openMFA's agent authentication note, currently on a working branch: <https://github.com/opensoft/openMFA-spec/blob/claude/kind-hopper-f7vqdm/ideation/brainstorm/openmfa-agent-authentication.md>.
