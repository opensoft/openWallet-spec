# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Evidence handoff approved by Brett · 2026-12-28 · Design and specification only**

[Approved EH01–EH06](../../requirements/mobile-delivery-evidence-handoff.md#approved-decisions) · [Approved readiness](delivery-evidence-readiness.md) · [Evidence plan](delivery-evidence.md) · [First](#first) · [Through Next](#through-next) · [Review obligations](#review-obligations) · [Blank transfer sheet](../../requirements/mobile-delivery-evidence-handoff/transfer.md)

**Collection on hold** · No candidate, reviewer assignment, attempt or result. All examples describe future comparisons with fictional inputs.

## Independent decisions and audit

**Request** · Ask the oversight reviewer to compare the holder behind each acting key and the current parent authority. Separate the decision, bounded effect and any unresolved provider response.

**What to return** · Two keys for a single holder leave the independent approval outstanding. Reject the duplicate. On uncertain delivery, request a status comparison under the original alias. A historical receipt cannot be replayed.

**Keep separate** · Preserve W12.9 as an excluded return to X02.3. Forward only the exclusion and unresolved conditions to 013. No delegation, repeated debit or broker dispatch follows from an audit entry.

Use [packets](../../requirements/mobile-delivery-evidence-handoff/packets.csv) to find the proposed reviewer and the exact check, path and gate lines. Filter [lookup](../../requirements/mobile-delivery-evidence-handoff/lookup.csv) by the packet column for your scope. Each question below is one example. Retain every selected plan and the exclusions in [cases](../../requirements/mobile-delivery-evidence/cases.csv).

## First

| Packet | Plans | New in Next | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- | --- |
| `F-029-REF` | 93 | — | 33 | 38 | 22 | 0 |

**F-029-REF** · [W12-13 · Prevent duplicate holder approval](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · W12.14 · Isolate branches

`029-US1-W12-13-W12.14@REF` · [Observation](../../requirements/mobile-delivery-evidence/observations.csv) line 354 · [Target](../../requirements/mobile-delivery-evidence-readiness/targets.csv) line 254 · [Indirect rechecks](../../requirements/mobile-delivery-evidence-handoff/impact.csv) `F-029-I01`

Can two keys map to the same holder? Require rejection of the duplicate, a pending independent decision and a current parent check.

**Recheck here** · 8 [client comparisons](../../requirements/mobile-delivery-evidence-handoff/comparisons.csv) at step 13 for First. Excluded 1, Joint comparison 1, Local only 4, Subset only 2. Check each additional hold before interpreting coverage.

**Later reviews** · openPass 013 (F-D029-013, F-RW12.9). Send only scoped references or an explicit gap. A listed route can be excluded.

**[Rechecks](../../requirements/mobile-delivery-evidence-handoff/rechecks.csv)** · 0 applicable file comparisons, 0 excluded. Review F029-T016, F029-T017.

## Through Next

| Packet | Plans | New in Next | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- | --- |
| `N-029-REF` | 129 | 36 | 69 | 34 | 26 | 0 |

**N-029-REF** · [W13-04 · Inspect review history](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-04-inspect-review-history) · W13.15 · Behavior

`029-US2-W13-04-W13.15@REF` · [Observation](../../requirements/mobile-delivery-evidence/observations.csv) line 374 · [Target](../../requirements/mobile-delivery-evidence-readiness/targets.csv) line 657 · [Indirect rechecks](../../requirements/mobile-delivery-evidence-handoff/impact.csv) `N-029-I01`

Which historic decision changed the effective grant? Require a protected audit entry with unresolved provider effects and no replay capability.

Reassess the applicability of 93 earlier targets. 9 change from isolated branches to behavior on the selected client. Keep the earlier claim narrow until the added routes have their own evidence.

**Recheck here** · 8 [client comparisons](../../requirements/mobile-delivery-evidence-handoff/comparisons.csv) at step 13 for Through Next. Joint comparison 1, Local only 5, Subset only 2. Check each additional hold before interpreting coverage.

**Later reviews** · openPass 013 (N-D029-013, N-RW12.9). Send only scoped references or an explicit gap. A listed route can be excluded.

**[Rechecks](../../requirements/mobile-delivery-evidence-handoff/rechecks.csv)** · 0 applicable file comparisons, 0 excluded. Review N-repeat-F029-T016, N-repeat-F029-T017.

## Review obligations

| Open item | When | Proposed reviewer | If missing |
| --- | --- | --- | --- |
| [3.1](../../openspec/changes/define-mobile-agent-oversight/tasks.md) | Scope review | Product and design reviewers | Return an ambiguous comparison for clarification before credit. |
| [3.2](../../openspec/changes/define-mobile-agent-oversight/tasks.md) | Before implementation | Delivery owner to be named | Hold implementation entry if any required decision or comparison is missing. |
| [3.3](../../openspec/changes/define-mobile-agent-oversight/tasks.md) | Before implementation | Product and security reviewers | Neither review supplies build, physical, pilot or release evidence. |

Use [gates](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for the minimum record and timing. Return unresolved effects to the original authority with the permitted next lookup. Preserve the [decision](../../requirements/mobile-delivery-handoff/record.md) and [observation](../../requirements/mobile-delivery-evidence/observation.md) templates unchanged.

Previous [028](../028-mobile-agent-protection/delivery-evidence-handoff.md) · Next openPass 013
