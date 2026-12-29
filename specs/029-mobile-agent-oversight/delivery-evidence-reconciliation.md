# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Evidence reconciliation approved by Brett · 2026-12-28 · Design and specification only**

[Approved EC01–EC06](../../requirements/mobile-delivery-evidence-reconciliation.md#approved-decisions) · [Approved handoff](delivery-evidence-handoff.md) · [Readiness](delivery-evidence-readiness.md) · [Cases](../../requirements/mobile-delivery-evidence-reconciliation/cases.csv) · [Packets](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv)

**Scope check** · All 46 adopted scenarios and 191 route and scenario rows matched the written plans. 40 scenarios have a selected target through Next. 62 route and scenario rows stay deferred. Evidence stays open and collection stays on hold.

## A timeout is treated as unused capacity

**Fictional discrepancy** · [W11-10 · Spend a shared limit once](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · US1 · SC-001

Two pre-existing children refer to the same fictional remaining use. The first response is missing and a second request appears in the audit.

**How to reconcile** · This is a safeguard comparison only. Match the original operation, parent and review revision. Track reservation, confirmed use and delivery separately. Keep uncertain use unresolved. A second confirmed effect contradicts the bound.

**Limit** · Do not infer capacity from silence or replay a debit or delivery. Do not create a child, dispatch through a broker or claim a successful delegated action.

| Expected plan ID | First | Through Next | Destination |
| --- | --- | --- | --- |
| `029-US1-W11-10-W11.5@REF` | Guard only | Guard only | W11.5 |
| `029-US1-W11-10-W11.6@REF` | Guard only | Guard only | W11.6 |
| `029-US1-W11-10-W11.7@REF` | Guard only | Guard only | W11.7 |
| `029-US1-W11-10-W11.8@REF` | Guard only | Guard only | W11.8 |
| `029-US1-W11-10-W11.9@REF` | Guard only | Guard only | W11.9 |
| `029-US1-W11-10-W11.10@REF` | Guard only | Guard only | W11.10 |
| `029-US1-W11-10-W11.13@REF` | Guard only | Guard only | W11.13 |

Read the complete [criterion](../../requirements/mobile-delivery-evidence/cases.csv) on line 135 and match these IDs in [lookup](../../requirements/mobile-delivery-evidence-handoff/lookup.csv). Separate each source and client even when destinations match. No attempt or outcome is recorded.

## Expected inventory

| Scope | Selected routes¹ | Plan IDs | Guard only | Conditional X01 | Task IDs |
| --- | --- | --- | --- | --- | --- |
| First | 93 | 93 | 22 | 0 | 15 |
| Through Next | 129 | 129 | 26 | 0 | 20 |

¹ Count a route once per scenario before splitting it by client. Through Next includes First.

First · `F-029-REF` (93). Through Next · `N-029-REF` (129).

- For 9 carried plans, the branch restriction changes in Next. Require separate evidence of the newly included routes before considering a broader claim.

## Returning a discrepancy

| Compare here | First | Through Next |
| --- | --- | --- |
| 026 → 029 | F-D026-029 · Partial | N-D026-029 · Partial |
| 027 → 029 | F-D027-029 · Absent | N-D027-029 · Absent |
| 028 → 029 | F-D028-029 · Partial | N-D028-029 · Partial |
| W06.7 → W12.1 | F-RW06.7 · Absent | N-RW06.7 · Absent |
| W06.9 → W12.14 | F-RW06.9 · Absent | N-RW06.9 · Absent |
| W08.10 → W13.1 | F-RW08.10 · Absent | N-RW08.10 · Absent |
| W12.3 → W05.2 | F-RW12.3 · Absent | N-RW12.3 · Absent |
| W12.5 → W05.3 | F-RW12.5 · Paired · branch only | N-RW12.5 · Paired · branch only |

These are route-level comparisons. Check each client in [comparisons](../../requirements/mobile-delivery-evidence-reconciliation/comparisons.csv), including empty sides and additional holds. A paired route cannot establish a joint outcome by itself.

**[Rechecks](../../requirements/mobile-delivery-evidence-reconciliation/rechecks.csv)** · Repeat with returned inputs 2. Trace the affected plans in both scopes before any reuse.

For `F029-T016`, include `029/T010` beyond the retained predecessors. Verify the approved comparison order before carrying a result forward.

Keep [mobile items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-oversight/tasks.md) open. Use the [existing transfer sheet](../../requirements/mobile-delivery-evidence-handoff/transfer.md) only under future authorization. Identify the disputed record, applicable version, confirmed and uncertain effects, responsible authority and next permitted lookup.

Previous [028](../028-mobile-agent-protection/delivery-evidence-reconciliation.md) · Next openPass 013
