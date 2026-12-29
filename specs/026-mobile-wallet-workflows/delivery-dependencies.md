# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Dependency decisions approved by Brett · 2026-12-28 · Design and specification only**

[Review guide](../../requirements/mobile-delivery-dependencies.md) · [Approved scope](delivery-scope.md) · [Full order](delivery-plan.md) · [Tasks](tasks.md) · [Checks](contracts/interactions.md)

| Review | Tasks in scope | Behavior rows | Limit rows | Decisions | File changes to compare |
| --- | --- | --- | --- | --- | --- |
| First | 20 | 73 | 7 | 2 | 0 |
| Through Next | 21 | 108 | 15 | 0 | 0 |

## First

Review independent holder recovery and named endpoint loss. A missing registration result proves neither removal nor recovery.

| Decision and task | Missing input | Compare after | Approved check | Keep on hold |
| --- | --- | --- | --- | --- |
| Narrow · T018 | Partner T017 | T016 | Show verified endpoint status and remaining site exposure after T016. Clearly separate lost access from missing evidence. | Review the view alone. Do not offer a move or retire the original without verified target use. |
| Narrow · T019 | T017 | T018 | Withdraw only the named lost endpoint. Re-evaluate independent recovery and site registration, leaving unconfirmed copies visible as unknown. | No successful exchange, automatic deregistration or deletion of the working copy. |

## Through Next

T017 returns. Rejoin T018 before T019. Require eligible endpoints and verified target use. Verify link consent separately at 013. The source-only wallet reference supplies no installed-provider evidence.

**Repeat with the newly included inputs** · T018, T019. Keep the First exclusions unless the approved Next rows explicitly cover the action.

The retained tasks have no direct gap here. Preserve their input order and repeat the applicable checks below. Upstream restrictions still apply.

**Later reviews** · [027](../027-mobile-agent-management/delivery-dependencies.md), [029](../029-mobile-agent-oversight/delivery-dependencies.md), openPass 013. Repeat the matching checks if the original input changes.

## Return checks

The source feature owns the row. Repeat at the last named feature. On loss of authority discard the late result and preserve the last confirmed state.

| Route | Recheck at | First | Through Next | Required result |
| --- | --- | --- | --- | --- |
| W01.13 → X01.1 | 013 | Safeguard only | Isolate selected rows | Account confirmation cannot link a credential or sign in. |

## Decision status

Brett approved the dependency comparisons and holds above on 2026-12-28 as part of [DR01–DR06](../../requirements/mobile-delivery-dependencies.md#approved-decisions) for design and specification only. The approved task list remains unchanged. Keep the full task open, including omitted partners, and require a separate decision for any wider action. Evidence and execution remain deferred.

[Order and inherited decisions](../../requirements/mobile-delivery-dependencies/order.csv) · [Direct decisions](../../requirements/mobile-delivery-dependencies/decisions.csv) · [Joint checks](../../requirements/mobile-delivery-dependencies/connections.csv) · [Returns](../../requirements/mobile-delivery-dependencies/returns.csv)

Previous openPass 012 · Next feature [027](../027-mobile-agent-management/delivery-dependencies.md)
