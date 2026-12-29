---
description: "Proposed implementation tasks for 027-mobile-agent-management"
---

# Tasks — Register agents and delegate work

**openWallet · 027-mobile-agent-management · W04–W06 · 11 of 14**

**Task list approved by Brett** · 2026-12-28 · Design and specification only. Every checkbox is future work.

[Combined review](../../requirements/mobile-speckit-tasks.md) · [Specification](spec.md) · [Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md) · [Acceptance](acceptance.md)

## Scope and conventions

**Prerequisites** · [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/tasks.md). See [dependency evidence](research.md#evidence-and-dependencies) for handling unavailable inputs.

Use the Python 3.12 reference service and a client-independent presentation model. Proposed modules under `src/mobile_wallet/` describe screen states, actions and service adapters. Bind them to disposable issuer, provider and device fixtures. The native client and provider still need separate selection and qualification. Keep the Q7 schemas, corpus, validator and assembly pins unchanged.

Paths in each task are relative to the future code leg. New paths and checks are proposed. Include the named behavioral checks with the change, using disposable inputs and the linked expected outcomes. A missing check, skipped case or unavailable dependency leaves the corresponding evidence open. No verification command below runs during document review.

Each task has a local ID, an optional parallel marker `[P]`, a story label where applicable and a build tier. `[O]` covers new interfaces, security or cross-module decisions. `[S]` covers bounded work under an existing contract. New interfaces and protected data handling in this set require the higher tier. Read a case range inclusively in the [acceptance map](acceptance.md). All conditions in the linked OpenSpec scenario apply.

[R06](../../requirements/mobile-speckit-readiness.md#r06) · Follow the [shared file order](../../requirements/mobile-speckit-readiness.md#file-ownership). Only the declared within-story pairs may overlap. Record each scenario and applicable branch separately with feature, task, revision, expected and observed disposition, and missing evidence. Keep blocked, skipped and unknown outcomes distinct. Use redacted disposable fixtures.

[R05](../../requirements/mobile-speckit-readiness.md#r05) · Use the [forward route table](../../requirements/mobile-speckit-readiness.md#forward-routes). For a later destination, use simulated returns only in isolated exercises. An authoritative result must come from the owning feature and still match the original account, request and scope. Withhold the dependent effect on a missing, late or mismatched result. Keep permitted alternatives available without bypassing mandatory policy.

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Phase 1 — Setup

Establish the [research decisions](research.md#decisions) against the [proposed sequence](plan.md#proposed-delivery-sequence).

- [ ] T001 [O] Connect holder, custodian, declared workload, observed components and grant-chain inputs to the reference boundary. Represent unavailable comparisons separately from a known mismatch. — files: `src/mobile_wallet/agent_management/registration_context.py`, `tests/mobile_wallet/agent_management/test_027_setup.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_setup.py`

## Phase 2 — Foundational prerequisites

Complete this phase before any story.

- [ ] T002 [O] Check the subject, exact composition, owner and independent group constraints at every sensitive action. On missing input block the affected operation and preserve the reason without leaking prompts. — files: `src/mobile_wallet/agent_management/eligibility.py`, `tests/mobile_wallet/agent_management/test_027_foundation.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_foundation.py`

**Checkpoint** · Suspend the affected operation on missing evidence. Maintain confirmed cascade revocations across refresh and allow reissue only through fresh human authorization.

## Phase 3 — User Story 1 · Register a verified agent once (P1)

**Goal** · An accountable owner wants to know exactly which agent is being registered and whose key it uses.

**Independent test** · Use a fictional agent with a complete declaration. Repeat confirmation and compare missing proof with a changed tool.

[FR-001](contracts/interactions.md#fr-001) · [SC-001](quickstart.md#1-register-a-verified-agent-once) · 14 primary cases

- [ ] T003 [US1] [O] Implement the Agent wallet record and validate its transitions. Transfer stewardship while a grant review is pending and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#agent-wallet) · [Agent wallet.workload ID](data-model.md#agent-wallet), [Agent wallet.holder ID](data-model.md#agent-wallet), [Agent wallet.owner](data-model.md#agent-wallet), [Agent wallet.custodian](data-model.md#agent-wallet), [Agent wallet.composition version](data-model.md#agent-wallet), [Agent wallet.registration reference](data-model.md#agent-wallet). — files: `src/mobile_wallet/agent_management/agent_wallet.py`, `tests/mobile_wallet/agent_management/test_027_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us1_records.py`
- [ ] T004 [US1] [O] Implement the Composition review record and validate its transitions. Compare missing observation with confirmed component change and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#composition-review) · [Composition review.declared version](data-model.md#composition-review), [Composition review.observed component set](data-model.md#composition-review), [Composition review.comparison time](data-model.md#composition-review), [Composition review.evidence state](data-model.md#composition-review), [Composition review.affected descendants](data-model.md#composition-review). — files: `src/mobile_wallet/agent_management/composition_review.py`, `tests/mobile_wallet/agent_management/test_027_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us1_records.py`
- [ ] T005 [P] [US1] [O] Compare the exact model version, prompt contract, tools, policy, parameters and applicable corpus. Bind an independently verified workload to its custodian and resolve one creation by the original registration reference. [FR-001](contracts/interactions.md#fr-001) · W04-01–W04-02, W04-05–W04-08. — files: `src/mobile_wallet/agent_management/workload.py`, `tests/mobile_wallet/agent_management/test_027_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us1_rules.py`
- [ ] T006 [P] [US1] [O] Show the accountable owner, workload identity, component comparison, key custodian and proposed permissions independently. Name a failed component without disclosing its private contents. — files: `src/mobile_wallet/agent_management/registration_view.py`, `tests/mobile_wallet/agent_management/test_027_us1_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us1_view.py`
- [ ] T007 [US1] [O] Evaluate stewardship changes without extending authority. On confirmed composition drift revoke affected grants and descendants immediately, retain triggering evidence and require fresh human issuance. [FR-001](contracts/interactions.md#fr-001) · W04-04, W04-11–W04-13. — files: `src/mobile_wallet/agent_management/drift.py`, `tests/mobile_wallet/agent_management/test_027_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us1_rules.py`
- [ ] T008 [US1] [O] Separate registration from a scoped grant. Send only a narrow eligible request reference for independent broker review. Refuse mismatched returns and keep the operation unavailable without the other decision. [FR-001](contracts/interactions.md#fr-001) · W04-03, W04-09–W04-10, W04-14. — files: `src/mobile_wallet/agent_management/limited_access.py`, `tests/mobile_wallet/agent_management/test_027_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us1_rules.py`
- [ ] T009 [US1] [O] Reconcile repeated registration and an owner change. Simulate an absent comparison and a changed tool separately. Prove no wallet duplication, implicit grant or automatic grant restoration. — files: `src/mobile_wallet/agent_management/registration_flow.py`, `tests/mobile_wallet/agent_management/test_027_us1_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us1_flow.py`

**Checkpoint** · One registration produces one wallet and zero implicit permissions. No affected descendant can continue after confirmed drift. Compare [W04-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) and [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift).

## Phase 4 — User Story 2 · See the actual effect of a group change (P2)

**Goal** · An operator wants to know which restrictions survive a roster change.

**Independent test** · Place one agent in two groups, suspend it and change its composition before resuming the group.

[FR-002](contracts/interactions.md#fr-002) · [SC-002](quickstart.md#2-see-the-actual-effect-of-a-group-change) · 12 primary cases

- [ ] T010 [US2] [O] Implement the Group membership record and validate its transitions. Release a single overlapping group hold and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#group-membership) · [Group membership.holder](data-model.md#group-membership), [Group membership.group](data-model.md#group-membership), [Group membership.category](data-model.md#group-membership), [Group membership.policy revision](data-model.md#group-membership), [Group membership.holds](data-model.md#group-membership), [Group membership.effective restrictions](data-model.md#group-membership). — files: `src/mobile_wallet/agent_management/group_membership.py`, `tests/mobile_wallet/agent_management/test_027_us2_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us2_records.py`
- [ ] T011 [P] [US2] [O] Resolve groups separately from categories. Recompute effective limits and prohibited actions across every current membership. Compare the exact target set again before committing a roster change. [FR-002](contracts/interactions.md#fr-002) · W05-01–W05-03, W05-05–W05-09. — files: `src/mobile_wallet/agent_management/roster.py`, `tests/mobile_wallet/agent_management/test_027_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us2_rules.py`
- [ ] T012 [P] [US2] [O] Render search, categories, overlapping group paths and before-and-after policy effects per holder. Show denial reasons and outstanding holds without implying that a category grants permission. — files: `src/mobile_wallet/agent_management/directory_view.py`, `tests/mobile_wallet/agent_management/test_027_us2_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us2_view.py`
- [ ] T013 [US2] [O] Apply scoped suspension and return individual results. Recheck composition and remaining holds on resumption. Never recreate grants invalidated by drift. [FR-002](contracts/interactions.md#fr-002) · W05-04, W05-10–W05-12. — files: `src/mobile_wallet/agent_management/group_hold.py`, `tests/mobile_wallet/agent_management/test_027_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us2_rules.py`
- [ ] T014 [US2] [O] Change a roster under a concurrent policy revision and lift one hold after a composition change. Require a fresh preview and preserve other restrictions and unaffected memberships. — files: `src/mobile_wallet/agent_management/directory_flow.py`, `tests/mobile_wallet/agent_management/test_027_us2_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us2_flow.py`

**Checkpoint** · Group resumption restores zero grants for a changed composition. Unaffected members retain their own results. Compare [W05-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) and [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift).

## Phase 5 — User Story 3 · Delegate a narrower task (P3)

**Goal** · A delegating owner wants to give a child agent only the work it can legitimately perform.

**Independent test** · Use the final permitted delegation level and then make the parent unavailable before the child acts.

[FR-003](contracts/interactions.md#fr-003) · [SC-003](quickstart.md#3-delegate-a-narrower-task) · 12 primary cases

- [ ] T015 [US3] [O] Implement the Delegation record and validate its transitions. Exercise two children against a shared remaining allowance and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#delegation) · [Delegation.parent grant](data-model.md#delegation), [Delegation.child holder](data-model.md#delegation), [Delegation.resource](data-model.md#delegation), [Delegation.action](data-model.md#delegation), [Delegation.audience](data-model.md#delegation), [Delegation.purpose](data-model.md#delegation), [Delegation.expiry](data-model.md#delegation), [Delegation.remaining uses](data-model.md#delegation), [Delegation.depth](data-model.md#delegation). — files: `src/mobile_wallet/agent_management/delegation.py`, `tests/mobile_wallet/agent_management/test_027_us3_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us3_records.py`
- [ ] T016 [P] [US3] [O] Require a distinct child holder and compare resource, action, audience, purpose, duration, use count, separation and depth at every hop. Reject a wider proposal before requesting consent. [FR-003](contracts/interactions.md#fr-003) · W06-01–W06-02, W06-05–W06-07. — files: `src/mobile_wallet/agent_management/assignment.py`, `tests/mobile_wallet/agent_management/test_027_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us3_rules.py`
- [ ] T017 [P] [US3] [O] Show both holders, every ancestor restriction, remaining depth, shared budget and affected descendants. Keep onward delegation off by default. Explain pending, refused and withdrawn states. — files: `src/mobile_wallet/agent_management/delegation_view.py`, `tests/mobile_wallet/agent_management/test_027_us3_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us3_view.py`
- [ ] T018 [US3] [O] Recheck live ancestors and composition at decision and use. Deny unresolved proof and preserve the distinction between missing evidence and confirmed revocation. Pass the same operation identity to task use for one authoritative debit. Never spend the allowance independently. [FR-003](contracts/interactions.md#fr-003) · W06-03, W06-08–W06-09, W06-12. — files: `src/mobile_wallet/agent_management/exercise.py`, `tests/mobile_wallet/agent_management/test_027_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us3_rules.py`
- [ ] T019 [US3] [O] Trace affected descendants before withdrawal, invalidate only the dependent branch and make the blocking ancestor visible without exposing the parent session. [FR-003](contracts/interactions.md#fr-003) · W06-04, W06-10–W06-11. — files: `src/mobile_wallet/agent_management/withdrawal.py`, `tests/mobile_wallet/agent_management/test_027_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us3_rules.py`
- [ ] T020 [US3] [O] Bind a child decision to the original W12 request and return route. Simulate exhaustion, unavailable ancestry and a revoked parent. The child cannot exercise a pending or invalid grant. — files: `src/mobile_wallet/agent_management/delegation_flow.py`, `tests/mobile_wallet/agent_management/test_027_us3_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/test_027_us3_flow.py`

**Checkpoint** · No child exceeds any ancestor’s limit. One remaining level permits at most one additional level of delegation. Compare [W06-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) and [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor).

## Phase 6 — Polish and cross-cutting concerns

- [ ] T021 [O] Retire stale directory selections and task responses on holder change. Verify accessible distinction between missing evidence and confirmed drift. Remove private declarations, keys and login details from all returned summaries. — files: `src/mobile_wallet/agent_management/privacy.py`, `src/mobile_wallet/agent_management/directory_state.py`, `tests/mobile_wallet/agent_management/test_027_finish.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_management/`

Use the [fictional walkthrough](quickstart.md#fictional-walkthrough) for the combined result. Keep client, version, actual observation and blocked cases separate. Record no sensitive values.

## Dependencies and execution order

Follow the phases in order for delivery. The table identifies the minimum story inputs for an isolated exercise. A fixture may supply those inputs during independent validation. Finish all stories before the last phase.

| Story | Inputs after setup | Task range | Parallel example |
| --- | --- | --- | --- |
| US1 · P1 | Foundation only | T003–T009 | After T004, pair T005 with T006. |
| US2 · P2 | US1 | T010–T014 | After T010, pair T011 with T012. |
| US3 · P3 | US1 | T015–T020 | After T015, pair T016 with T017. |

The first behavior change and the isolated view in each pair use the same approved interaction contract. Build the view with simulated responses. Join both before the next step. Keep tasks sharing a file serial, including changes from other features.

## Acceptance coverage

Each case below has one primary behavior task. The story’s integration task checks the observable result through the caller. Model and view work support the same cases.

| Task | Story | Checks | Adopted scenarios |
| --- | --- | ---: | --- |
| T005 | US1 | 6 | [W04-01](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-01-verify-agent-identity) · [W04-02](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-02-establish-custody) · [W04-05](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-05-identify-a-registered-workload) · [W04-06](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-06-compare-the-full-declared-composition) · [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) · [W04-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) |
| T007 | US1 | 4 | [W04-04](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-04-change-stewardship) · [W04-11](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-11-change-the-accountable-owner) · [W04-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-12-explain-loss-of-authority) · [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) |
| T008 | US1 | 4 | [W04-03](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-03-grant-limited-use) · [W04-09](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-09-review-a-limited-grant) · [W04-10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-10-trace-a-linked-request) · [W04-14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision) |
| T011 | US2 | 8 | [W05-01](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-01-navigate-a-large-directory) · [W05-02](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-02-change-membership) · [W05-03](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-03-explain-an-action) · [W05-05](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-05-find-a-specific-agent) · [W05-06](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-06-inspect-overlapping-groups) · [W05-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) · [W05-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-08-compare-a-policy-revision) · [W05-09](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-09-explain-a-refused-export) |
| T013 | US2 | 4 | [W05-04](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-04-suspend-selectively) · [W05-10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-10-contain-a-selected-set) · [W05-11](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-11-lift-a-hold-safely) · [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) |
| T016 | US3 | 5 | [W06-01](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · [W06-02](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-02-reject-an-invalid-branch) · [W06-05](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-05-choose-a-distinct-child) · [W06-06](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-06-constrain-the-assignment) · [W06-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) |
| T018 | US3 | 4 | [W06-03](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-03-decide-a-request) · [W06-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) · [W06-09](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-09-use-a-child-grant) · [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) |
| T019 | US3 | 3 | [W06-04](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-04-withdraw-delegated-access) · [W06-10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-10-limit-revocation-to-the-chosen-scope) · [W06-11](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-11-trace-a-blocked-descendant) |

**Return paths** · [Recheck the 2 reused routes](contracts/interactions.md#return-routes) under current permissions before accepting a returned result.

## Implementation strategy

W06.7 and W06.9 return through W12 for review. A pending request confers no authority. W04-14 contributes a request reference to X02 without giving an agent an openPass credential.

**Suggested first increment** · After setup and foundation, finish US1 through T009 and independently demonstrate its checkpoint. Then add one story at a time and repeat the earlier checks. This order leaves the original [release tiers](../../openspec/changes/define-mobile-agent-management/coverage.md) unchanged.

1. Resolve workload and custodian before comparing the complete composition. Create one wallet under the registration reference and leave grants empty.
2. Combine membership restrictions and holds per holder, then walk every ancestor before a child assignment. A pending review defers use to the oversight decision.

Approval of this document covers task scope only. Implementation, product qualification and release each need separate authorization.
