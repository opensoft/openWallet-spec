# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Dependency decisions approved by Brett · 2026-12-28 · Design and specification only**

[Review guide](../../requirements/mobile-delivery-dependencies.md) · [Approved scope](delivery-scope.md) · [Full order](delivery-plan.md) · [Tasks](tasks.md) · [Checks](contracts/interactions.md)

| Review | Tasks in scope | Behavior rows | Limit rows | Decisions | File changes to compare |
| --- | --- | --- | --- | --- | --- |
| First | 15 | 46 | 8 | 1 | 0 |
| Through Next | 15 | 52 | 8 | 1 | 0 |

## First

Only verified individual identity and effective limits apply. Simulated ancestry may require refusal but cannot establish child creation.

| Decision and task | Missing input | Compare after | Approved check | Keep on hold |
| --- | --- | --- | --- | --- |
| Narrow · T021 | T020 | T014 | After T014 change holder with an individual grant open. Clear the old selection and distinguish unavailable evidence from confirmed drift. | No new child, group change or broker authorization. Recheck policy and every remaining restriction. |

## Through Next

Recheck stewardship against the same holder and current restrictions. Separate drift from unavailable evidence. The W06 returns to 029 stay deferred even when W12 is visible.

| Decision and task | Missing input | Compare after | Approved check | Keep on hold |
| --- | --- | --- | --- | --- |
| Narrow · T021 | T020 | T014 | Repeat individual review during a stewardship transfer. Invalidate the former steward’s pending choice and recheck the new holder and current restrictions. | Transfer creates no child delegation, group edit, automatic authority or broker permission. |

## Incoming dependencies

Each client name identifies a complete set of selected example rows for comparison. Require separate entry and joint results even when the case IDs agree.

| From | Producer → entry → joint case | First | Through Next | Boundary |
| --- | --- | --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-dependencies.md) | W02-11 → W04-07 → W04-07 | Isolate selected rows | Wallet | First may reject custody evidence for the wrong purpose. Recheck offer and disclosure surfaces separately in Next. |

**Later reviews** · [028](../028-mobile-agent-protection/delivery-dependencies.md), [029](../029-mobile-agent-oversight/delivery-dependencies.md), openPass 013. Repeat the matching checks if the original input changes.

## Return checks

The source feature owns the row. Repeat at the last named feature. On loss of authority discard the late result and preserve the last confirmed state.

| Route | Recheck at | First | Through Next | Required result |
| --- | --- | --- | --- | --- |
| W06.7 → W12.1 | 029 | Hold joint action | Hold joint action | A pending request grants no child authority. |
| W06.9 → W12.14 | 029 | Hold joint action | Hold joint action | Only the matching reviewer decision can deny the request. |

## Decision status

Brett approved the dependency comparisons and holds above on 2026-12-28 as part of [DR01–DR06](../../requirements/mobile-delivery-dependencies.md#approved-decisions) for design and specification only. The approved task list remains unchanged. Keep the full task open, including omitted partners, and require a separate decision for any wider action. Evidence and execution remain deferred.

[Order and inherited decisions](../../requirements/mobile-delivery-dependencies/order.csv) · [Direct decisions](../../requirements/mobile-delivery-dependencies/decisions.csv) · [Joint checks](../../requirements/mobile-delivery-dependencies/connections.csv) · [Returns](../../requirements/mobile-delivery-dependencies/returns.csv)

Previous [026](../026-mobile-wallet-workflows/delivery-dependencies.md) · Next feature [028](../028-mobile-agent-protection/delivery-dependencies.md)
