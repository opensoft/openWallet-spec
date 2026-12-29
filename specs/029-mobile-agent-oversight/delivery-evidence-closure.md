# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Evidence closure approved by Brett · 2026-12-29 · Design and specification only**

[Approved CL01–CL06](../../requirements/mobile-delivery-evidence-closure.md#approved-decisions) · [Reconciliation](delivery-evidence-reconciliation.md) · [Handoff](delivery-evidence-handoff.md) · [Case limits](../../requirements/mobile-delivery-evidence-closure/cases.csv) · [Checkpoints](../../requirements/mobile-delivery-evidence-closure/checkpoints.csv)

**Evidence open** · Collection and execution are on hold. These criteria describe future decisions. No result or reviewer has been recorded.

## Close one authorized decision without replaying history

| Scope | Packet limits | Cases in scope | Plans | Safeguards | Conditional X01 | Local tasks |
| --- | --- | --- | --- | --- | --- | --- |
| First | Selected behavior | 30 | 93 | 22 | 0 | 15 |
| Through Next | Selected behavior | 40 | 129 | 26 | 0 | 20 |

**First** · [W12-13 · Prevent duplicate holder approval](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · Selected branches · Example `029-US1-W12-13-W12.11@REF`

Check the holder behind each key and the current parent. Two signatures from one holder leave an independent approval outstanding. Keep any uncertain use or delivery tied to the original operation.

**Through Next** · [W13-04 · Inspect review history](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-04-inspect-review-history) · All routes on one or more clients · Example `029-US2-W13-04-W13.15@REF`

For the owner viewing history, distinguish the reviewer, decision, effective change and unresolved provider response without exposing credentials. A prior audit record cannot authorize another attempt. Retain independent deadlines and any unresolved hold.

**Reopen when the basis changes** · A changed parent, holder identity or intervening hold invalidates the affected decision. Reconcile the original receipt before considering capacity. Do not replay a debit, dispatch or delivery.

**Limit** · Keep W12.9 → X02.3 excluded. An ancestry fixture can support a safeguard only. No child or broker operation is selected.

## Evidence needed at close

Use the [planned T020 check](tasks.md) only for selected work. Constrain historic evidence to the authorized reviewer, redact public alerts and preserve distinct timestamps for admission, result and containment. Verify navigation and readable outcomes after a mid-review hold. Keep omitted actions outside the claim.

**029/T020 remains unchecked** · Recheck the existing close task against the current scope and inputs. Review the [planned check](../../requirements/mobile-delivery-evidence/checks.csv) at line 83 and the [scope-specific order](../../requirements/mobile-delivery-dependencies/order.csv) before attribution.

| Packet | Plans | Permitted scope | Vault build references needed | Additional path splits¹ |
| --- | --- | --- | --- | --- |
| `F-029-REF` | 93 | Selected behavior | — | — |
| `N-029-REF` | 129 | Selected behavior | — | — |

¹ Line numbers refer to [readiness paths](../../requirements/mobile-delivery-evidence-readiness/paths.csv). Keep all [packet exclusions](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv). A dash in the split column means no additional split. The original exclusions still apply.

## What remains open

| Scope | Review rows here | Excluded rows | Joint rows | Earlier plan IDs used here | Local IDs needed later | Review later at |
| --- | --- | --- | --- | --- | --- | --- |
| First | 8 | 1 | 1 | 14 | 5 | openPass 013 |
| Through Next | 8 | 0 | 1 | 21 | 5 | openPass 013 |

Review [comparison limits](../../requirements/mobile-delivery-evidence-reconciliation/comparisons.csv) by step 13. Excluded and joint rows are subsets of the review rows. Retain independent outcomes for empty, guarded or unmatched sides.

**Later use** · Find `029-US1-W12-15-W12.15@REF` in [later reviews](../../requirements/mobile-delivery-evidence-closure/later-reviews.csv) under Through Next. Compare `N-D029-013@REF`. A local result alone cannot close these comparisons.

[OpenSpec items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-oversight/tasks.md) remain open. Use [gates](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for their timing, proposed reviewers and missing evidence. Keep any unresolved effect with its original authority and identify the next permitted status check.

Previous [028](../028-mobile-agent-protection/delivery-evidence-closure.md) · Next openPass 013
