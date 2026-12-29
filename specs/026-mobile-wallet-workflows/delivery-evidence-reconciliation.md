# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Evidence reconciliation approved by Brett · 2026-12-28 · Design and specification only**

[Approved EC01–EC06](../../requirements/mobile-delivery-evidence-reconciliation.md#approved-decisions) · [Approved handoff](delivery-evidence-handoff.md) · [Readiness](delivery-evidence-readiness.md) · [Cases](../../requirements/mobile-delivery-evidence-reconciliation/cases.csv) · [Packets](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv)

**Scope check** · All 38 adopted scenarios and 156 route and scenario rows matched the written plans. 31 scenarios have a selected target through Next. 33 route and scenario rows stay deferred. Evidence stays open and collection stays on hold.

## Inspection is mistaken for acceptance

**Fictional discrepancy** · [W02-01 · Accept a credential](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-01-accept-a-credential) · US2 · SC-002

The reference record shows issuer and validity. The packet claims the holder accepted a new credential and granted ongoing use.

**How to reconcile** · Keep W02.1, W02.2 and W02.3 as inspection safeguards. Require the separate W02.4 offer decision for the selected Next branch. Compare issuer, subject, validity and verification with explicit holder consent.

**Limit** · Invalid evidence cannot establish a verified claim. No continuing authority or installed provider result follows. Keep the W01.13 return at 013 separate.

| Expected plan ID | First | Through Next | Destination |
| --- | --- | --- | --- |
| `026-US2-W02-01-W02.1@REF` | Guard only | Guard only | W02.1 |
| `026-US2-W02-01-W02.2@REF` | Guard only | Guard only | W02.2 |
| `026-US2-W02-01-W02.3@REF` | Guard only | Guard only | W02.3 |
| `026-US2-W02-01-W02.4@REF` | Outside | Isolate branches | W02.4 |

Read the complete [criterion](../../requirements/mobile-delivery-evidence/cases.csv) on line 14 and match these IDs in [lookup](../../requirements/mobile-delivery-evidence-handoff/lookup.csv). Separate each source and client even when destinations match. No attempt or outcome is recorded.

## Expected inventory

| Scope | Selected routes¹ | Plan IDs | Guard only | Conditional X01 | Task IDs |
| --- | --- | --- | --- | --- | --- |
| First | 80 | 80 | 7 | 0 | 20 |
| Through Next | 123 | 123 | 15 | 0 | 21 |

¹ Count a route once per scenario before splitting it by client. Through Next includes First.

First · `F-026-REF` (80). Through Next · `N-026-REF` (123).

- Separate guard and behavior outcomes for `W02-01@REF`. A safeguard cannot stand in for a successful action.
- For 5 carried plans, the branch restriction changes in Next. Require separate evidence of the newly included routes before considering a broader claim.
- Keep the 12 later plans that land on MVP destinations out of First. The approved scope controls entry.
- Keep all 7 deferred MVP source rows outside both scopes.

## Returning a discrepancy

No joint comparison is assigned to this step. Retain the source references for 027, 029 and the closing review in openPass 013. Keep W01.13 and provider applicability separate.

**[Rechecks](../../requirements/mobile-delivery-evidence-reconciliation/rechecks.csv)** · Repeat with returned inputs 2. Trace the affected plans in both scopes before any reuse.

For `F026-T019`, include `026/T016` beyond the retained predecessors. Verify the approved comparison order before carrying a result forward.

Keep [mobile items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) open. Reconcile the 14 openWallet lookup and provider items separately from the openPass consumer item. Use the [existing transfer sheet](../../requirements/mobile-delivery-evidence-handoff/transfer.md) only under future authorization. Identify the disputed record, applicable version, confirmed and uncertain effects, responsible authority and next permitted lookup.

Previous openPass 012 · Next [027](../027-mobile-agent-management/delivery-evidence-reconciliation.md)
