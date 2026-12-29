# Interaction contracts — Decide and audit agent requests

**openWallet · W11–W14** · [Plan](../plan.md) · [Records](../data-model.md) · [Validation](../quickstart.md) · [Original routes](../../../openspec/changes/define-mobile-agent-oversight/coverage.md)

## Shared boundary

These are proposed user and service interactions. Existing governed names, versions and authority checks still apply. Do not treat these descriptions as transport schemas.

Recheck authority at use. Only a matching broker receipt can establish broker completion. Separate admission, bounded delivery, later hold and any outstanding provider action.

Bind an action to the current actor, scope, selected object, applicable version and originating view. Before a protected effect, check permission and freshness again. A changed context invalidates the review. A lost reply offers a status check against the same operation. Retire a dismissed view before accepting any return.

## FR-001

[W11 Agent access requests](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests) · [10 planned cases](../acceptance.md#fr-001)

**Request** · Inspect the actual requester and a bounded proposed task.

**Permitted result** · Narrow the scope and recheck at exercise. Charge a shared allowance against one confirmed admission.

**Refusal or interruption** · An expired chain or exhausted shared use blocks the task. Reconcile an unknown response once.

**Dependency cases** · [W11-10](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once)

[A10](../../../requirements/mobile-speckit-convergence.md#a10) · On an uncertain outcome, query the same operation. Never debit again, deliver again or infer successful broker use without its receipt.

## FR-002

[W12 Approval Center](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center) · [15 planned cases](../acceptance.md#fr-002)

**Request** · Open an authenticated review for the current assignment.

**Permitted result** · Show risk, chain and exact terms before an explicit attributable decision. Request separate broker review when applicable.

**Refusal or interruption** · Reject stale reviewers, duplicate holders and unknown required terms. Approval alone cannot report broker success.

**Dependency cases** · [W12-13](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · [W12-14](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [W12-15](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities)

[A10](../../../requirements/mobile-speckit-convergence.md#a10) · Require the matching broker receipt for successful use. A review approval cannot spend the same allowance again.

[A11](../../../requirements/mobile-speckit-convergence.md#a11) · Bind the review reference to the current decision. Missing or changed evidence, or expiry before admission, cannot yield a successful-use receipt.

[R07](../../../requirements/mobile-speckit-readiness.md#r07) · Require a matching broker receipt for the original operation. A reviewer decision cannot establish admission, dispatch or successful use.

## FR-003

[W13 Permission reviews](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews) · [11 planned cases](../acceptance.md#fr-003)

**Request** · Schedule or open a grant review.

**Permitted result** · Show individual decisions, outstanding work and the unchanged expiry.

**Refusal or interruption** · Reject stale dispositions and escalate overdue work without silently renewing access.

**Dependency cases** · [W13-11](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)

## FR-004

[W14 Agent activity and audit](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit) · [10 planned cases](../acceptance.md#fr-004)

**Request** · Trace an authorized task and response.

**Permitted result** · Show acting holder, key, ancestry, permitted delivery, blocked exports and subsequent actions in time order.

**Refusal or interruption** · Exclude raw content. Unknown delivery and outstanding closure remain visible.

**Dependency cases** · [W14-10](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes)

## Return routes

Keep the caller and its selected record separate from the destination. Verify the result on return. Cancelling creates no new authority.

| From | Existing destination | Review before accepting a result |
| --- | --- | --- |
| [W12.3 All 200 agents](../../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | [W05.2 All agents](../../../openspec/changes/define-mobile-agent-management/coverage.md#w05) | [W12-01](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [W12-05](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) |
| [W12.5 Agent profile](../../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | [W05.3 Agent details](../../../openspec/changes/define-mobile-agent-management/coverage.md#w05) | [W12-01](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [W12-05](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) |
| [W12.9 Choose a login](../../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | openPass X02.3 Choose a login | [W12-02](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-02-review-risk-and-chain) · [W12-06](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-06-review-a-high-risk-sign-in) · [W12-15](../../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) |
