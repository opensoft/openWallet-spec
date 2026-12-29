# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Delivery handoff approved by Brett · 2026-12-28 · Design and specification only**

[Handoff guide](../../requirements/mobile-delivery-handoff.md) · [Decision record](../../requirements/mobile-delivery-handoff/record.md) · [Scope rows](../../requirements/mobile-delivery-handoff/scope.csv) · [Approved plan](delivery-plan.md) · [Approved criteria](checklists/delivery-readiness.md) · [OpenSpec reviews](../../openspec/changes/define-mobile-agent-management/tasks.md)

**Registration, group roster and delegated assignment** · Register an accountable agent without granting it authority by default.

No owner, delivery revision, client or tier has been selected. Implementation remains on hold. Compare the story examples independently. Record all applicable cases for any later scope.

## Prepare the review

**Fictional setup** · Use a named fictional holder, two sibling agents and a child. Keep a versioned declaration for each agent and one parent with one more permitted delegation level.

**Sources to check** · Composition verifier, registration service and human grant issuer. Compare the entire ancestry, current declaration and holder at issue and use. Keep missing evidence distinct from confirmed change and preserve unaffected siblings.

**Decide before relying on this scope** · Identify the declaration source and version, accountable holder and policy limits for the entire ancestry. Distinguish group membership from a newly issued grant.

**Open reviews** · 3.1 product and design reviewers (scope review) · 3.2 delivery owner to be named (before implementation) · 3.3 product and security reviewers (before implementation). See [required evidence](delivery-readiness.md#open-decisions) and the [reference revisions](delivery-baseline.md).

## Receive from earlier features

Before T001, confirm the required results from 026/T021 on the selected revisions. The entry example limits what the first story can claim. Complete the receiving example at its own story even when that comes later.

| Producer | Entry check | Receiving check | Limit at entry |
| --- | --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-handoff.md#us2) US2 T013 [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) | US1 T005 [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) | US1 T005 [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) | Offer custody evidence for the wrong purpose. Refuse the assignment and show the missing accountable holder. |

[Interruption details](../../requirements/mobile-delivery-readiness/handoffs.csv) · [Required input by dependency](../../requirements/mobile-delivery-planning/dependencies.csv)

## Story sequence

Use [the work order](../../requirements/mobile-delivery-planning/work-order.csv) for all 21 tasks. Include setup and foundation once in US1. Only the indicated tasks may overlap, after their inputs are current. Rejoin before continuing. The final check is separate.

The two examples in each story link to an adopted case, its design reference and its interaction contract. Examples may use different tiers and separate fixtures. The quoted status and focus target are approved guidance for the indicated state. Keep protected details off locked surfaces.

### US1

**Register a verified agent once** · [T001–T009](tasks.md) · 14 cases · MVP / Beta

After T004, pair T005 with T006. Rejoin at T007. Keep separate observations for the view at T006 and the flow at T009.

1. [W04-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) · [W04.9 New wallet](../../requirements/mobile-previews/W04-09.png) · MVP · [FR-001](contracts/interactions.md#fr-001) · T005 — Lose the registration reply. Return to the same wallet, show its custodian and zero initial permissions. Do not display private credentials.
2. [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · [W04.18 Suspended wallet](../../requirements/mobile-previews/W04-18.png) · MVP · [FR-001](contracts/interactions.md#fr-001) · T007 — Separately withhold the composition comparison, then confirm drift on a previously authorized branch. Block use for missing evidence. On confirmed change invalidate the affected grants and descendants.

**Status example** · “Composition changed. Access on this branch was revoked.” **Focus** · Affected agent status and triggering event.

**Exit condition SC-001** · One registration produces one wallet and zero implicit permissions. No affected descendant can continue after confirmed drift.

### US2

**See the actual effect of a group change** · [T010–T014](tasks.md#phase-4--user-story-2--see-the-actual-effect-of-a-group-change-p2) · 12 cases · MVP / Beta / Future

After T010, pair T011 with T012. Rejoin at T013. Keep separate observations for the view at T012 and the flow at T014.

1. [W05-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) · [W05.8 Membership impact](../../requirements/mobile-previews/W05-08.png) · Future · [FR-002](contracts/interactions.md#fr-002) · T011 — Preview the names added and removed and any restrictions that survive through another group. Change the roster before confirmation and renew the preview.
2. [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) · [W05.19 Reverify an agent](../../requirements/mobile-previews/W05-19.png) · MVP · [FR-002](contracts/interactions.md#fr-002) · T013 — Lift a group suspension after one member changes composition. Keep that agent without grants until a named human issues new authority. Preserve the other members’ results.

**Status example** · “Roster changed. Review the updated membership.” **Focus** · Roster heading and changed member.

**Exit condition SC-002** · Group resumption restores zero grants for a changed composition. Unaffected members retain their own results.

### US3

**Delegate a narrower task** · [T015–T020](tasks.md#phase-5--user-story-3--delegate-a-narrower-task-p3) · 12 cases · Future

After T015, pair T016 with T017. Rejoin at T018. Keep separate observations for the view at T017 and the flow at T020.

1. [W06-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) · [W06.6 Delegation depth](../../requirements/mobile-previews/W06-06.png) · Future · [FR-003](contracts/interactions.md#fr-003) · T016 — Delegate the final permitted level. Show zero remaining for the child and reject a further hop. Preview affected work before tightening a limit.
2. [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [W06.16 Blocked request](../../requirements/mobile-previews/W06-16.png) · Future · [FR-003](contracts/interactions.md#fr-003) · T018 — Withhold one ancestor during a use. Deny that attempt. Require a new live check and distinguish an unavailable ancestor from confirmed revocation.

**Status example** · “Cannot verify the parent grant. This request is blocked.” **Focus** · First unresolved ancestor in the permission review.

**Exit condition SC-003** · No child exceeds any ancestor’s limit. One remaining level permits at most one additional level of delegation.

## Reconcile and pass on

For these routes, an earlier mock result leaves the joint check open. At the later step use both sides on compatible revisions.

| From | Return or additional check | Recheck at | Required result |
| --- | --- | --- | --- |
| [W06.7](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) · Future | [W12.1](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) · MVP | [029](../029-mobile-agent-oversight/delivery-handoff.md) | A pending request grants no child authority. |
| [W06.9](../../openspec/changes/define-mobile-agent-management/coverage.md#w06) · Future | [W12.14](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) · MVP | [029](../029-mobile-agent-oversight/delivery-handoff.md) | Only the matching reviewer decision can deny the request. |

Supply only the confirmed result to each receiver. Withhold it if stale or unresolved. The receiver must recheck its own scope.

| Result here | Receiving story | Interruption to check together |
| --- | --- | --- |
| US1 T007 [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) | [028](../028-mobile-agent-protection/delivery-handoff.md#us1) US1 T007 [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | Withhold proof for one descendant, then confirm drift. Keep the unresolved branch held and preserve revocation when evidence returns. |
| US3 T018 [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) | [029](../029-mobile-agent-oversight/delivery-handoff.md#us1) US1 T006 [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) | Lose the ancestor during a race for the last use. Recheck the chain and allow no new debit from a stale approval. |
| US1 T008 [W04-14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision) | openPass 013 US3 T017 X02-07 | Present wallet approval alone. Require the independent broker decision for the identical enrolled operation before dispatch. |

**After the last story** · [T021](delivery-plan.md#feature-close) · pytest. Change one component after delegation and restore the group. Confirm affected descendants stay blocked, unrelated members retain their results and fresh human issuance is needed after drift.

**Evidence to request** · Record composition version, proof verdict, accountable holder alias, grant lineage and shared remaining use. Keep raw prompts, keys and live workload credentials outside evidence.

[Evidence limits](delivery-readiness.md#evidence-limits) · [Full acceptance map](acceptance.md) · [Proposed interactions](contracts/interactions.md) · [Tasks](tasks.md) · [Walkthrough](quickstart.md#fictional-walkthrough)
