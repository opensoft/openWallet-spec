# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Delivery handoff approved by Brett · 2026-12-28 · Design and specification only**

[Handoff guide](../../requirements/mobile-delivery-handoff.md) · [Decision record](../../requirements/mobile-delivery-handoff/record.md) · [Scope rows](../../requirements/mobile-delivery-handoff/scope.csv) · [Approved plan](delivery-plan.md) · [Approved criteria](checklists/delivery-readiness.md) · [OpenSpec reviews](../../openspec/changes/define-mobile-agent-oversight/tasks.md)

**Bounded use, independent decisions and audit** · Admit one bounded use and retain the evidence needed to explain it later.

No owner, delivery revision, client or tier has been selected. Implementation remains on hold. Compare the story examples independently. Record all applicable cases for any later scope.

## Prepare the review

**Fictional setup** · Give two children one remaining shared use. Use one holder with two keys and a separate eligible reviewer. Keep one admitted task whose provider response is delayed.

**Sources to check** · Live grant and allowance service, review register and independent broker receipt. Match the exact operation, holder identity and remaining authority before use. Preserve original admission, bounded result and later containment as separate events.

**Decide before relying on this scope** · Identify the live source of remaining use, current reviewer eligibility, policy terms and independent broker receipts. A historic audit record cannot replace current authorization.

**Open reviews** · 3.1 product and design reviewers (scope review) · 3.2 delivery owner to be named (before implementation) · 3.3 product and security reviewers (before implementation). See [required evidence](delivery-readiness.md#open-decisions) and the [reference revisions](delivery-baseline.md).

## Receive from earlier features

Before T001, confirm the required results from 026/T021, 027/T021, 028/T020 on the selected revisions. The entry example limits what the first story can claim. Complete the receiving example at its own story even when that comes later.

| Producer | Entry check | Receiving check | Limit at entry |
| --- | --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-handoff.md#us2) US2 T013 [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) | US1 T009 [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) | US1 T009 [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) | Present two keys belonging to one person. Count one holder and leave the second approval outstanding. |
| [027](../027-mobile-agent-management/delivery-handoff.md#us3) US3 T018 [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) | US1 T006 [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) | US1 T006 [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) | Lose the ancestor during a race for the last use. Recheck the chain and allow no new debit from a stale approval. |
| [028](../028-mobile-agent-protection/delivery-handoff.md#us1) US1 T007 [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | US1 T006 [W11-02](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-02-exercise-a-grant) | US3 T016 [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) | Require a current chain and no applicable hold before use. Keep provider reconciliation distinct from the admission. |

[Interruption details](../../requirements/mobile-delivery-readiness/handoffs.csv) · [Required input by dependency](../../requirements/mobile-delivery-planning/dependencies.csv)

## Story sequence

Use [the work order](../../requirements/mobile-delivery-planning/work-order.csv) for all 20 tasks. Include setup and foundation once in US1. Only the indicated tasks may overlap, after their inputs are current. Rejoin before continuing. The final check is separate.

The two examples in each story link to an adopted case, its design reference and its interaction contract. Examples may use different tiers and separate fixtures. The quoted status and focus target are approved guidance for the indicated state. Keep protected details off locked surfaces.

### US1

**Decide one bounded request** · [T001–T010](tasks.md) · 25 cases · MVP / Beta / Future

After T005, pair T006 with T007. Rejoin at T008. Keep separate observations for the view at T007 and the flow at T010.

1. [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W11.8 Approve one action](../../requirements/mobile-previews/W11-08.png) · MVP · [FR-001](contracts/interactions.md#fr-001) · T006 — Race two eligible requests for one remaining use. Bind the successful decision to one task only. Resolve a lost reply without spending again.
2. [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · [W12.15 Approval receipt](../../requirements/mobile-previews/W12-15.png) · MVP · [FR-002](contracts/interactions.md#fr-002) · T009 — Submit two decisions from different keys of one holder where two holders are required. Reject the duplicate and recheck the parent before another person decides.

**Status example** · “One more independent holder must decide.” **Focus** · Outstanding approval requirement.

**Exit condition SC-001** · A final shared use can be spent once. Two keys held by one holder count as one holder.

### US2

**Review grants without extending them** · [T011–T015](tasks.md#phase-4--user-story-2--review-grants-without-extending-them-p2) · 11 cases · Beta / Future

After T011, pair T012 with T013. Rejoin at T014. Keep separate observations for the view at T013 and the flow at T015.

1. [W13-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) · [W13.9 Decision receipt](../../requirements/mobile-previews/W13-09.png) · Beta · [FR-003](contracts/interactions.md#fr-003) · T014 — Review two grants with separate labels. Change one before confirmation. Retain the confirmed decision and identify the stale entry. Keeping a grant cannot extend it.
2. [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) · [W13.12 Assigned to another reviewer](../../requirements/mobile-previews/W13-12.png) · Future · [FR-003](contracts/interactions.md#fr-003) · T014 — Reassign the pending review and return the earlier reviewer’s late confirmation. Reject it, show the new reviewer and retain the original deadline.

**Status example** · “Reviewer changed. Your decision was not applied.” **Focus** · Reassigned grant and its original deadline.

**Exit condition SC-002** · Every reviewed grant has an identifiable disposition or outstanding status. Reassignment extends zero grants.

### US3

**Reconstruct a task after an incident** · [T016–T019](tasks.md#phase-5--user-story-3--reconstruct-a-task-after-an-incident-p3) · 10 cases · MVP / Beta / Future

After T015, pair T016 with T017. Rejoin at T018. Keep separate observations for the view at T017 and the flow at T019.

1. [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) · [W14.11 Data returned](../../requirements/mobile-previews/W14-11.png) · MVP · [FR-004](contracts/interactions.md#fr-004) · T016 — Compare the allowed aggregate count, refused rows and a missing delivery receipt. Unknown delivery cannot become zero results. Keep raw records hidden.
2. [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) · [W14.16 Audit summary](../../requirements/mobile-previews/W14-16.png) · Beta · [FR-004](contracts/interactions.md#fr-004) · T016 — Finish a previously admitted task after a hold. Link admission, bounded completion, containment and missing provider confirmation without asserting a new authorization.

**Status example** · “Task completed. Provider confirmation is still pending.” **Focus** · Event timeline and unresolved provider step.

**Exit condition SC-003** · Each permitted action traces to its acting key and grant chain. The bounded result contains zero reusable credentials or raw records.

## Reconcile and pass on

For these routes, an earlier mock result leaves the joint check open. At the later step use both sides on compatible revisions.

| From | Return or additional check | Recheck at | Required result |
| --- | --- | --- | --- |
| [W06.7](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) · Future | [W12.1](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) · MVP | [029](../029-mobile-agent-oversight/delivery-handoff.md) | A pending request grants no child authority. |
| [W06.9](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) · Future | [W12.14](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) · MVP | [029](../029-mobile-agent-oversight/delivery-handoff.md) | Only the matching reviewer decision can deny the request. |
| [W08.10](../../openspec/changes/define-mobile-agent-protection/coverage.md#w08) · Future | [W13.1](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w13) · Beta | [029](../029-mobile-agent-oversight/delivery-handoff.md) | Scheduling a review does not change grant validity. |
| [W12.9](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) · Beta | openPass X02.3 · Beta | openPass 013 | A private selection gives no broker authority. |

Supply only the confirmed result to each receiver. Withhold it if stale or unresolved. The receiver must recheck its own scope.

| Result here | Receiving story | Interruption to check together |
| --- | --- | --- |
| US1 T009 [W12-15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) | openPass 013 US4 T019 X02-13 | Lose the provider response after one admission and then revoke. Match the original broker receipt and reconcile once without dispatching again. |

**After the last story** · [T020](delivery-plan.md#feature-close) · pytest. Race two requests for one allowance. Reassign review, impose a hold and delay provider status. Reconstruct the order from separate admission and result records. Leave broker outcomes pending until 013 returns matching evidence.

**Evidence to request** · Record the distinct holder count, policy version, operation alias, authoritative consumption result, broker receipt and any later hold. Preserve unknown delivery separately from denial. Never include raw records or reusable secrets.

[Evidence limits](delivery-readiness.md#evidence-limits) · [Full acceptance map](acceptance.md) · [Proposed interactions](contracts/interactions.md) · [Tasks](tasks.md) · [Walkthrough](quickstart.md#fictional-walkthrough)
