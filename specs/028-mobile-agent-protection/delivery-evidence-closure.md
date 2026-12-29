# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Evidence closure approved by Brett · 2026-12-29 · Design and specification only**

[Approved CL01–CL06](../../requirements/mobile-delivery-evidence-closure.md#approved-decisions) · [Reconciliation](delivery-evidence-reconciliation.md) · [Handoff](delivery-evidence-handoff.md) · [Case limits](../../requirements/mobile-delivery-evidence-closure/cases.csv) · [Checkpoints](../../requirements/mobile-delivery-evidence-closure/checkpoints.csv)

**Evidence open** · Collection and execution are on hold. These criteria describe future decisions. No result or reviewer has been recorded.

## Close local containment without clearing remote exposure

| Scope | Packet limits | Cases in scope | Plans | Safeguards | Conditional X01 | Local tasks |
| --- | --- | --- | --- | --- | --- | --- |
| First | Selected behavior | 20 | 56 | 0 | 0 | 14 |
| Through Next | Selected behavior | 34 | 105 | 0 | 0 | 15 |

**First** · [W10-11 · Hold an unresolved branch](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · Selected branches · Example `028-US1-W10-11-W10.2@REF`

Separate wallet suspension, grant revocation, provider termination and old credential retirement. A provider timeout leaves the remote effect unknown. Preserve containment and do not restore descendants automatically.

**Through Next** · [W07-05 · Reconcile risk counts](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) · Selected branches · Example `028-US1-W07-05-W07.1@REF`

Compare unique agents under the same filter, policy revision and timestamp. Preserve incomplete evidence separately and count overlapping findings independently. A risk count cannot establish enforcement.

**Reopen when the basis changes** · Late provider evidence reopens only the relevant external outcome and the comparisons that used it. Confirm the individual restoration decision independently. A new credential cannot settle an old retirement receipt.

**Limit** · Keep monitoring distinct from enforcement. A reference model cannot qualify provider sign-out or silently clear a hold.

## Evidence needed at close

Use the [planned T020 check](tasks.md) only for selected work. Join the original incident, dependent revocations, replacement and restoration review by authorized identifiers. Exercise late provider evidence and accessible status updates without exposing credential material or silently clearing an unresolved hold. Keep omitted actions outside the claim.

**028/T020 remains unchecked** · Recheck the existing close task against the current scope and inputs. Review the [planned check](../../requirements/mobile-delivery-evidence/checks.csv) at line 63 and the [scope-specific order](../../requirements/mobile-delivery-dependencies/order.csv) before attribution.

| Packet | Plans | Permitted scope | Vault build references needed | Additional path splits¹ |
| --- | --- | --- | --- | --- |
| `F-028-REF` | 56 | Selected behavior | — | — |
| `N-028-REF` | 105 | Selected behavior | — | — |

¹ Line numbers refer to [readiness paths](../../requirements/mobile-delivery-evidence-readiness/paths.csv). Keep all [packet exclusions](../../requirements/mobile-delivery-evidence-reconciliation/packets.csv). A dash in the split column means no additional split. The original exclusions still apply.

## What remains open

| Scope | Review rows here | Excluded rows | Joint rows | Earlier plan IDs used here | Local IDs needed later | Review later at |
| --- | --- | --- | --- | --- | --- | --- |
| First | 6 | 2 | 0 | 11 | 11 | [029](../029-mobile-agent-oversight/delivery-evidence-closure.md), openPass 013 |
| Through Next | 6 | 0 | 4 | 11 | 13 | [029](../029-mobile-agent-oversight/delivery-evidence-closure.md), openPass 013 |

Review [comparison limits](../../requirements/mobile-delivery-evidence-reconciliation/comparisons.csv) by step 12. Excluded and joint rows are subsets of the review rows. Retain independent outcomes for empty, guarded or unmatched sides.

**Later use** · Find `028-US1-W10-05-W10.1@REF` in [later reviews](../../requirements/mobile-delivery-evidence-closure/later-reviews.csv) under Through Next. Compare `N-D028-013@REF`. A local result alone cannot close these comparisons.

[OpenSpec items 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-protection/tasks.md) remain open. Use [gates](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for their timing, proposed reviewers and missing evidence. Keep any unresolved effect with its original authority and identify the next permitted status check.

Previous [027](../027-mobile-agent-management/delivery-evidence-closure.md) · Next [029](../029-mobile-agent-oversight/delivery-evidence-closure.md)
