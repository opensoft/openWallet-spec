# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Delivery plan approved by Brett · 2026-12-28 · Design and specification only**

[Combined plan](../../requirements/mobile-delivery-plan.md#delivery-order) · [Approved baseline](delivery-baseline.md) · [Spec Kit plan](plan.md) · [Task order](tasks.md#dependencies-and-execution-order) · [Acceptance](acceptance.md) · [Walkthrough](quickstart.md#fictional-walkthrough)

**First outcome** · Contain one branch while exposing what is still unconfirmed elsewhere.

20 open tasks · 3 story increments · 48 primary scenarios · 67 original previews (21 / 22 / 24 in MVP / Beta / Future order)

## Entry

| Input from | Paired cases | Check before relying on the result |
| --- | --- | --- |
| [027](../027-mobile-agent-management/delivery-plan.md) | [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) → [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | Withhold proof for one descendant, then confirm drift. Keep the unresolved branch held and preserve revocation when evidence returns. |

[Required inputs and failure responses](readiness.md#evidence-from-predecessors) · [Task references for both sides](../../requirements/mobile-delivery-planning/dependencies.csv)

Before implementation, identify the delivery owner and selected scope, record exclusions and obtain product and security review. The checks in [OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-protection/tasks.md#3-prepare-a-separate-implementation-handoff) remain open. A design example may use a fictional result. The corresponding integration stays unconfirmed until the owning service supplies current evidence.

## Delivery sequence

Start US1 with [T001](tasks.md#phase-1--setup) then [T002](tasks.md#phase-2--foundational-prerequisites). Check the exact subject, authorized branch, policy revision, active signer and holder state before action. Keep local suspension, provider outcome and retirement separately attributable when confirmations arrive out of order.

### US1 · Contain the affected branch

[T003–T009](tasks.md#phase-3--user-story-1--contain-the-affected-branch-p1) · 23 primary cases · [FR-001](acceptance.md#fr-001), [FR-004](acceptance.md#fr-004)

Apply the hold to the named branch and show independent revocation, session and descendant outcomes.

**Exit condition SC-001** · There is one risk count per visible agent. No descendant resumes automatically after a parent is cleared.

**Check together** · [W07-05 · Reconcile risk counts](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) · [W10-11 · Hold an unresolved branch](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)

### US2 · Preview a policy before enforcing it

[T010–T014](tasks.md#phase-4--user-story-2--preview-a-policy-before-enforcing-it-p2) · 12 primary cases · [FR-002](acceptance.md#fr-002)

Exercise monitoring with no enforcement. Revalidate the exact version and consuming policy terms before activation.

**Exit condition SC-002** · Monitoring performs zero enforcement actions. Only a still-current reviewed version can be activated.

**Check together** · [W08-03 · Monitor first](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) · [W08-12 · Revalidate before enforcing](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing)

### US3 · Replace a credential without switching twice

[T015–T019](tasks.md#phase-5--user-story-3--replace-a-credential-without-switching-twice-p3) · 13 primary cases · [FR-003](acceptance.md#fr-003)

Separate verifier readiness, switch and retirement. Recover a lost cutover reply without repeating the switch.

**Exit condition SC-003** · An interrupted retirement causes zero repeat switches. A replacement is never counted as proof of old-key rejection.

**Check together** · [W09-10 · Distinguish failures across cutover](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) · [W09-13 · Avoid rotating twice](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice)

## Work order

Follow the stories in order. The minimum inputs below apply to isolated exercises only. Each pair may overlap after its prerequisite. Both tasks must finish before the next task.

| Story | Minimum inputs | After | Eligible pair | Rejoin at | Route tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | Foundation only | T004 | T005 + T006 | T007 | MVP / Beta / Future |
| US2 | Foundation only | T010 | T011 + T012 | T013 | Future |
| US3 | US1 | T015 | T016 + T017 | T018 | MVP / Beta / Future |

[Task sequence and checks](../../requirements/mobile-delivery-planning/work-order.csv) · [Original tiers and case owners](../../requirements/mobile-delivery-planning/routes.csv) · [Scope rules](../../requirements/mobile-delivery-plan.md#d03)

## Cross-feature returns

Revisit these surfaces when both sides are available. A simulated return leaves integrated acceptance open. The step numbers below identify where to perform that check.

| Route or surface | Recheck at | Required result |
| --- | --- | --- |
| [W08.10 → W13.1](../../openspec/changes/define-mobile-agent-protection/coverage.md#w08) | 13 · 029 | Scheduling a review does not change grant validity. |

## Shared changes and checks

The 21 planned source paths are absent from the approved code pin and have no shared editing order across features. Keep the proposed Python reference scope and feature-numbered test names. A passing reference check would leave native client and provider evidence open. See the [approved file list](../../requirements/mobile-delivery/paths.csv).

## Feature close

After all stories, use [T020](tasks.md#phase-6--polish-and-cross-cutting-concerns) for the combined check. Hold a branch while a key switches and provider sign-out is delayed. Change the policy version before activation. Confirm the old policy remains effective and a child cannot resume with its parent.

**If interrupted** · Preserve the local hold and the last effective policy. Resolve the current signer before another action and never switch back to a compromised key.

**Evidence to retain** · Record policy revision, affected aliases, admission and hold order, cutover, retirement and external closure separately. Retain unknown outcomes. Exclude old and new key values and raw incident payloads.

## Downstream use

These examples connect the receiving checks to this feature. They do not replace the full acceptance map.

| Receiver | Provide evidence for | Recheck with |
| --- | --- | --- |
| [029](../029-mobile-agent-oversight/delivery-plan.md) | [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · T007 | [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) · T016 |
| openPass 013 | [W10-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-05-contain-the-named-branch) · T007 | openPass X02-12 · T017 |
