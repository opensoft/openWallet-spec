# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Dependency decisions approved by Brett · 2026-12-28 · Design and specification only**

[Review guide](../../requirements/mobile-delivery-dependencies.md) · [Approved scope](delivery-scope.md) · [Full order](delivery-plan.md) · [Tasks](tasks.md) · [Checks](contracts/interactions.md)

| Review | Tasks in scope | Behavior rows | Limit rows | Decisions | File changes to compare |
| --- | --- | --- | --- | --- | --- |
| First | 14 | 56 | 0 | 3 | 0 |
| Through Next | 15 | 105 | 0 | 1 | 0 |

## First

Use a confirmed incident to review containment and one manual cutover. Retain each provider outcome independently.

| Decision and task | Missing input | Compare after | Approved check | Keep on hold |
| --- | --- | --- | --- | --- |
| Narrow · T006 | Partner T005 | T004 | Use a named incident at T004 to show the affected branch, known outcomes and missing provider evidence. Review it alone. | No dashboard count or inactivity recommendation until the T005 comparison. |
| Narrow · T007 | T005 | T006 | Start from a confirmed incident and hold the named branch before cleanup. Lose one provider reply and preserve the sibling and unresolved action. | No inferred risk verdict, global recovery or external success on timeout. |
| Narrow · T015 | T014 | T009 | Bind one manual signing-key change to the current policy and holder. Reconcile a missing retirement receipt against the original cutover. | Hold on policy drift. No policy publication, automatic rotation or openPass custody. |

## Through Next

Rejoin T005 and T006 before T007. Repeat provider uncertainty and sibling preservation after risk triage. An activity signal cannot override an existing hold.

**Repeat with the newly included inputs** · T006, T007. Keep the First exclusions unless the approved Next rows explicitly cover the action.

| Decision and task | Missing input | Compare after | Approved check | Keep on hold |
| --- | --- | --- | --- | --- |
| Narrow · T015 | T014 | T009 | After provider follow-up verify the active policy again before manual cutover. If retirement remains uncertain show it separately and reconcile once. | No monitor-to-enforce transition, policy authoring, automatic switch or inferred provider success. |

## Incoming dependencies

Each client name identifies a complete set of selected example rows for comparison. Require separate entry and joint results even when the case IDs agree.

| From | Producer → entry → joint case | First | Through Next | Boundary |
| --- | --- | --- | --- | --- |
| [027](../027-mobile-agent-management/delivery-dependencies.md) | W04-13 → W10-11 → W10-11 | Isolate selected rows | Wallet | Verify drift before marking revocation. Distinguish unconfirmed provider effects from local containment. |

**Later reviews** · [029](../029-mobile-agent-oversight/delivery-dependencies.md), openPass 013. Repeat the matching checks if the original input changes.

## Return checks

The source feature owns the row. Repeat at the last named feature. On loss of authority discard the late result and preserve the last confirmed state.

| Route | Recheck at | First | Through Next | Required result |
| --- | --- | --- | --- | --- |
| W07.5 → W05.3 | 028 | Hold joint action | Wallet | Recheck the original scope and permission on return. Discard a stale or mismatched result. |
| W07.10 → W09.2 | 028 | Hold joint action | Wallet | Recheck the original scope and permission on return. Discard a stale or mismatched result. |
| W07.11 → W09.6 | 028 | Hold joint action | Wallet | Recheck the original scope and permission on return. Discard a stale or mismatched result. |
| W07.14 → W10.2 | 028 | Hold joint action | Hold joint action | Recheck the original scope and permission on return. Discard a stale or mismatched result. |
| W08.10 → W13.1 | 029 | Hold joint action | Hold joint action | Scheduling a review does not change grant validity. |
| W08.11 → W09.1 | 028 | Hold joint action | Hold joint action | Recheck the original scope and permission on return. Discard a stale or mismatched result. |

## Decision status

Brett approved the dependency comparisons and holds above on 2026-12-28 as part of [DR01–DR06](../../requirements/mobile-delivery-dependencies.md#approved-decisions) for design and specification only. The approved task list remains unchanged. Keep the full task open, including omitted partners, and require a separate decision for any wider action. Evidence and execution remain deferred.

[Order and inherited decisions](../../requirements/mobile-delivery-dependencies/order.csv) · [Direct decisions](../../requirements/mobile-delivery-dependencies/decisions.csv) · [Joint checks](../../requirements/mobile-delivery-dependencies/connections.csv) · [Returns](../../requirements/mobile-delivery-dependencies/returns.csv)

Previous [027](../027-mobile-agent-management/delivery-dependencies.md) · Next feature [029](../029-mobile-agent-oversight/delivery-dependencies.md)
