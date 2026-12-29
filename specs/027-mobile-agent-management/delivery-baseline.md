# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Delivery baseline approved by Brett · 2026-12-28 · Design and specification only**

[Combined approval](../../requirements/mobile-delivery-baseline.md) · [Readiness](readiness.md) · [Adopted design](../../openspec/changes/define-mobile-agent-management/design.md) · [Plan](plan.md) · [Task coverage](tasks.md#acceptance-coverage)

**Predecessors** · [026](../026-mobile-wallet-workflows/delivery-baseline.md)

**Approved decisions** · [B01](../../requirements/mobile-delivery-baseline.md#b01) · [B05](../../requirements/mobile-delivery-baseline.md#b05) · [B06](../../requirements/mobile-delivery-baseline.md#b06)

## Keep agent grants separate from holder passkeys

The core binds authority to a grant and possession. The agent profile adds composition. A successful passkey ceremony proves neither the agent’s composition nor permission to act. Registration gives zero implicit grants. A child inherits the bounds of every ancestor, including depth and expiry.

With a missing proof withhold use. With confirmed composition drift revoke affected authority, block descendants and require human reissue. Resuming a group cannot restore grants for the changed agent. One remaining level permits one child with zero remaining depth. Actual admission still depends on 029.

## Comparison sources

`openWallet 8be8a2a6af12` · `code 6fb72ed4c820` · `spec 878293fb3ed8`

| Role | Revision | Document and line | Rule |
| --- | --- | --- | --- |
| Spec pin | `openWallet-spec@878293fb3e` | `openspec/specs/openxwallet/spec.md#L57` | Authority travels as attenuated grants, never as keys |
| Spec pin | `openWallet-spec@878293fb3e` | `openspec/specs/openxwallet-agent-profile/spec.md#L29` | A composition change revokes the agent's grants immediately |
| Wallet proposal | `openWallet-spec@f32c695d6c` | `openspec/changes/add-openwallet-passkey-provider/specs/openwallet-passkey-provider/spec.md#L26` | Workload presents an authority grant for passkey use |

Line numbers refer to the recorded Git objects. The [reference table](../../requirements/mobile-delivery-baseline.md#reference-revisions) distinguishes pinned material, later proposals and separate branches.

## Acceptance impact

| Case | Review point | Contract | Story | Task |
| --- | --- | --- | --- | --- |
| [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) | Distinguish missing proof from drift | [FR-001](contracts/interactions.md#fr-001) | US1 | [T007](tasks.md#acceptance-coverage) |
| [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) | Require human issuance after drift | [FR-002](contracts/interactions.md#fr-002) | US2 | [T013](tasks.md#acceptance-coverage) |
| [W06-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) | Count remaining handoffs | [FR-003](contracts/interactions.md#fr-003) | US3 | [T016](tasks.md#acceptance-coverage) |
| [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) | Reject an unavailable ancestor | [FR-003](contracts/interactions.md#fr-003) | US3 | [T018](tasks.md#acceptance-coverage) |

These examples identify where the comparison matters. The [full case list](../../requirements/mobile-delivery/cases.csv) retains all 38 cases for 027-mobile-agent-management in their approved stories. All 21 tasks remain open, including the two initial tasks and the final cross-cutting check.

| Story | Scope | Tasks | Cases |
| --- | --- | --- | --- |
| US1 | Register a verified agent once | T003–T009 | 14 |
| US2 | See the actual effect of a group change | T010–T014 | 12 |
| US3 | Delegate a narrower task | T015–T020 | 12 |

## Planned files

The code pin contains 0 of 22 proposed source paths. The remaining 22 source paths and all 15 test paths are absent. Other mobile features also name 0 of these source paths. The [file list](../../requirements/mobile-delivery/paths.csv) records every task and shared path in order.

No planned path coincides with a change on the Android provider branch. Wallet-local examples and the debug build supply no mobile packaging or platform acceptance. Keep the feature-numbered tests in the approved order.

A matching path calls for comparing the eventual file contents before editing. It provides no evidence that a story has shipped or a check has run. Retain the [approved conditions](readiness.md#evidence-from-predecessors) and review any changed input before delivery.
