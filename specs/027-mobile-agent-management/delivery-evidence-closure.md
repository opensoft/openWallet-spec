# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Evidence closure approved by Brett · 2026-12-29 · Design and specification only**

[Approved CL01–CL06](../../requirements/mobile-delivery-evidence-closure.md#approved-decisions) · [Reconciliation](delivery-evidence-reconciliation.md) · [Handoff](delivery-evidence-handoff.md) · [Case limits](../../requirements/mobile-delivery-evidence-closure/cases.csv) · [Checkpoints](../../requirements/mobile-delivery-evidence-closure/checkpoints.csv)

**Evidence open** · Collection and execution are on hold. These criteria describe future decisions. No result or reviewer has been recorded.

## Distinguish missing composition proof from confirmed drift

| Scope | Packet limits | Cases in scope | Plans | Safeguards | Conditional X01 | Local tasks |
| --- | --- | --- | --- | --- | --- | --- |
| First | Selected behavior | 20 | 54 | 8 | 0 | 15 |
| Through Next | Selected behavior | 22 | 60 | 8 | 0 | 15 |

**First** · [W04-13 · Distinguish missing proof from drift](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · All routes on one or more clients · Example `027-US1-W04-13-W04.3@REF`

For incomplete declarations require a blocked comparison without a false drift finding. Confirmed drift requires an attributable event and invalidation of affected and derived authority. Preserve unaffected peers.

**Through Next** · [W04-11 · Change the accountable owner](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-11-change-the-accountable-owner) · All routes on one or more clients · Example `027-US1-W04-11-W04.16@REF`

On a confirmed accountable-owner transfer require the same identity, managed key and history, ended permissions and new grants. A pending or cancelled request leaves responsibility with the prior holder.

**Reopen when the basis changes** · A revised declaration, signer or custodian reopens affected registration and grant findings. Recheck the scope of derived authority with 028 and 029 before any reliance on earlier records.

**Limit** · Registration cannot prove a grant. Preserve human issuance and keep group edits, new child delegation and broker authorization outside scope.

## Evidence needed at close

Use the [planned T021 check](tasks.md) only for selected work. Retire stale directory selections and task responses on holder change. Verify accessible distinction between missing evidence and confirmed drift. Remove private declarations, keys and login details from all returned summaries. Keep omitted actions outside the claim.

**027/T021 remains unchecked** · Reassess the earlier restriction under the updated decision. Review the [planned check](../../requirements/mobile-delivery-evidence/checks.csv) at line 43 and the [scope-specific order](../../requirements/mobile-delivery-dependencies/order.csv) before attribution.

| Packet | Plans | Permitted scope | Vault build references needed | Additional path splits¹ |
| --- | --- | --- | --- | --- |
| `F-027-REF` | 54 | Selected behavior | — | — |
| `N-027-REF` | 60 | Selected behavior | — | — |

¹ Line numbers refer to [readiness paths](../../requirements/mobile-delivery-evidence-readiness/paths.csv). Keep all [packet exclusions](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv). A dash in the split column means no additional split. The original exclusions still apply.

## What remains open

| Scope | Review rows here | Excluded rows | Joint rows | Earlier plan IDs used here | Local IDs needed later | Review later at |
| --- | --- | --- | --- | --- | --- | --- |
| First | 1 | 0 | 0 | 2 | 15 | [028](../028-mobile-agent-protection/delivery-evidence-closure.md), [029](../029-mobile-agent-oversight/delivery-evidence-closure.md), openPass 013 |
| Through Next | 1 | 0 | 1 | 7 | 15 | [028](../028-mobile-agent-protection/delivery-evidence-closure.md), [029](../029-mobile-agent-oversight/delivery-evidence-closure.md), openPass 013 |

Review [comparison limits](../../requirements/mobile-delivery-evidence-reconciliation/comparisons.csv) by step 11. Excluded and joint rows are subsets of the review rows. Retain independent outcomes for empty, guarded or unmatched sides.

**Later use** · Find `027-US2-W05-01-W05.3@REF` in [later reviews](../../requirements/mobile-delivery-evidence-closure/later-reviews.csv) under Through Next. Compare `N-RW07.5@REF`, `N-RW12.5@REF`. A local result alone cannot close these comparisons.

**[Through Next closing decision](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv)** · `N027-T021` · Transfer creates no child delegation, group edit, automatic authority or broker permission.

[OpenSpec items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-management/tasks.md) remain open. Use [gates](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for their timing, proposed reviewers and missing evidence. Keep any unresolved effect with its original authority and identify the next permitted status check.

Previous [026](../026-mobile-wallet-workflows/delivery-evidence-closure.md) · Next [028](../028-mobile-agent-protection/delivery-evidence-closure.md)
