# openWallet · Evidence transfer sheet

**Blank handoff template · Design and specification only · No transfer or authority recorded**

[Handoff decisions](../mobile-delivery-evidence-handoff.md#decisions) · [Packets](packets.csv) · [Plan lookup](lookup.csv) · [Comparisons](comparisons.csv) · [Impact](impact.csv) · [Rechecks](rechecks.csv)

Keep this template empty. At a separately authorized review, use a protected copy for one product, feature, client build and scope. Use references to the [decision record](../mobile-delivery-handoff/record.md) and individual [observation worksheets](../mobile-delivery-evidence/observation.md). Record a gap wherever an expected reference cannot safely be supplied. Never paste evidence into the specification.

## Proposed transfer

| Reference or question | Value |
| --- | --- |
| Transfer alias, prior or superseded transfer, packet ID, scope, product and feature | |
| Sender, receiving reviewer, accountable owner, permitted location and time with zone | |
| Approved scope and exclusions, decision reference, independent product and security reviews | |
| Candidate, assembly, code and spec pins, changed inputs, environment and separate collection permission | |
| Client identity, build, signer or origin, authority, provider and policy versions | |
| Expected plans, included IDs, omitted IDs and reasons, narrower branches and guards | |
| Actual collection list reference, path exclusions, split assertions and outstanding coverage | |

## Evidence references

Use one line per plan and attempt. Preserve the operation alias across a status lookup, assign each attempt its own alias and link the earlier record. Keep any confirmed effects distinct from unresolved effects.

| Plan and original operation | Attempt and earlier reference | Redacted worksheet reference | Scoped claim and exclusions | Missing proof and responsible authority |
| --- | --- | --- | --- | --- |
| | | | | |

## Dependencies and returns

Repeat per review ID and client. If the same plan occupies two roles, reference the same observation and explain which comparisons remain independent. Include unmatched sides, explicit exclusions and any additional hold.

| Comparison or recheck | Producer and entry references | Receiving reference and revision | Prior and current scope differences | Unresolved effect and next permitted lookup |
| --- | --- | --- | --- | --- |
| | | | | |

## Receiver response

| Question | Value |
| --- | --- |
| Did the reviewer receive only permitted, readable and version-matched references? | |
| Which expected plan IDs, prior observations and gates remain unmatched? | |
| Which effects are established, disputed or unknown, and which operations must never be replayed? | |
| Which affected packets must be revisited and what must change first? | |
| Who can resolve each gap, where may the reply be kept, and what access and retention decision applies? | |
| Receipt or return for clarification, reviewer, time with zone and next authorized step | |

Receipt confirms custody of references only. It cannot qualify a result, resolve a gate or change the permitted scope. Return an unsafe reference without including the underlying material. Never attach identities, vault content, keys, credentials, raw responses, screenshots, traces or live data.
