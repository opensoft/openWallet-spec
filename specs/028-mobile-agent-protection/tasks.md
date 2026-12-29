---
description: "Proposed implementation tasks for 028-mobile-agent-protection"
---

# Tasks — Protect and contain agents

**openWallet · 028-mobile-agent-protection · W07–W10 · 12 of 14**

**Task list approved by Brett** · 2026-12-28 · Design and specification only. Every checkbox is future work.

[Combined review](../../requirements/mobile-speckit-tasks.md) · [Specification](spec.md) · [Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md) · [Acceptance](acceptance.md)

## Scope and conventions

**Prerequisites** · [027-mobile-agent-management](../027-mobile-agent-management/tasks.md). See [dependency evidence](research.md#evidence-and-dependencies) for handling unavailable inputs.

Use the Python 3.12 reference service and a client-independent presentation model. Proposed modules under `src/mobile_wallet/` describe screen states, actions and service adapters. Bind them to disposable issuer, provider and device fixtures. The native client and provider still need separate selection and qualification. Keep the Q7 schemas, corpus, validator and assembly pins unchanged.

Paths in each task are relative to the future code leg. New paths and checks are proposed. Include the named behavioral checks with the change, using disposable inputs and the linked expected outcomes. A missing check, skipped case or unavailable dependency leaves the corresponding evidence open. No verification command below runs during document review.

Each task has a local ID, an optional parallel marker `[P]`, a story label where applicable and a build tier. `[O]` covers new interfaces, security or cross-module decisions. `[S]` covers bounded work under an existing contract. New interfaces and protected data handling in this set require the higher tier. Read a case range inclusively in the [acceptance map](acceptance.md). All conditions in the linked OpenSpec scenario apply.

[R06](../../requirements/mobile-speckit-readiness.md#r06) · Follow the [shared file order](../../requirements/mobile-speckit-readiness.md#file-ownership). Only the declared within-story pairs may overlap. Record each scenario and applicable branch separately with feature, task, revision, expected and observed disposition, and missing evidence. Keep blocked, skipped and unknown outcomes distinct. Use redacted disposable fixtures.

[R05](../../requirements/mobile-speckit-readiness.md#r05) · Use the [forward route table](../../requirements/mobile-speckit-readiness.md#forward-routes). For a later destination, use simulated returns only in isolated exercises. An authoritative result must come from the owning feature and still match the original account, request and scope. Withhold the dependent effect on a missing, late or mismatched result. Keep permitted alternatives available without bypassing mandatory policy.

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Phase 1 — Setup

Establish the [research decisions](research.md#decisions) against the [proposed sequence](plan.md#proposed-delivery-sequence).

- [ ] T001 [O] Connect the visible agent set, dependency graph, live approval vocabulary, custody service and provider outcomes as independent inputs. Supply a switch receipt and delayed sign-out fixtures. — files: `src/mobile_wallet/agent_protection/protection_context.py`, `tests/mobile_wallet/agent_protection/test_028_setup.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_setup.py`

## Phase 2 — Foundational prerequisites

Complete this phase before any story.

- [ ] T002 [O] Check the exact subject, authorized branch, policy revision, active signer and holder state before action. Keep local suspension, provider outcome and retirement separately attributable when confirmations arrive out of order. — files: `src/mobile_wallet/agent_protection/decision_scope.py`, `tests/mobile_wallet/agent_protection/test_028_foundation.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_foundation.py`

**Checkpoint** · Keep the previous policy if activation fails. Never switch back to a compromised key or lift a local hold just because a provider is unavailable.

## Phase 3 — User Story 1 · Contain the affected branch (P1)

**Goal** · An incident responder wants to isolate a compromised agent and see what still needs attention.

**Independent test** · Use a branch with two children and incomplete provider evidence. Verify what the portfolio counts and which wallets can be restored.

[FR-001](contracts/interactions.md#fr-001) · [FR-004](contracts/interactions.md#fr-004) · [SC-001](quickstart.md#1-contain-the-affected-branch) · 23 primary cases

- [ ] T003 [US1] [O] Implement the Risk review record and validate its transitions. Recount a holder represented by several findings and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#risk-review) · [Risk review.scope](data-model.md#risk-review), [Risk review.holder set](data-model.md#risk-review), [Risk review.distinct count](data-model.md#risk-review), [Risk review.finding reasons](data-model.md#risk-review), [Risk review.last activity evidence](data-model.md#risk-review), [Risk review.gaps](data-model.md#risk-review). — files: `src/mobile_wallet/agent_protection/risk_review.py`, `tests/mobile_wallet/agent_protection/test_028_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us1_records.py`
- [ ] T004 [US1] [O] Implement the Incident record and validate its transitions. Restore one affected agent while a provider result is missing and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#incident) · [Incident.branch root](data-model.md#incident), [Incident.affected grants](data-model.md#incident), [Incident.local hold](data-model.md#incident), [Incident.external sessions](data-model.md#incident), [Incident.retirements](data-model.md#incident), [Incident.restoration decisions](data-model.md#incident). — files: `src/mobile_wallet/agent_protection/incident.py`, `tests/mobile_wallet/agent_protection/test_028_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us1_records.py`
- [ ] T005 [P] [US1] [O] Count each visible holder once and keep distinct reasons and unresolved activity. Require evidence before recommending inactivity or excess access decisions and reconcile completed reviews against current scope. [FR-001](contracts/interactions.md#fr-001) · W07-01–W07-12. — files: `src/mobile_wallet/agent_protection/portfolio.py`, `tests/mobile_wallet/agent_protection/test_028_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us1_rules.py`
- [ ] T006 [P] [US1] [O] Show distinct impacted holders, excess authority, gaps in activity evidence, affected branches and per-system containment results. Offer a status check or escalation when sign-out is uncertain. — files: `src/mobile_wallet/agent_protection/incident_view.py`, `tests/mobile_wallet/agent_protection/test_028_us1_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us1_view.py`
- [ ] T007 [US1] [O] Hold the named branch before external cleanup. Revoke dependent grants, track each provider and affected credential independently, and keep unknown replies actionable without equating suspension with sign-out. [FR-004](contracts/interactions.md#fr-004) · W10-01–W10-02, W10-05–W10-07, W10-11. — files: `src/mobile_wallet/agent_protection/containment.py`, `tests/mobile_wallet/agent_protection/test_028_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us1_rules.py`
- [ ] T008 [US1] [O] Require complete current evidence for the selected holder, retain the original incident and return a distinct restoration decision without clearing dependent agents. [FR-004](contracts/interactions.md#fr-004) · W10-03–W10-04, W10-08–W10-10. — files: `src/mobile_wallet/agent_protection/restoration.py`, `tests/mobile_wallet/agent_protection/test_028_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us1_rules.py`
- [ ] T009 [US1] [O] Route a selected risk through investigation, containment and one restoration review. Time out one provider and clear the parent independently. The sibling remains unaffected and no child resumes automatically. — files: `src/mobile_wallet/agent_protection/incident_flow.py`, `tests/mobile_wallet/agent_protection/test_028_us1_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us1_flow.py`

**Checkpoint** · There is one risk count per visible agent. No descendant resumes automatically after a parent is cleared. Compare [W07-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) and [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch).

## Phase 4 — User Story 2 · Preview a policy before enforcing it (P2)

**Goal** · A policy owner wants to see which agents a rule would affect before changing their access.

**Independent test** · Run a monitor-only comparison and then remove one required approval term before activation.

[FR-002](contracts/interactions.md#fr-002) · [SC-002](quickstart.md#2-preview-a-policy-before-enforcing-it) · 12 primary cases

- [ ] T010 [US2] [O] Implement the Policy version record and validate its transitions. Remove a required term after preview and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#policy-version) · [Policy version.policy ID](data-model.md#policy-version), [Policy version.draft revision](data-model.md#policy-version), [Policy version.consumer binding](data-model.md#policy-version), [Policy version.term meaning](data-model.md#policy-version), [Policy version.preview set](data-model.md#policy-version), [Policy version.mode](data-model.md#policy-version). — files: `src/mobile_wallet/agent_protection/policy_version.py`, `tests/mobile_wallet/agent_protection/test_028_us2_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us2_records.py`
- [ ] T011 [P] [US2] [O] Evaluate drafts against the current branch set and single consuming-system vocabulary. Separate automatic actions from recommendations and guarantee that monitoring changes no grants. [FR-002](contracts/interactions.md#fr-002) · W08-01–W08-03, W08-05–W08-09. — files: `src/mobile_wallet/agent_protection/policy_preview.py`, `tests/mobile_wallet/agent_protection/test_028_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us2_rules.py`
- [ ] T012 [P] [US2] [O] Expose measurable triggers, affected holders, proposed changes, consumer vocabulary version and plain-language meanings. Distinguish monitoring from enforcement and route review requests without deciding for a reviewer. — files: `src/mobile_wallet/agent_protection/policy_view.py`, `tests/mobile_wallet/agent_protection/test_028_us2_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us2_view.py`
- [ ] T013 [US2] [O] Recheck editor authority, reviewed binding and target scope at activation. Refuse unsupported or withdrawn terms and resolve the exact activation receipt before retry. [FR-002](contracts/interactions.md#fr-002) · W08-04, W08-10–W08-12. — files: `src/mobile_wallet/agent_protection/policy_activation.py`, `tests/mobile_wallet/agent_protection/test_028_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us2_rules.py`
- [ ] T014 [US2] [O] Run a monitor-only comparison, change a required term and attempt activation. Reject the stale preview, preserve the current policy and reconcile an uncertain activation against its original version. — files: `src/mobile_wallet/agent_protection/policy_flow.py`, `tests/mobile_wallet/agent_protection/test_028_us2_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us2_flow.py`

**Checkpoint** · Monitoring performs zero enforcement actions. Only a still-current reviewed version can be activated. Compare [W08-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) and [W08-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing).

## Phase 5 — User Story 3 · Replace a credential without switching twice (P3)

**Goal** · A custodian needs to distinguish a usable replacement from a retired original.

**Independent test** · Compare a failed verification before the switch with uncertain rejection of the old version afterward.

[FR-003](contracts/interactions.md#fr-003) · [SC-003](quickstart.md#3-replace-a-credential-without-switching-twice) · 13 primary cases

- [ ] T015 [US3] [O] Implement the Credential change record and validate its transitions. Lose the retirement receipt after cutover and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#credential-change) · [Credential change.agent](data-model.md#credential-change), [Credential change.old key reference](data-model.md#credential-change), [Credential change.new signer](data-model.md#credential-change), [Credential change.custody approval](data-model.md#credential-change), [Credential change.proof](data-model.md#credential-change), [Credential change.switch receipt](data-model.md#credential-change), [Credential change.retirement result](data-model.md#credential-change). — files: `src/mobile_wallet/agent_protection/credential_change.py`, `tests/mobile_wallet/agent_protection/test_028_us3_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us3_records.py`
- [ ] T016 [P] [US3] [O] Determine rotation eligibility, bind the replacement signer to its intended custodian and obtain separate approval where required. Verify the new credential before a single switch. [FR-003](contracts/interactions.md#fr-003) · W09-01–W09-02, W09-05–W09-08. — files: `src/mobile_wallet/agent_protection/replacement.py`, `tests/mobile_wallet/agent_protection/test_028_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us3_rules.py`
- [ ] T017 [P] [US3] [O] Show the affected key version, proposed replacement signer, separate custody proof, switch receipt and old-key rejection status. Identify which outstanding step can be retried safely. — files: `src/mobile_wallet/agent_protection/rotation_view.py`, `tests/mobile_wallet/agent_protection/test_028_us3_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us3_view.py`
- [ ] T018 [US3] [O] Distinguish failed verification, completed cutover and confirmed old-key rejection. Resolve the original version on delayed replies and distinguish routine key retirement from a holder compromise. [FR-003](contracts/interactions.md#fr-003) · W09-03–W09-04, W09-09–W09-13. — files: `src/mobile_wallet/agent_protection/retirement.py`, `tests/mobile_wallet/agent_protection/test_028_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us3_rules.py`
- [ ] T019 [US3] [O] Compare a pre-switch proof failure with a missing retirement reply after cutover. Preserve one switch and reconcile only retirement. Keep compromised branches held pending an individual decision. — files: `src/mobile_wallet/agent_protection/rotation_flow.py`, `tests/mobile_wallet/agent_protection/test_028_us3_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/test_028_us3_flow.py`

**Checkpoint** · An interrupted retirement causes zero repeat switches. A replacement is never counted as proof of old-key rejection. Compare [W09-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) and [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice).

## Phase 6 — Polish and cross-cutting concerns

- [ ] T020 [O] Join the original incident, dependent revocations, replacement and restoration review by authorized identifiers. Exercise late provider evidence and accessible status updates without exposing credential material or silently clearing an unresolved hold. — files: `src/mobile_wallet/agent_protection/protection_history.py`, `src/mobile_wallet/agent_protection/privacy.py`, `tests/mobile_wallet/agent_protection/test_028_finish.py` — verify: `python3 -m pytest -q tests/mobile_wallet/agent_protection/`

Use the [fictional walkthrough](quickstart.md#fictional-walkthrough) for the combined result. Keep client, version, actual observation and blocked cases separate. Record no sensitive values.

## Dependencies and execution order

Follow the phases in order for delivery. The table identifies the minimum story inputs for an isolated exercise. A fixture may supply those inputs during independent validation. Finish all stories before the last phase.

| Story | Inputs after setup | Task range | Parallel example |
| --- | --- | --- | --- |
| US1 · P1 | Foundation only | T003–T009 | After T004, pair T005 with T006. |
| US2 · P2 | Foundation only | T010–T014 | After T010, pair T011 with T012. |
| US3 · P3 | US1 | T015–T019 | After T015, pair T016 with T017. |

The first behavior change and the isolated view in each pair use the same approved interaction contract. Build the view with simulated responses. Join both before the next step. Keep tasks sharing a file serial, including changes from other features.

## Acceptance coverage

Each case below has one primary behavior task. The story’s integration task checks the observable result through the caller. Model and view work support the same cases.

| Task | Story | Checks | Adopted scenarios |
| --- | --- | ---: | --- |
| T005 | US1 | 12 | [W07-01](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-01-prioritize-agents) · [W07-02](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-02-review-excess-or-inactivity) · [W07-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-03-route-to-response) · [W07-04](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-04-record-outcomes) · [W07-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) · [W07-06](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-06-inspect-the-right-wallet) · [W07-07](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-07-narrow-an-unused-permission) · [W07-08](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-08-review-inactivity-with-missing-records) · [W07-09](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-09-follow-an-expiry-warning) · [W07-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-10-investigate-before-containment) · [W07-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-11-reconcile-completed-reviews) · [W07-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) |
| T007 | US1 | 6 | [W10-01](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-01-contain-a-branch) · [W10-02](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-02-revoke-and-rotate) · [W10-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-05-contain-the-named-branch) · [W10-06](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-06-follow-outstanding-sign-out) · [W10-07](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-07-replace-affected-credentials) · [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) |
| T008 | US1 | 5 | [W10-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-03-restore-one-agent) · [W10-04](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-04-preserve-the-record) · [W10-08](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-08-gate-recovery-on-evidence) · [W10-09](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-09-restore-only-the-selected-agent) · [W10-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-10-retain-the-incident-record) |
| T011 | US2 | 8 | [W08-01](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · [W08-02](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [W08-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) · [W08-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-05-draft-measurable-triggers) · [W08-06](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-06-separate-automatic-actions) · [W08-07](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-07-preview-affected-branches) · [W08-08](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) · [W08-09](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-09-observe-without-acting) |
| T013 | US2 | 4 | [W08-04](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-04-enable-enforcement) · [W08-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-10-confirm-the-exact-version) · [W08-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-11-reconcile-activation) · [W08-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) |
| T016 | US3 | 6 | [W09-01](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-01-plan-rotation) · [W09-02](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-02-rotate-deliberately) · [W09-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-05-identify-the-credential-due) · [W09-06](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-06-determine-rotation-eligibility) · [W09-07](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-07-bind-the-replacement-signer) · [W09-08](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-08-request-separate-custody-approval) |
| T018 | US3 | 7 | [W09-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-03-contain-failed-rotation) · [W09-04](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-04-inspect-evidence) · [W09-09](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-09-prove-completion) · [W09-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) · [W09-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-11-escalate-a-blocked-credential) · [W09-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-12-audit-a-retry) · [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) |

**Return paths** · [Recheck the 6 reused routes](contracts/interactions.md#return-routes) under current permissions before accepting a returned result.

## Implementation strategy

W08.10 can request a W13 review. It cannot record a decision for that reviewer. W14 later displays individual results without conflating suspension with provider sign-out.

**Suggested first increment** · After setup and foundation, finish US1 through T009 and independently demonstrate its checkpoint. Then add one story at a time and repeat the earlier checks. This order leaves the original [release tiers](../../openspec/changes/define-mobile-agent-protection/coverage.md) unchanged.

1. Preview the current target set and consumer terms first. Keep monitoring without effects and require the identical reviewed binding for enforcement.
2. Record replacement proof before switching. For incidents, contain the branch first, then reconcile each provider and old-key receipt before separate restoration decisions.

Approval of this document covers task scope only. Implementation, product qualification and release each need separate authorization.
