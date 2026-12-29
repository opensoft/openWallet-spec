# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Delivery plan approved by Brett · 2026-12-28 · Design and specification only**

[Combined plan](../../requirements/mobile-delivery-plan.md#delivery-order) · [Approved baseline](delivery-baseline.md) · [Spec Kit plan](plan.md) · [Task order](tasks.md#dependencies-and-execution-order) · [Acceptance](acceptance.md) · [Walkthrough](quickstart.md#fictional-walkthrough)

**First outcome** · Register an accountable agent without granting it authority by default.

21 open tasks · 3 story increments · 38 primary scenarios · 54 original previews (22 / 9 / 23 in MVP / Beta / Future order)

## Entry

| Input from | Paired cases | Check before relying on the result |
| --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-plan.md) | [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) → [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) | Offer custody evidence for the wrong purpose. Refuse the assignment and show the missing accountable holder. |

[Required inputs and failure responses](readiness.md#evidence-from-predecessors) · [Task references for both sides](../../requirements/mobile-delivery-planning/dependencies.csv)

Before implementation, identify the delivery owner and selected scope, record exclusions and obtain product and security review. The checks in [OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-management/tasks.md#3-prepare-a-separate-implementation-handoff) remain open. A design example may use a fictional result. The corresponding integration stays unconfirmed until the owning service supplies current evidence.

## Delivery sequence

Start US1 with [T001](tasks.md#phase-1--setup) then [T002](tasks.md#phase-2--foundational-prerequisites). Check the subject, exact composition, owner and independent group constraints at every sensitive action. On missing input block the affected operation and preserve the reason without leaking prompts.

### US1 · Register a verified agent once

[T003–T009](tasks.md#phase-3--user-story-1--register-a-verified-agent-once-p1) · 14 primary cases · [FR-001](acceptance.md#fr-001)

Verify holder, exact composition and owner. Distinguish missing proof from confirmed drift before creating or reusing a wallet.

**Exit condition SC-001** · One registration produces one wallet and zero implicit permissions. No affected descendant can continue after confirmed drift.

**Check together** · [W04-08 · Create exactly one wallet](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) · [W04-13 · Distinguish missing proof from drift](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift)

### US2 · See the actual effect of a group change

[T010–T014](tasks.md#phase-4--user-story-2--see-the-actual-effect-of-a-group-change-p2) · 12 primary cases · [FR-002](acceptance.md#fr-002)

Preview group changes against independent restrictions. A resumed group cannot revive authority lost through drift.

**Exit condition SC-002** · Group resumption restores zero grants for a changed composition. Unaffected members retain their own results.

**Check together** · [W05-07 · Preview roster changes](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) · [W05-12 · Require human issuance after drift](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift)

### US3 · Delegate a narrower task

[T015–T020](tasks.md#phase-5--user-story-3--delegate-a-narrower-task-p3) · 12 primary cases · [FR-003](acceptance.md#fr-003)

Narrow the task along its entire ancestor chain. Apply depth and shared limits before asking 029 for the actual consumption decision.

**Exit condition SC-003** · No child exceeds any ancestor’s limit. One remaining level permits at most one additional level of delegation.

**Check together** · [W06-07 · Count remaining handoffs](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) · [W06-12 · Reject an unavailable ancestor](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor)

## Work order

Follow the stories in order. The minimum inputs below apply to isolated exercises only. Each pair may overlap after its prerequisite. Both tasks must finish before the next task.

| Story | Minimum inputs | After | Eligible pair | Rejoin at | Route tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | Foundation only | T004 | T005 + T006 | T007 | MVP / Beta |
| US2 | US1 | T010 | T011 + T012 | T013 | MVP / Beta / Future |
| US3 | US1 | T015 | T016 + T017 | T018 | Future |

[Task sequence and checks](../../requirements/mobile-delivery-planning/work-order.csv) · [Original tiers and case owners](../../requirements/mobile-delivery-planning/routes.csv) · [Scope rules](../../requirements/mobile-delivery-plan.md#d03)

## Cross-feature returns

Revisit these surfaces when both sides are available. A simulated return leaves integrated acceptance open. The step numbers below identify where to perform that check.

| Route or surface | Recheck at | Required result |
| --- | --- | --- |
| [W06.7 → W12.1](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) | 13 · 029 | A pending request grants no child authority. |
| [W06.9 → W12.14](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) | 13 · 029 | Only the matching reviewer decision can deny the request. |

## Shared changes and checks

The 22 planned source paths are absent from the approved code pin and have no shared editing order across features. Keep the proposed Python reference scope and feature-numbered test names. A passing reference check would leave native client and provider evidence open. See the [approved file list](../../requirements/mobile-delivery/paths.csv).

## Feature close

After all stories, use [T021](tasks.md#phase-6--polish-and-cross-cutting-concerns) for the combined check. Change one component after delegation and restore the group. Confirm affected descendants stay blocked, unrelated members retain their results and fresh human issuance is needed after drift.

**If interrupted** · Keep the affected branch suspended while proof is incomplete. Preserve confirmed revocations and never restore a previous grant by replaying the registration response.

**Evidence to retain** · Record composition version, proof verdict, accountable holder alias, grant lineage and shared remaining use. Keep raw prompts, keys and live workload credentials outside evidence.

## Downstream use

These examples connect the receiving checks to this feature. They do not replace the full acceptance map.

| Receiver | Provide evidence for | Recheck with |
| --- | --- | --- |
| [028](../028-mobile-agent-protection/delivery-plan.md) | [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · T007 | [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · T007 |
| [029](../029-mobile-agent-oversight/delivery-plan.md) | [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · T018 | [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · T006 |
| openPass 013 | [W04-14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision) · T008 | openPass X02-07 · T017 |
