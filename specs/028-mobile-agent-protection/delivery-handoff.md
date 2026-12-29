# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Delivery handoff approved by Brett · 2026-12-28 · Design and specification only**

[Handoff guide](../../requirements/mobile-delivery-handoff.md) · [Decision record](../../requirements/mobile-delivery-handoff/record.md) · [Scope rows](../../requirements/mobile-delivery-handoff/scope.csv) · [Approved plan](delivery-plan.md) · [Approved criteria](checklists/delivery-readiness.md) · [OpenSpec reviews](../../openspec/changes/define-mobile-agent-protection/tasks.md)

**Risk summary, policy preview and key replacement** · Contain one branch while exposing what is still unconfirmed elsewhere.

No owner, delivery revision, client or tier has been selected. Implementation remains on hold. Compare the story examples independently. Record all applicable cases for any later scope.

## Prepare the review

**Fictional setup** · Use one affected parent with two overlapping findings, one held child and one unaffected peer. Keep a monitor-only policy draft and separate credential versions.

**Sources to check** · Containment service, current policy consumer and credential verifier. Record local suspension, descendant decisions, enforcement and remote retirement independently. A healthy replacement cannot establish rejection of the old key.

**Decide before relying on this scope** · Name the authoritative policy vocabulary and version, consuming verifier and signer evidence required for cutover. Monitoring has no enforcement effect.

**Open reviews** · 3.1 product and design reviewers (scope review) · 3.2 delivery owner to be named (before implementation) · 3.3 product and security reviewers (before implementation). See [required evidence](delivery-readiness.md#open-decisions) and the [reference revisions](delivery-baseline.md).

## Receive from earlier features

Before T001, confirm the required results from 027/T021 on the selected revisions. The entry example limits what the first story can claim. Complete the receiving example at its own story even when that comes later.

| Producer | Entry check | Receiving check | Limit at entry |
| --- | --- | --- | --- |
| [027](../027-mobile-agent-management/delivery-handoff.md#us1) US1 T007 [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) | US1 T007 [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | US1 T007 [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | Withhold proof for one descendant, then confirm drift. Keep the unresolved branch held and preserve revocation when evidence returns. |

[Interruption details](../../requirements/mobile-delivery-readiness/handoffs.csv) · [Required input by dependency](../../requirements/mobile-delivery-planning/dependencies.csv)

## Story sequence

Use [the work order](../../requirements/mobile-delivery-planning/work-order.csv) for all 20 tasks. Include setup and foundation once in US1. Only the indicated tasks may overlap, after their inputs are current. Rejoin before continuing. The final check is separate.

The two examples in each story link to an adopted case, its design reference and its interaction contract. Examples may use different tiers and separate fixtures. The quoted status and focus target are approved guidance for the indicated state. Keep protected details off locked surfaces.

### US1

**Contain the affected branch** · [T001–T009](tasks.md) · 23 cases · MVP / Beta / Future

After T004, pair T005 with T006. Rejoin at T007. Keep separate observations for the view at T006 and the flow at T009.

1. [W07-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) · [W07.1 Security overview](../../requirements/mobile-previews/W07-01.png) · Beta · [FR-001](contracts/interactions.md#fr-001) · T005 — Show the parent once at its highest risk even when two lists include it. Compare unique agents with findings and label missing evidence.
2. [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · [W10.17 Recovery blocked](../../requirements/mobile-previews/W10-17.png) · MVP · [FR-004](contracts/interactions.md#fr-004) · T007 — Suspend the affected branch while a provider receipt is missing. Retain containment, display remote uncertainty and keep children held after the parent is individually restored.

**Status example** · “Branch contained. Provider confirmation pending.” **Focus** · Outstanding provider result within the response plan.

**Exit condition SC-001** · There is one risk count per visible agent. No descendant resumes automatically after a parent is cleared.

### US2

**Preview a policy before enforcing it** · [T010–T014](tasks.md#phase-4--user-story-2--preview-a-policy-before-enforcing-it-p2) · 12 cases · Future

After T010, pair T011 with T012. Rejoin at T013. Keep separate observations for the view at T012 and the flow at T014.

1. [W08-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) · [W08.15 Monitor only](../../requirements/mobile-previews/W08-15.png) · Future · [FR-002](contracts/interactions.md#fr-002) · T011 — Preview a monitor-only rule. Show projected decisions separately and leave live grants, credentials and suspensions unchanged.
2. [W08-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [W08.16 Confirm enforcement](../../requirements/mobile-previews/W08-16.png) · Future · [FR-002](contracts/interactions.md#fr-002) · T013 — Change the consuming rule version between comparison and activation. Keep the previous policy, block the stale draft and request a refreshed comparison.

**Status example** · “Policy changed. Compare the current version before activating.” **Focus** · Version comparison with the changed rule.

**Exit condition SC-002** · Monitoring performs zero enforcement actions. Only a still-current reviewed version can be activated.

### US3

**Replace a credential without switching twice** · [T015–T019](tasks.md#phase-5--user-story-3--replace-a-credential-without-switching-twice-p3) · 13 cases · MVP / Beta / Future

After T015, pair T016 with T017. Rejoin at T018. Keep separate observations for the view at T017 and the flow at T019.

1. [W09-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) · [W09.11 Verification failed](../../requirements/mobile-previews/W09-11.png) · MVP · [FR-003](contracts/interactions.md#fr-003) · T018 — Fail verification before cutover. Keep the original only if valid and uncompromised, within its original lifetime. Show that no switch occurred.
2. [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) · [W09.12 Retirement pending](../../requirements/mobile-previews/W09-12.png) · MVP · [FR-003](contracts/interactions.md#fr-003) · T018 — Separately succeed at cutover and lose retirement confirmation. Query only the former version. Never repeat the switch or extend an expired key.

**Status example** · “Replacement active. Retirement of the old key is unconfirmed.” **Focus** · Pending retirement step.

**Exit condition SC-003** · An interrupted retirement causes zero repeat switches. A replacement is never counted as proof of old-key rejection.

## Reconcile and pass on

For these routes, an earlier mock result leaves the joint check open. At the later step use both sides on compatible revisions.

| From | Return or additional check | Recheck at | Required result |
| --- | --- | --- | --- |
| [W08.10](../../openspec/changes/define-mobile-agent-protection/coverage.md#w08) · Future | [W13.1](../../openspec/changes/define-mobile-agent-oversight/coverage.md#w13) · Beta | [029](../029-mobile-agent-oversight/delivery-handoff.md) | Scheduling a review does not change grant validity. |

Supply only the confirmed result to each receiver. Withhold it if stale or unresolved. The receiver must recheck its own scope.

| Result here | Receiving story | Interruption to check together |
| --- | --- | --- |
| US1 T007 [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | [029](../029-mobile-agent-oversight/delivery-handoff.md#us3) US3 T016 [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) | Receive a downstream result while a hold is active. Retain the individual outcome without reopening the held branch. |
| US1 T007 [W10-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-05-contain-the-named-branch) | openPass 013 US3 T017 X02-12 | Apply a hold immediately before admission. Deny the request without retrieving a credential or dispatching work. |

**After the last story** · [T020](delivery-plan.md#feature-close) · pytest. Hold a branch while a key switches and provider sign-out is delayed. Change the policy version before activation. Confirm the old policy remains effective and a child cannot resume with its parent.

**Evidence to request** · Record policy revision, affected aliases, admission and hold order, cutover, retirement and external closure separately. Retain unknown outcomes. Exclude old and new key values and raw incident payloads.

[Evidence limits](delivery-readiness.md#evidence-limits) · [Full acceptance map](acceptance.md) · [Proposed interactions](contracts/interactions.md) · [Tasks](tasks.md) · [Walkthrough](quickstart.md#fictional-walkthrough)
