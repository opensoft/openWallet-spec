---
description: "Proposed implementation tasks for 029-mobile-agent-oversight"
---

# Tasks — Decide and audit agent requests

**openWallet · 029-mobile-agent-oversight · W11–W14 · 13 of 14**

**Task list approved by Brett** · 2026-12-28 · Design and specification only. Every checkbox is future work.

[Combined review](../../requirements/mobile-speckit-tasks.md) · [Specification](spec.md) · [Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md) · [Acceptance](acceptance.md)

## Scope and conventions

**Prerequisites** · [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/tasks.md) · [027-mobile-agent-management](../027-mobile-agent-management/tasks.md) · [028-mobile-agent-protection](../028-mobile-agent-protection/tasks.md). See [dependency evidence](research.md#evidence-and-dependencies) for handling unavailable inputs.

Use the Python 3.12 reference service and a client-independent presentation model. Proposed modules under `src/mobile_wallet/` describe screen states, actions and service adapters. Bind them to disposable issuer, provider and device fixtures. The native client and provider still need separate selection and qualification. Keep the Q7 schemas, corpus, validator and assembly pins unchanged.

Paths in each task are relative to the future code leg. New paths and checks are proposed. Include the named behavioral checks with the change, using disposable inputs and the linked expected outcomes. A missing check, skipped case or unavailable dependency leaves the corresponding evidence open. No verification command below runs during document review.

Each task has a local ID, an optional parallel marker `[P]`, a story label where applicable and a build tier. `[O]` covers new interfaces, security or cross-module decisions. `[S]` covers bounded work under an existing contract. New interfaces and protected data handling in this set require the higher tier. Read a case range inclusively in the [acceptance map](acceptance.md). All conditions in the linked OpenSpec scenario apply.

[R06](../../requirements/mobile-speckit-readiness.md#r06) · Follow the [shared file order](../../requirements/mobile-speckit-readiness.md#file-ownership). Only the declared within-story pairs may overlap. Record each scenario and applicable branch separately with feature, task, revision, expected and observed disposition, and missing evidence. Keep blocked, skipped and unknown outcomes distinct. Use redacted disposable fixtures.

[R05](../../requirements/mobile-speckit-readiness.md#r05) · Use the [forward route table](../../requirements/mobile-speckit-readiness.md#forward-routes). For a later destination, use simulated returns only in isolated exercises. An authoritative result must come from the owning feature and still match the original account, request and scope. Withhold the dependent effect on a missing, late or mismatched result. Keep permitted alternatives available without bypassing mandatory policy.

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Phase 1 — Setup

Establish the [research decisions](research.md#decisions) against the [proposed sequence](plan.md#proposed-delivery-sequence).

- [ ] T001 [O] Resolve active request, distinct holders and keys, reviewer assignment, consumer policy, grant ancestry and provider receipts separately. Supply controllable competing child requests and delayed outcomes. — files: `src/mobile_wallet/agent_oversight/oversight_context.py`, `tests/mobile_wallet/agent_oversight/test_029_setup.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_setup.py`

## Phase 2 — Foundational prerequisites

Complete this phase before any story.

- [ ] T002 [O] Check subject, ancestry, remaining allowance, reviewer eligibility, active terms and holds before each decision and exercise. Return a reason for unavailable evidence without silently extending a grant. — files: `src/mobile_wallet/agent_oversight/live_authority.py`, `tests/mobile_wallet/agent_oversight/test_029_foundation.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_foundation.py`

**Checkpoint** · Leave stale requests undecided and recheck the original operation when delivery is unknown. Continue to show unresolved provider outcomes after a review closes.

## Phase 3 — User Story 1 · Decide one bounded request (P1)

**Goal** · A reviewer wants to know who is asking for what, whose authority applies and how many uses remain.

**Independent test** · Use two children sharing the last parent use. Present a second key for one holder where two people are required.

[FR-001](contracts/interactions.md#fr-001) · [FR-002](contracts/interactions.md#fr-002) · [SC-001](quickstart.md#1-decide-one-bounded-request) · 25 primary cases

- [ ] T003 [US1] [O] Implement the Task request record and validate its transitions. Submit two distinct attempts for the final parent use and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#task-request) · [Task request.request version](data-model.md#task-request), [Task request.acting holder and key](data-model.md#task-request), [Task request.task](data-model.md#task-request), [Task request.action](data-model.md#task-request), [Task request.resource](data-model.md#task-request), [Task request.audience](data-model.md#task-request), [Task request.purpose](data-model.md#task-request), [Task request.ancestry](data-model.md#task-request), [Task request.expiry](data-model.md#task-request), [Task request.shared budget](data-model.md#task-request). — files: `src/mobile_wallet/agent_oversight/task_request.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_records.py`
- [ ] T004 [US1] [O] Implement the Reviewer decision record and validate its transitions. Switch an assigned reviewer before confirmation and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#reviewer-decision) · [Reviewer decision.request version](data-model.md#reviewer-decision), [Reviewer decision.assigned holder](data-model.md#reviewer-decision), [Reviewer decision.eligibility](data-model.md#reviewer-decision), [Reviewer decision.approval term and meaning](data-model.md#reviewer-decision), [Reviewer decision.decision time](data-model.md#reviewer-decision), [Reviewer decision.outcome](data-model.md#reviewer-decision). — files: `src/mobile_wallet/agent_oversight/reviewer_decision.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_records.py`
- [ ] T005 [US1] [O] Implement the Audit event record and validate its transitions. Append a provider outcome after a hold and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#audit-event) · [Audit event.event ID](data-model.md#audit-event), [Audit event.task and operation references](data-model.md#audit-event), [Audit event.holder](data-model.md#audit-event), [Audit event.key](data-model.md#audit-event), [Audit event.grant chain](data-model.md#audit-event), [Audit event.decision](data-model.md#audit-event), [Audit event.observation time](data-model.md#audit-event), [Audit event.outcome](data-model.md#audit-event). — files: `src/mobile_wallet/agent_oversight/audit_event.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_records.py`
- [ ] T006 [P] [US1] [O] Narrow the actual request and resolve its decision before use. Recheck the full chain, active holds and available balance. Reconcile unknown responses without another charge or delivery. Coordinate one atomic debit by the consuming authority under the same operation identity used for delegation and admission. [FR-001](contracts/interactions.md#fr-001) · W11-01–W11-10. — files: `src/mobile_wallet/agent_oversight/task_use.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_rules.py`
- [ ] T007 [P] [US1] [O] Present queue, category, actual requester, chain, exact task and current rule meaning before confirmation. Preserve private alert return and distinguish a pending broker result from a completed operation. — files: `src/mobile_wallet/agent_oversight/approval_view.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_view.py`
- [ ] T008 [US1] [O] Keep triage, queue ownership and grant authority distinct. Reauthenticate notification returns, reject stale decisions and handle a parent stop separately from the selected request. [FR-002](contracts/interactions.md#fr-002) · W12-01–W12-05, W12-07–W12-12. — files: `src/mobile_wallet/agent_oversight/assignment.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_rules.py`
- [ ] T009 [US1] [O] Require independent holders when specified and refuse an unknown required term. Send only the matching X02 review reference and require the corresponding broker receipt before reporting successful use. Bind the reference to the applicable issuer, tenant and earliest effective expiry. Reject an unverified or expired decision. [FR-002](contracts/interactions.md#fr-002) · W12-06, W12-13–W12-15. — files: `src/mobile_wallet/agent_oversight/approval_binding.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_rules.py`
- [ ] T010 [US1] [O] Race two eligible children for a final permitted use, reassign an open confirmation and compare an expired wallet approval with a matching broker receipt. Show no success on missing evidence. — files: `src/mobile_wallet/agent_oversight/approval_flow.py`, `tests/mobile_wallet/agent_oversight/test_029_us1_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us1_flow.py`

**Checkpoint** · A final shared use can be spent once. Two keys held by one holder count as one holder. Compare [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) and [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval).

## Phase 4 — User Story 2 · Review grants without extending them (P2)

**Goal** · A reviewer wants to keep, narrow or revoke individual grants and see what remains outstanding.

**Independent test** · Reassign an open review and submit a mix of current and stale decisions. Compare deadlines and per-grant results.

[FR-003](contracts/interactions.md#fr-003) · [SC-002](quickstart.md#2-review-grants-without-extending-them) · 11 primary cases

- [ ] T011 [US2] [O] Implement the Review cycle record and validate its transitions. Let a grant expire during a mixed review and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#review-cycle) · [Review cycle.scope](data-model.md#review-cycle), [Review cycle.responsible reviewer](data-model.md#review-cycle), [Review cycle.due date](data-model.md#review-cycle), [Review cycle.grant IDs](data-model.md#review-cycle), [Review cycle.individual dispositions](data-model.md#review-cycle), [Review cycle.escalation status](data-model.md#review-cycle). — files: `src/mobile_wallet/agent_oversight/review_cycle.py`, `tests/mobile_wallet/agent_oversight/test_029_us2_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us2_records.py`
- [ ] T012 [P] [US2] [O] Compute due dates independently of expiry. Distinguish unobserved use from inactivity, route reminders and escalations to current recipients and avoid changing permission during scheduling. [FR-003](contracts/interactions.md#fr-003) · W13-01, W13-03, W13-05–W13-06, W13-08–W13-09. — files: `src/mobile_wallet/agent_oversight/review_schedule.py`, `tests/mobile_wallet/agent_oversight/test_029_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us2_rules.py`
- [ ] T013 [P] [US2] [O] Display proposed review dates, scope and individual retain, narrow, withdraw or outstanding decisions. Separate a missed review date from actual expiry and show escalations and reviewer changes. — files: `src/mobile_wallet/agent_oversight/review_cycle_view.py`, `tests/mobile_wallet/agent_oversight/test_029_us2_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us2_view.py`
- [ ] T014 [US2] [O] Recheck the assigned eligible holder and each grant revision at commit. Resolve a disposition once, reject invalidated choices and preserve the per-grant record for later review. [FR-003](contracts/interactions.md#fr-003) · W13-02, W13-04, W13-07, W13-10–W13-11. — files: `src/mobile_wallet/agent_oversight/dispositions.py`, `tests/mobile_wallet/agent_oversight/test_029_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us2_rules.py`
- [ ] T015 [US2] [O] Bind a mixed batch to the current reviewer. Reassign one grant and let another expire during confirmation. Keep valid results, identify outstanding work and verify no grant received an extension. — files: `src/mobile_wallet/agent_oversight/review_flow.py`, `tests/mobile_wallet/agent_oversight/test_029_us2_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us2_flow.py`

**Checkpoint** · Every reviewed grant has an identifiable disposition or outstanding status. Reassignment extends zero grants. Compare [W13-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) and [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide).

## Phase 5 — User Story 3 · Reconstruct a task after an incident (P3)

**Goal** · An auditor needs to distinguish what was allowed, what was denied and what is still unknown.

**Independent test** · Follow one permitted read and two refused exports. Introduce a hold after admission but before the original response.

[FR-004](contracts/interactions.md#fr-004) · [SC-003](quickstart.md#3-reconstruct-a-task-after-an-incident) · 10 primary cases

- [ ] T016 [P] [US3] [O] Correlate original admission, acting key and holder, grant ancestors, reviewer decisions and allowed result. Keep historic outcomes immutable and later holds and unconfirmed provider actions independent. [FR-004](contracts/interactions.md#fr-004) · W14-01, W14-04–W14-07, W14-10. — files: `src/mobile_wallet/agent_oversight/audit_trace.py`, `tests/mobile_wallet/agent_oversight/test_029_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us3_rules.py`
- [ ] T017 [P] [US3] [O] Present task chronology, acting holder and key, provenance, decision, permitted aggregate output and unknown delivery distinctly. Keep denial and later incident actions visible without exposing raw records. — files: `src/mobile_wallet/agent_oversight/audit_view.py`, `tests/mobile_wallet/agent_oversight/test_029_us3_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us3_view.py`
- [ ] T018 [US3] [O] Resolve the original alert and restrict response actions to reviewed targets. Append findings, closure and follow-up with separate dates and retain unknown exposure for review. [FR-004](contracts/interactions.md#fr-004) · W14-02–W14-03, W14-08–W14-09. — files: `src/mobile_wallet/agent_oversight/investigation.py`, `tests/mobile_wallet/agent_oversight/test_029_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us3_rules.py`
- [ ] T019 [US3] [O] Reconstruct a read followed by two blocked exports and a subsequent hold. Preserve original admission and bounded completion when sign-out remains unknown. Closing the investigation cannot resolve the external session. — files: `src/mobile_wallet/agent_oversight/audit_flow.py`, `tests/mobile_wallet/agent_oversight/test_029_us3_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/test_029_us3_flow.py`

**Checkpoint** · Each permitted action traces to its acting key and grant chain. The bounded result contains zero reusable credentials or raw records. Compare [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) and [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes).

## Phase 6 — Polish and cross-cutting concerns

- [ ] T020 [O] Constrain historic evidence to the authorized reviewer, redact public alerts and preserve distinct timestamps for admission, result and containment. Verify navigation and readable outcomes after a mid-review hold. — files: `src/mobile_wallet/agent_oversight/evidence_access.py`, `src/mobile_wallet/agent_oversight/privacy.py`, `tests/mobile_wallet/agent_oversight/test_029_finish.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_oversight/`

Use the [fictional walkthrough](quickstart.md#fictional-walkthrough) for the combined result. Keep client, version, actual observation and blocked cases separate. Record no sensitive values.

## Dependencies and execution order

Follow the phases in order for delivery. The table identifies the minimum story inputs for an isolated exercise. A fixture may supply those inputs during independent validation. Finish all stories before the last phase.

| Story | Inputs after setup | Task range | Parallel example |
| --- | --- | --- | --- |
| US1 · P1 | Foundation only | T003–T010 | After T005, pair T006 with T007. |
| US2 · P2 | US1 | T011–T015 | After T011, pair T012 with T013. |
| US3 · P3 | US1 | T016–T019 | After T015, pair T016 with T017. |

The first behavior change and the isolated view in each pair use the same approved interaction contract. Build the view with simulated responses. Join both before the next step. Keep tasks sharing a file serial, including changes from other features.

## Acceptance coverage

Each case below has one primary behavior task. The story’s integration task checks the observable result through the caller. Model and view work support the same cases.

| Task | Story | Checks | Adopted scenarios |
| --- | --- | ---: | --- |
| T006 | US1 | 10 | [W11-01](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-01-assess-a-request) · [W11-02](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-02-exercise-a-grant) · [W11-03](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-03-end-access) · [W11-04](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-04-verify-the-actual-requester) · [W11-05](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-05-narrow-the-proposed-scope) · [W11-06](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-06-decide-one-read) · [W11-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-07-explain-an-attempted-action) · [W11-08](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-08-end-current-access) · [W11-09](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-09-start-a-fresh-task) · [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) |
| T008 | US1 | 11 | [W12-01](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [W12-02](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-02-review-risk-and-chain) · [W12-03](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-03-decide-once) · [W12-04](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-04-respond-from-a-notification) · [W12-05](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) · [W12-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-07-separate-assignment-from-authority) · [W12-08](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-08-record-a-deliberate-decision) · [W12-09](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-09-resolve-an-older-request) · [W12-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-10-open-a-private-alert) · [W12-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-11-stop-a-parent-separately) · [W12-12](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-12-create-a-category) |
| T009 | US1 | 4 | [W12-06](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-06-review-a-high-risk-sign-in) · [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · [W12-14](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [W12-15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) |
| T012 | US2 | 6 | [W13-01](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-01-plan-a-review) · [W13-03](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-03-escalate-overdue-work) · [W13-05](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-05-preview-future-review-dates) · [W13-06](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-06-explain-unused-access) · [W13-08](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-08-handle-a-missed-deadline) · [W13-09](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-09-escalate-before-the-due-date) |
| T014 | US2 | 5 | [W13-02](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-02-confirm-decisions) · [W13-04](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-04-inspect-review-history) · [W13-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) · [W13-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-10-read-the-review-record) · [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) |
| T016 | US3 | 6 | [W14-01](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-01-trace-a-delegated-task) · [W14-04](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-04-reconstruct-one-task-run) · [W14-05](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-05-follow-grant-provenance) · [W14-06](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-06-find-a-historic-event) · [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) · [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) |
| T018 | US3 | 4 | [W14-02](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-02-investigate-an-alert) · [W14-03](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-03-record-a-response) · [W14-08](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-08-review-the-response-scope) · [W14-09](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-09-record-findings-and-close-the-review) |

**Return paths** · [Recheck the 3 reused routes](contracts/interactions.md#return-routes) under current permissions before accepting a returned result.

## Implementation strategy

W12.9 opens X02.3. The wallet asks for a decision from openPass and requires its matching receipt before reporting broker success. The wallet cannot choose a stored password for the agent.

**Suggested first increment** · After setup and foundation, finish US1 through T010 and independently demonstrate its checkpoint. Then add one story at a time and repeat the earlier checks. This order leaves the original [release tiers](../../openspec/changes/define-mobile-agent-oversight/coverage.md) unchanged.

1. Resolve reviewer assignment, live terms and holder separation before accepting the request version. Revalidate the grant chain and account for a shared allowance once at admission.
2. Correlate the receipt with that admission and append later holds and responses. Calculate review due dates independently from the expiry of each grant.

Approval of this document covers task scope only. Implementation, product qualification and release each need separate authorization.
