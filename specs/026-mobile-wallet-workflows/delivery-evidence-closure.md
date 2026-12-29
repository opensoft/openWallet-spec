# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Evidence closure approved by Brett · 2026-12-29 · Design and specification only**

[Approved CL01–CL06](../../requirements/mobile-delivery-evidence-closure.md#approved-decisions) · [Reconciliation](delivery-evidence-reconciliation.md) · [Handoff](delivery-evidence-handoff.md) · [Case limits](../../requirements/mobile-delivery-evidence-closure/cases.csv) · [Checkpoints](../../requirements/mobile-delivery-evidence-closure/checkpoints.csv)

**Evidence open** · Collection and execution are on hold. These criteria describe future decisions. No result or reviewer has been recorded.

## Keep disclosure, wallet control and provider claims independent

| Scope | Packet limits | Cases in scope | Plans | Safeguards | Conditional X01 | Local tasks |
| --- | --- | --- | --- | --- | --- | --- |
| First | Selected behavior | 22 | 80 | 7 | 0 | 20 |
| Through Next | Selected behavior | 31 | 123 | 15 | 0 | 21 |

**First** · [W01-12 · Limit the integration response](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · Guard only · Example `026-US1-W01-12-W01.13@REF`

Require only the version, request correlation, bounded status and any validity of at most 60 seconds from an authorized account lookup. A key or a verified phone cannot establish a verified human identity or independent recovery endpoint.

**Through Next** · [W02-11 · Keep custody evidence in scope](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · All routes on one or more clients · Example `026-US2-W02-11-W02.4@REF`

Identify the issuer and available evidence. Reject unsupported identity claims. A wallet signature cannot establish human presence. Require a separate grant for continuing use. Reference observations cannot qualify installation or a live provider.

**Reopen when the basis changes** · A changed issuer, endpoint or lookup contract reopens that claim. Keep an expired status unconfirmed and carry W01.13 to 013. A status check never links a credential or signs in.

**Limit** · Review the lookup and 13 provider items separately with the consumer item in 013. Preserve standalone access and keep passkeys in openWallet.

## Evidence needed at close

Use the [planned T021 check](tasks.md) only for selected work. Retire device comparisons, one-time disclosure previews and site details on lock or account change. Verify bounded status announcements, accessible return focus and safe cancellation of each provider handoff. Keep omitted actions outside the claim.

**026/T021 remains unchecked** · Recheck the existing close task against the current scope and inputs. Review the [planned check](../../requirements/mobile-delivery-evidence/checks.csv) at line 22 and the [scope-specific order](../../requirements/mobile-delivery-dependencies/order.csv) before attribution.

| Packet | Plans | Permitted scope | Vault build references needed | Additional path splits¹ |
| --- | --- | --- | --- | --- |
| `F-026-REF` | 80 | Selected behavior | — | — |
| `N-026-REF` | 123 | Selected behavior | — | — |

¹ Line numbers refer to [readiness paths](../../requirements/mobile-delivery-evidence-readiness/paths.csv). Keep all [packet exclusions](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv). A dash in the split column means no additional split. The original exclusions still apply.

## What remains open

| Scope | Review rows here | Excluded rows | Joint rows | Earlier plan IDs used here | Local IDs needed later | Review later at |
| --- | --- | --- | --- | --- | --- | --- |
| First | 0 | 0 | 0 | 0 | 6 | [027](../027-mobile-agent-management/delivery-evidence-closure.md), [029](../029-mobile-agent-oversight/delivery-evidence-closure.md), openPass 013 |
| Through Next | 0 | 0 | 0 | 0 | 13 | [027](../027-mobile-agent-management/delivery-evidence-closure.md), [029](../029-mobile-agent-oversight/delivery-evidence-closure.md), openPass 013 |

Review [comparison limits](../../requirements/mobile-delivery-evidence-reconciliation/comparisons.csv) by step 10. Excluded and joint rows are subsets of the review rows. Retain independent outcomes for empty, guarded or unmatched sides.

**Later use** · Find `026-US2-W02-11-W02.3@REF` in [later reviews](../../requirements/mobile-delivery-evidence-closure/later-reviews.csv) under Through Next. Compare `N-D026-027@REF`, `N-D026-029@REF`. A local result alone cannot close these comparisons.

[OpenSpec items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) remain open. Use [gates](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for their timing, proposed reviewers and missing evidence. Review all 15 separate X01 items for applicability across 026 and 013. Keep any unresolved effect with its original authority and identify the next permitted status check.

Previous openPass 012 · Next [027](../027-mobile-agent-management/delivery-evidence-closure.md)
