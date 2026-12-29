# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Evidence reconciliation approved by Brett · 2026-12-28 · Design and specification only**

[Approved EC01–EC06](../../requirements/mobile-delivery-evidence-reconciliation.md#approved-decisions) · [Approved handoff](delivery-evidence-handoff.md) · [Readiness](delivery-evidence-readiness.md) · [Cases](../../requirements/mobile-delivery-evidence-reconciliation/cases.csv) · [Packets](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv)

**Scope check** · All 48 adopted scenarios and 167 route and scenario rows matched the written plans. 34 scenarios have a selected target through Next. 62 route and scenario rows stay deferred. Evidence stays open and collection stays on hold.

## Overlapping risk lists inflate headcount

**Fictional discrepancy** · [W07-05 · Reconcile risk counts](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) · US1 · SC-001

One visible agent appears in two work lists and an incomplete finding is displayed. The summary adds every finding as a different agent.

**How to reconcile** · Compare the visible agent set at the same filter, policy revision and time. Count each agent once at its highest supported current level. Preserve separate finding counts, reasons and evidence gaps in the accessible summary.

**Limit** · A change to a filter cannot establish enforcement or provider sign-out. Preserve independent containment and restoration outcomes. Keep deferred risk branches outside the claim.

| Expected plan ID | First | Through Next | Destination |
| --- | --- | --- | --- |
| `028-US1-W07-05-W07.1@REF` | Outside | Isolate branches | W07.1 |
| `028-US1-W07-05-W07.3@REF` | Outside | Isolate branches | W07.3 |

Read the complete [criterion](../../requirements/mobile-delivery-evidence/cases.csv) on line 82 and match these IDs in [lookup](../../requirements/mobile-delivery-evidence-handoff/lookup.csv). Separate each source and client even when destinations match. No attempt or outcome is recorded.

## Expected inventory

| Scope | Selected routes¹ | Plan IDs | Guard only | Conditional X01 | Task IDs |
| --- | --- | --- | --- | --- | --- |
| First | 56 | 56 | 0 | 0 | 14 |
| Through Next | 105 | 105 | 0 | 0 | 15 |

¹ Count a route once per scenario before splitting it by client. Through Next includes First.

First · `F-028-REF` (56). Through Next · `N-028-REF` (105).

- For 21 carried plans, the branch restriction changes in Next. Require separate evidence of the newly included routes before considering a broader claim.
- Keep the 5 later plans that land on MVP destinations out of First. The approved scope controls entry.

## Returning a discrepancy

| Compare here | First | Through Next |
| --- | --- | --- |
| 027 → 028 | F-D027-028 · Partial | N-D027-028 · Paired |
| W07.5 → W05.3 | F-RW07.5 · Absent | N-RW07.5 · Paired · branch only |
| W07.10 → W09.2 | F-RW07.10 · Absent | N-RW07.10 · Paired · branch only |
| W07.11 → W09.6 | F-RW07.11 · Absent | N-RW07.11 · Paired · branch only |
| W07.14 → W10.2 | F-RW07.14 · Absent | N-RW07.14 · Absent |
| W08.11 → W09.1 | F-RW08.11 · Absent | N-RW08.11 · Absent |

These are route-level comparisons. Check each client in [comparisons](../../requirements/mobile-delivery-evidence-reconciliation/comparisons.csv), including empty sides and additional holds. A paired route cannot establish a joint outcome by itself.

**[Rechecks](../../requirements/mobile-delivery-evidence-reconciliation/rechecks.csv)** · Reassess 1 · Repeat with returned inputs 2. Trace the affected plans in both scopes before any reuse.

For `F028-T007`, include `028/T004` beyond the retained predecessors. Verify the approved comparison order before carrying a result forward.

Keep [mobile items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-protection/tasks.md) open. Use the [existing transfer sheet](../../requirements/mobile-delivery-evidence-handoff/transfer.md) only under future authorization. Identify the disputed record, applicable version, confirmed and uncertain effects, responsible authority and next permitted lookup.

Previous [027](../027-mobile-agent-management/delivery-evidence-reconciliation.md) · Next [029](../029-mobile-agent-oversight/delivery-evidence-reconciliation.md)
