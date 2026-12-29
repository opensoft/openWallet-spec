# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Dependency decisions approved by Brett · 2026-12-28 · Design and specification only**

[Review guide](../../requirements/mobile-delivery-dependencies.md) · [Approved scope](delivery-scope.md) · [Full order](delivery-plan.md) · [Tasks](tasks.md) · [Checks](contracts/interactions.md)

| Review | Tasks in scope | Behavior rows | Limit rows | Decisions | File changes to compare |
| --- | --- | --- | --- | --- | --- |
| First | 15 | 71 | 22 | 2 | 0 |
| Through Next | 20 | 103 | 26 | 0 | 0 |

## First

Model one direct admission and bounded redacted result. Reject fictional child or broker requests without creating an authority.

| Decision and task | Missing input | Compare after | Approved check | Keep on hold |
| --- | --- | --- | --- | --- |
| Narrow · T016 | T015 | T010 | Use the direct decision from T010 and correlate one permitted use to the holder, key and grant. Keep a missing reply unknown. | No batch review, reassignment, live child admission or broker grant. |
| Narrow · T017 | T015 | T010 | Show only a redacted chronology of the direct request. Separate the immutable admission from later holds and unknown delivery. | No reviewer queue result, raw record export or second use. Join T016 and T017 before the next dependent review. |

## Through Next

T015 returns for manual grant review only. Repeat T016 and T017 together, retaining earlier history and unknown delivery. No assignment change, automation or raw export. Recheck W06 and W08 exclusions.

**Repeat with the newly included inputs** · T016, T017. Keep the First exclusions unless the approved Next rows explicitly cover the action.

The retained tasks have no direct gap here. Preserve their input order and repeat the applicable checks below. Upstream restrictions still apply.

## Incoming dependencies

Each client name identifies a complete set of selected example rows for comparison. Require separate entry and joint results even when the case IDs agree.

| From | Producer → entry → joint case | First | Through Next | Boundary |
| --- | --- | --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-dependencies.md) | W02-11 → W12-13 → W12-13 | Isolate selected rows | Isolate selected rows | Use two keys for the same fictional holder to reject a duplicate. Keep the Future subagent return separate. |
| [027](../027-mobile-agent-management/delivery-dependencies.md) | W06-12 → W11-10 → W11-10 | Hold joint action | Hold joint action | Permit no new child delegation. Retain a negative parent check with fictional inputs only. No live shared-budget claim. |
| [028](../028-mobile-agent-protection/delivery-dependencies.md) | W10-11 → W11-02 → W14-10 | Isolate selected rows | Isolate selected rows | Keep a held branch blocked. Separate the original bounded result from later provider follow-up. |

**Later reviews** · openPass 013. Repeat the matching checks if the original input changes.

## Return checks

The source feature owns the row. Repeat at the last named feature. On loss of authority discard the late result and preserve the last confirmed state.

| Route | Recheck at | First | Through Next | Required result |
| --- | --- | --- | --- | --- |
| W06.7 → W12.1 | 029 | Hold joint action | Hold joint action | A pending request grants no child authority. |
| W06.9 → W12.14 | 029 | Hold joint action | Hold joint action | Only the matching reviewer decision can deny the request. |
| W08.10 → W13.1 | 029 | Hold joint action | Hold joint action | Scheduling a review does not change grant validity. |
| W12.3 → W05.2 | 029 | Hold joint action | Hold joint action | Recheck the original scope and permission on return. Discard a stale or mismatched result. |
| W12.5 → W05.3 | 029 | Wallet | Wallet | Recheck the original scope and permission on return. Discard a stale or mismatched result. |
| W12.9 → X02.3 | 013 | Hold joint action | Hold joint action | A private selection gives no broker authority. |

## Decision status

Brett approved the dependency comparisons and holds above on 2026-12-28 as part of [DR01–DR06](../../requirements/mobile-delivery-dependencies.md#approved-decisions) for design and specification only. The approved task list remains unchanged. Keep the full task open, including omitted partners, and require a separate decision for any wider action. Evidence and execution remain deferred.

[Order and inherited decisions](../../requirements/mobile-delivery-dependencies/order.csv) · [Direct decisions](../../requirements/mobile-delivery-dependencies/decisions.csv) · [Joint checks](../../requirements/mobile-delivery-dependencies/connections.csv) · [Returns](../../requirements/mobile-delivery-dependencies/returns.csv)

Previous [028](../028-mobile-agent-protection/delivery-dependencies.md) · Next feature openPass 013
