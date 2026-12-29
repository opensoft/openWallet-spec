# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Delivery plan approved by Brett · 2026-12-28 · Design and specification only**

[Combined plan](../../requirements/mobile-delivery-plan.md#delivery-order) · [Approved baseline](delivery-baseline.md) · [Spec Kit plan](plan.md) · [Task order](tasks.md#dependencies-and-execution-order) · [Acceptance](acceptance.md) · [Walkthrough](quickstart.md#fictional-walkthrough)

**First outcome** · Admit one bounded use and retain the evidence needed to explain it later.

20 open tasks · 3 story increments · 46 primary scenarios · 73 original previews (34 / 25 / 14 in MVP / Beta / Future order)

## Entry

| Input from | Paired cases | Check before relying on the result |
| --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-plan.md) | [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) → [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) | Present two keys belonging to one person. Count one holder and leave the second approval outstanding. |
| [027](../027-mobile-agent-management/delivery-plan.md) | [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) → [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) | Lose the ancestor during a race for the last use. Recheck the chain and allow no new debit from a stale approval. |
| [028](../028-mobile-agent-protection/delivery-plan.md) | [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) → [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) | Receive a downstream result while a hold is active. Retain the individual outcome without reopening the held branch. |

[Required inputs and failure responses](readiness.md#evidence-from-predecessors) · [Task references for both sides](../../requirements/mobile-delivery-planning/dependencies.csv)

Before implementation, identify the delivery owner and selected scope, record exclusions and obtain product and security review. The checks in [OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-oversight/tasks.md#3-prepare-a-separate-implementation-handoff) remain open. A design example may use a fictional result. The corresponding integration stays unconfirmed until the owning service supplies current evidence.

## Delivery sequence

Start US1 with [T001](tasks.md#phase-1--setup) then [T002](tasks.md#phase-2--foundational-prerequisites). Check subject, ancestry, remaining allowance, reviewer eligibility, active terms and holds before each decision and exercise. Return a reason for unavailable evidence without silently extending a grant.

### US1 · Decide one bounded request

[T003–T010](tasks.md#phase-3--user-story-1--decide-one-bounded-request-p1) · 25 primary cases · [FR-001](acceptance.md#fr-001), [FR-002](acceptance.md#fr-002)

Check the current requester, reviewer, distinct holder count and remaining allowance together. Spend the final use once.

**Exit condition SC-001** · A final shared use can be spent once. Two keys held by one holder count as one holder.

**Check together** · [W11-10 · Spend a shared limit once](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-13 · Prevent duplicate holder approval](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval)

### US2 · Review grants without extending them

[T011–T015](tasks.md#phase-4--user-story-2--review-grants-without-extending-them-p2) · 11 primary cases · [FR-003](acceptance.md#fr-003)

Review individual grants under the current assignment. Reassignment and scheduling cannot extend scope or validity.

**Exit condition SC-002** · Every reviewed grant has an identifiable disposition or outstanding status. Reassignment extends zero grants.

**Check together** · [W13-07 · Confirm individual decisions](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) · [W13-11 · Recheck who can decide](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)

### US3 · Reconstruct a task after an incident

[T016–T019](tasks.md#phase-5--user-story-3--reconstruct-a-task-after-an-incident-p3) · 10 primary cases · [FR-004](acceptance.md#fr-004)

Trace acting key, ancestry, admission, bounded output and outstanding external results without retaining a raw response.

**Exit condition SC-003** · Each permitted action traces to its acting key and grant chain. The bounded result contains zero reusable credentials or raw records.

**Check together** · [W14-07 · Account for returned data](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) · [W14-10 · Retain independent outcomes](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes)

## Work order

Follow the stories in order. The minimum inputs below apply to isolated exercises only. Each pair may overlap after its prerequisite. Both tasks must finish before the next task.

| Story | Minimum inputs | After | Eligible pair | Rejoin at | Route tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | Foundation only | T005 | T006 + T007 | T008 | MVP / Beta / Future |
| US2 | US1 | T011 | T012 + T013 | T014 | Beta / Future |
| US3 | US1 | T015 | T016 + T017 | T018 | MVP / Beta / Future |

[Task sequence and checks](../../requirements/mobile-delivery-planning/work-order.csv) · [Original tiers and case owners](../../requirements/mobile-delivery-planning/routes.csv) · [Scope rules](../../requirements/mobile-delivery-plan.md#d03)

## Cross-feature returns

Revisit these surfaces when both sides are available. A simulated return leaves integrated acceptance open. The step numbers below identify where to perform that check.

| Route or surface | Recheck at | Required result |
| --- | --- | --- |
| [W06.7 → W12.1](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) | 13 · 029 | A pending request grants no child authority. |
| [W06.9 → W12.14](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) | 13 · 029 | Only the matching reviewer decision can deny the request. |
| [W08.10 → W13.1](../../openspec/changes/define-mobile-agent-protection/coverage.md#w08) | 13 · 029 | Scheduling a review does not change grant validity. |
| [W12.9 → X02.3](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | 14 · 013 | A private selection gives no broker authority. |

## Shared changes and checks

The 21 planned source paths are absent from the approved code pin and have no shared editing order across features. Keep the proposed Python reference scope and feature-numbered test names. A passing reference check would leave native client and provider evidence open. See the [approved file list](../../requirements/mobile-delivery/paths.csv).

## Feature close

After all stories, use [T020](tasks.md#phase-6--polish-and-cross-cutting-concerns) for the combined check. Race two requests for one allowance. Reassign review, impose a hold and delay provider status. Reconstruct the order from separate admission and result records. Leave broker outcomes pending until 013 returns matching evidence.

**If interrupted** · Keep stale decisions ineffective. Look up the original admission before any retry and preserve unresolved sign-out or containment independently of review closure.

**Evidence to retain** · Record the distinct holder count, policy version, operation alias, authoritative consumption result, broker receipt and any later hold. Preserve unknown delivery separately from denial. Never include raw records or reusable secrets.

## Downstream use

These examples connect the receiving checks to this feature. They do not replace the full acceptance map.

| Receiver | Provide evidence for | Recheck with |
| --- | --- | --- |
| openPass 013 | [W12-15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · T009 | openPass X02-13 · T019 |
