# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Evidence handoff approved by Brett · 2026-12-28 · Design and specification only**

[Approved EH01–EH06](../../requirements/mobile-delivery-evidence-handoff.md#approved-decisions) · [Approved readiness](delivery-evidence-readiness.md) · [Evidence plan](delivery-evidence.md) · [First](#first) · [Through Next](#through-next) · [Review obligations](#review-obligations) · [Blank transfer sheet](../../requirements/mobile-delivery-evidence-handoff/transfer.md)

**Collection on hold** · No candidate, reviewer assignment, attempt or result. All examples describe future comparisons with fictional inputs.

## Identity, disclosure and lookup

**Request** · Ask for distinct fixture aliases for the holder, endpoint and issuer. Separate key control, issuer-backed claims, one-time disclosure and any continuing grant. Keep the reference state isolated.

**What to return** · If the app overstates proof, require an explicit refusal and zero ongoing authority. For 013, identify the version, bounded status, validity and correlation references. Keep an unsupported or expired lookup unconfirmed.

**Keep separate** · W01.13 returns at 013. Assess the 14 openWallet X01 obligations separately from the consumer item. Reference observations cannot prove a provider build, installation or passkey ceremony.

Use [packets](../../requirements/mobile-delivery-evidence-handoff/packets.csv) to find the proposed reviewer and the exact check, path and gate lines. Filter [lookup](../../requirements/mobile-delivery-evidence-handoff/lookup.csv) by the packet column for your scope. Each question below is one example. Retain every selected plan and the exclusions in [cases](../../requirements/mobile-delivery-evidence/cases.csv).

## First

| Packet | Plans | New in Next | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- | --- |
| `F-026-REF` | 80 | — | 59 | 14 | 7 | 0 |

**F-026-REF** · [W02-11 · Keep custody evidence in scope](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · W02.3 · Isolate branches

`026-US2-W02-11-W02.3@REF` · [Observation](../../requirements/mobile-delivery-evidence/observations.csv) line 68 · [Target](../../requirements/mobile-delivery-evidence-readiness/targets.csv) line 51 · [Indirect rechecks](../../requirements/mobile-delivery-evidence-handoff/impact.csv) `F-026-I01`

Which issuer evidence is missing when a wallet key is presented? Require refusal of unsupported identity and ongoing rights. Separate selected assertions on [path](../../requirements/mobile-delivery-evidence-readiness/paths.csv) line 14.

No comparison closes at this step. Retain the originating records for the later reviews below.

**Later reviews** · [027](../027-mobile-agent-management/delivery-evidence-handoff.md) (F-D026-027) · [029](../029-mobile-agent-oversight/delivery-evidence-handoff.md) (F-D026-029) · openPass 013 (F-D026-013, F-RW01.13). Send only scoped references or an explicit gap. A listed route can be excluded.

**[Rechecks](../../requirements/mobile-delivery-evidence-handoff/rechecks.csv)** · 0 applicable file comparisons, 0 excluded. Review F026-T018, F026-T019.

## Through Next

| Packet | Plans | New in Next | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- | --- |
| `N-026-REF` | 123 | 43 | 98 | 10 | 15 | 0 |

**N-026-REF** · [W02-11 · Keep custody evidence in scope](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · W02.4 · Behavior

`026-US2-W02-11-W02.4@REF` · [Observation](../../requirements/mobile-delivery-evidence/observations.csv) line 69 · [Target](../../requirements/mobile-delivery-evidence-readiness/targets.csv) line 352 · [Indirect rechecks](../../requirements/mobile-delivery-evidence-handoff/impact.csv) `N-026-I01`

What limits one disclosure to its named purpose? Separate issuer evidence, one-time consent and the absence of continuing authority.

Reassess the applicability of 80 earlier targets. 5 change from isolated branches to behavior on the selected client. Keep the earlier claim narrow until the added routes have their own evidence.

No comparison closes at this step. Retain the originating records for the later reviews below.

**Later reviews** · [027](../027-mobile-agent-management/delivery-evidence-handoff.md) (N-D026-027) · [029](../029-mobile-agent-oversight/delivery-evidence-handoff.md) (N-D026-029) · openPass 013 (N-D026-013, N-RW01.13). Send only scoped references or an explicit gap. A listed route can be excluded.

**[Rechecks](../../requirements/mobile-delivery-evidence-handoff/rechecks.csv)** · 0 applicable file comparisons, 0 excluded. Review N-repeat-F026-T018, N-repeat-F026-T019.

## Review obligations

| Open item | When | Proposed reviewer | If missing |
| --- | --- | --- | --- |
| [3.1](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) | Scope review | Product and design reviewers | Return an ambiguous comparison for clarification before credit. |
| [3.2](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) | Before implementation | Delivery owner to be named | Hold implementation entry if any required decision or comparison is missing. |
| [3.3](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) | Before implementation | Product and security reviewers | Neither review supplies build, physical, pilot or release evidence. |

For X01, use the 14 lookup and provider items under openWallet 026 and the one consumer item under openPass 013. Determine applicability separately for the actual platform and versions. Keep every applicable obligation open.

Use [gates](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for the minimum record and timing. Return unresolved effects to the original authority with the permitted next lookup. Preserve the [decision](../../requirements/mobile-delivery-handoff/record.md) and [observation](../../requirements/mobile-delivery-evidence/observation.md) templates unchanged.

Previous openPass 012 · Next [027](../027-mobile-agent-management/delivery-evidence-handoff.md)
