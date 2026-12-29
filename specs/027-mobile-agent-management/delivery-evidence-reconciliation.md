# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Evidence reconciliation approved by Brett · 2026-12-28 · Design and specification only**

[Approved EC01–EC06](../../requirements/mobile-delivery-evidence-reconciliation.md#approved-decisions) · [Approved handoff](delivery-evidence-handoff.md) · [Readiness](delivery-evidence-readiness.md) · [Cases](../../requirements/mobile-delivery-evidence-reconciliation/cases.csv) · [Packets](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv)

**Scope check** · All 38 adopted scenarios and 135 route and scenario rows matched the written plans. 22 scenarios have a selected target through Next. 75 route and scenario rows stay deferred. Evidence stays open and collection stays on hold.

## Two attempts may refer to one wallet

**Fictional discrepancy** · [W04-08 · Create exactly one wallet](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) · US1 · SC-001

A timeout and a retry have different attempt aliases. A reviewer counts two wallets or infers an active grant from the roster.

**How to reconcile** · Use the original operation alias and the existing wallet identity. Compare eligibility, accountable holder, key custody and the initial permission count. Preserve both attempt references and reconcile at most one creation.

**Limit** · If two distinct effects are confirmed, record the contradiction and its impact. Do not silently deduplicate real effects. Registration alone cannot demonstrate a grant or permit a child operation.

| Expected plan ID | First | Through Next | Destination |
| --- | --- | --- | --- |
| `027-US1-W04-08-W04.8@REF` | Behavior | Behavior | W04.8 |
| `027-US1-W04-08-W04.9@REF` | Behavior | Behavior | W04.9 |
| `027-US1-W04-08-W04.10@REF` | Behavior | Behavior | W04.10 |

Read the complete [criterion](../../requirements/mobile-delivery-evidence/cases.csv) on line 47 and match these IDs in [lookup](../../requirements/mobile-delivery-evidence-handoff/lookup.csv). Separate each source and client even when destinations match. No attempt or outcome is recorded.

## Expected inventory

| Scope | Selected routes¹ | Plan IDs | Guard only | Conditional X01 | Task IDs |
| --- | --- | --- | --- | --- | --- |
| First | 54 | 54 | 8 | 0 | 15 |
| Through Next | 60 | 60 | 8 | 0 | 15 |

¹ Count a route once per scenario before splitting it by client. Through Next includes First.

First · `F-027-REF` (54). Through Next · `N-027-REF` (60).

- For 6 carried plans, the branch restriction changes in Next. Require separate evidence of the newly included routes before considering a broader claim.
- Keep the 2 later plans that land on MVP destinations out of First. The approved scope controls entry.

## Returning a discrepancy

| Compare here | First | Through Next |
| --- | --- | --- |
| 026 → 027 | F-D026-027 · Partial | N-D026-027 · Paired |

These are route-level comparisons. Check each client in [comparisons](../../requirements/mobile-delivery-evidence-reconciliation/comparisons.csv), including empty sides and additional holds. A paired route cannot establish a joint outcome by itself.

**[Rechecks](../../requirements/mobile-delivery-evidence-reconciliation/rechecks.csv)** · Reassess 1. Trace the affected plans in both scopes before any reuse.

For `F027-T021`, include `027/T014` beyond the retained predecessors. Verify the approved comparison order before carrying a result forward.

Keep [mobile items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-management/tasks.md) open. Use the [existing transfer sheet](../../requirements/mobile-delivery-evidence-handoff/transfer.md) only under future authorization. Identify the disputed record, applicable version, confirmed and uncertain effects, responsible authority and next permitted lookup.

Previous [026](../026-mobile-wallet-workflows/delivery-evidence-reconciliation.md) · Next [028](../028-mobile-agent-protection/delivery-evidence-reconciliation.md)
