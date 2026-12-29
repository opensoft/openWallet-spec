# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Delivery baseline approved by Brett · 2026-12-28 · Design and specification only**

[Combined approval](../../requirements/mobile-delivery-baseline.md) · [Readiness](readiness.md) · [Adopted design](../../openspec/changes/define-mobile-agent-protection/design.md) · [Plan](plan.md) · [Task coverage](tasks.md#acceptance-coverage)

**Predecessors** · [027](../027-mobile-agent-management/delivery-baseline.md)

**Approved decisions** · [B01](../../requirements/mobile-delivery-baseline.md#b01) · [B05](../../requirements/mobile-delivery-baseline.md#b05) · [B06](../../requirements/mobile-delivery-baseline.md#b06)

## Contain the named branch before considering recovery

Core revocation propagates through delegated grants. A holder-approved passkey replacement is a different lifecycle. It cannot demonstrate containment, end an agent session or prove that an old agent key is now rejected. Keep monitoring, policy activation and enforcement evidence separate.

On an uncertain rotation reconcile the same switch before another attempt. Keep an unresolved branch held and sign-out outstanding until confirmed. Restoring a parent does not resume children. An oversight decision in 029 can consume the current hold status, never bypass it.

## Comparison sources

`openWallet 8be8a2a6af12` · `code 6fb72ed4c820` · `spec 878293fb3ed8`

| Role | Revision | Document and line | Rule |
| --- | --- | --- | --- |
| Spec pin | `openWallet-spec@878293fb3e` | `openspec/specs/openxwallet/spec.md#L173` | Revocation propagates through the chain |
| Spec pin | `openWallet-spec@878293fb3e` | `openspec/specs/openxwallet-agent-profile/spec.md#L8` | An agent holder declares its composition |
| Wallet proposal | `openWallet-spec@f32c695d6c` | `openspec/changes/add-openwallet-passkey-provider/specs/openwallet-passkey-provider/spec.md#L69` | Passkey lifecycle and recovery evidence |

Line numbers refer to the recorded Git objects. The [reference table](../../requirements/mobile-delivery-baseline.md#reference-revisions) distinguishes pinned material, later proposals and separate branches.

## Acceptance impact

| Case | Review point | Contract | Story | Task |
| --- | --- | --- | --- | --- |
| [W07-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) | Show incomplete containment evidence | [FR-001](contracts/interactions.md#fr-001) | US1 | [T005](tasks.md#acceptance-coverage) |
| [W08-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-11-reconcile-activation) | Reconcile activation | [FR-002](contracts/interactions.md#fr-002) | US2 | [T013](tasks.md#acceptance-coverage) |
| [W10-06](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-06-follow-outstanding-sign-out) | Follow outstanding sign-out | [FR-004](contracts/interactions.md#fr-004) | US1 | [T007](tasks.md#acceptance-coverage) |
| [W10-08](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-08-gate-recovery-on-evidence) | Gate recovery on evidence | [FR-004](contracts/interactions.md#fr-004) | US1 | [T008](tasks.md#acceptance-coverage) |
| [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | Hold an unresolved branch | [FR-004](contracts/interactions.md#fr-004) | US1 | [T007](tasks.md#acceptance-coverage) |

These examples identify where the comparison matters. The [full case list](../../requirements/mobile-delivery/cases.csv) retains all 48 cases for 028-mobile-agent-protection in their approved stories. All 20 tasks remain open, including the two initial tasks and the final cross-cutting check.

| Story | Scope | Tasks | Cases |
| --- | --- | --- | --- |
| US1 | Contain the affected branch | T003–T009 | 23 |
| US2 | Preview a policy before enforcing it | T010–T014 | 12 |
| US3 | Replace a credential without switching twice | T015–T019 | 13 |

## Planned files

The code pin contains 0 of 21 proposed source paths. The remaining 21 source paths and all 15 test paths are absent. Other mobile features also name 0 of these source paths. The [file list](../../requirements/mobile-delivery/paths.csv) records every task and shared path in order.

No planned path coincides with a change on the Android provider branch. Wallet-local examples and the debug build supply no mobile packaging or platform acceptance. Keep the feature-numbered tests in the approved order.

A matching path calls for comparing the eventual file contents before editing. It provides no evidence that a story has shipped or a check has run. Retain the [approved conditions](readiness.md#evidence-from-predecessors) and review any changed input before delivery.
