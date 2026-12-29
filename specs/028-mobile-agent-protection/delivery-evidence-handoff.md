# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Evidence handoff approved by Brett · 2026-12-28 · Design and specification only**

[Approved EH01–EH06](../../requirements/mobile-delivery-evidence-handoff.md#approved-decisions) · [Approved readiness](delivery-evidence-readiness.md) · [Evidence plan](delivery-evidence.md) · [First](#first) · [Through Next](#through-next) · [Review obligations](#review-obligations) · [Blank transfer sheet](../../requirements/mobile-delivery-evidence-handoff/transfer.md)

**Collection on hold** · No candidate, reviewer assignment, attempt or result. All examples describe future comparisons with fictional inputs.

## Containment and external exposure

**Request** · Require separate references for wallet containment, affected grants, provider sessions and retired credentials. Ask for the effective time and authority for each decision.

**What to return** · A provider timeout leaves the remote outcome unknown. Keep the implicated scope contained. Refer a lost retirement reply to the original operation. Require positive evidence and an individual restoration decision before resumption.

**Keep separate** · Give 029 the unresolved exposure alongside confirmed actions. Neither a new credential nor a local suspension establishes external termination. Preserve the separate 013 restriction on agent use.

Use [packets](../../requirements/mobile-delivery-evidence-handoff/packets.csv) to find the proposed reviewer and the exact check, path and gate lines. Filter [lookup](../../requirements/mobile-delivery-evidence-handoff/lookup.csv) by the packet column for your scope. Each question below is one example. Retain every selected plan and the exclusions in [cases](../../requirements/mobile-delivery-evidence/cases.csv).

## First

| Packet | Plans | New in Next | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- | --- |
| `F-028-REF` | 56 | — | 20 | 36 | 0 | 0 |

**F-028-REF** · [W10-11 · Hold an unresolved branch](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · W10.2 · Isolate branches

`028-US1-W10-11-W10.2@REF` · [Observation](../../requirements/mobile-delivery-evidence/observations.csv) line 249 · [Target](../../requirements/mobile-delivery-evidence-readiness/targets.csv) line 160 · [Indirect rechecks](../../requirements/mobile-delivery-evidence-handoff/impact.csv) `F-028-I01`

Which branch remains contained while provider sign-out is unknown? Ask for independently dated decisions for each affected authority. Separate selected assertions on [path](../../requirements/mobile-delivery-evidence-readiness/paths.csv) line 36.

**Recheck here** · 6 [client comparisons](../../requirements/mobile-delivery-evidence-handoff/comparisons.csv) at step 12 for First. Excluded 2, Local only 3, Subset only 1. Check each additional hold before interpreting coverage.

**Later reviews** · [029](../029-mobile-agent-oversight/delivery-evidence-handoff.md) (F-D028-029, F-RW08.10) · openPass 013 (F-D028-013). Send only scoped references or an explicit gap. A listed route can be excluded.

**[Rechecks](../../requirements/mobile-delivery-evidence-handoff/rechecks.csv)** · 0 applicable file comparisons, 0 excluded. Review F028-T006, F028-T007, F028-T015.

## Through Next

| Packet | Plans | New in Next | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- | --- |
| `N-028-REF` | 105 | 49 | 70 | 35 | 0 | 0 |

**N-028-REF** · [W10-11 · Hold an unresolved branch](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · W10.6 · Behavior

`028-US1-W10-11-W10.6@REF` · [Observation](../../requirements/mobile-delivery-evidence/observations.csv) line 253 · [Target](../../requirements/mobile-delivery-evidence-readiness/targets.csv) line 536 · [Indirect rechecks](../../requirements/mobile-delivery-evidence-handoff/impact.csv) `N-028-I02`

What provider evidence is still missing? Preserve containment and require a separate restoration decision for each affected wallet.

Reassess the applicability of 56 earlier targets. 21 change from isolated branches to behavior on the selected client. Keep the earlier claim narrow until the added routes have their own evidence.

**Recheck here** · 6 [client comparisons](../../requirements/mobile-delivery-evidence-handoff/comparisons.csv) at step 12 for Through Next. Joint comparison 4, Local only 2. Check each additional hold before interpreting coverage.

**Later reviews** · [029](../029-mobile-agent-oversight/delivery-evidence-handoff.md) (N-D028-029, N-RW08.10) · openPass 013 (N-D028-013). Send only scoped references or an explicit gap. A listed route can be excluded.

**[Rechecks](../../requirements/mobile-delivery-evidence-handoff/rechecks.csv)** · 0 applicable file comparisons, 0 excluded. Review N028-T015, N-repeat-F028-T006, N-repeat-F028-T007.

## Review obligations

| Open item | When | Proposed reviewer | If missing |
| --- | --- | --- | --- |
| [3.1](../../openspec/changes/define-mobile-agent-protection/tasks.md) | Scope review | Product and design reviewers | Return an ambiguous comparison for clarification before credit. |
| [3.2](../../openspec/changes/define-mobile-agent-protection/tasks.md) | Before implementation | Delivery owner to be named | Hold implementation entry if any required decision or comparison is missing. |
| [3.3](../../openspec/changes/define-mobile-agent-protection/tasks.md) | Before implementation | Product and security reviewers | Neither review supplies build, physical, pilot or release evidence. |

Use [gates](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for the minimum record and timing. Return unresolved effects to the original authority with the permitted next lookup. Preserve the [decision](../../requirements/mobile-delivery-handoff/record.md) and [observation](../../requirements/mobile-delivery-evidence/observation.md) templates unchanged.

Previous [027](../027-mobile-agent-management/delivery-evidence-handoff.md) · Next [029](../029-mobile-agent-oversight/delivery-evidence-handoff.md)
