---
description: "Proposed implementation tasks for 026-mobile-wallet-workflows"
---

# Tasks — Set up and recover a wallet

**openWallet · 026-mobile-wallet-workflows · W01–W03 · 10 of 14**

**Task list approved by Brett** · 2026-12-28 · Design and specification only. Every checkbox is future work.

[Combined review](../../requirements/mobile-speckit-tasks.md) · [Specification](spec.md) · [Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md) · [Acceptance](acceptance.md)

## Scope and conventions

**Prerequisites** · Independent starting point. See [dependency evidence](research.md#evidence-and-dependencies) for handling unavailable inputs.

Use the Python 3.12 reference service and a client-independent presentation model. Proposed modules under `src/mobile_wallet/` describe screen states, actions and service adapters. Bind them to disposable issuer, provider and device fixtures. The native client and provider still need separate selection and qualification. Keep the Q7 schemas, corpus, validator and assembly pins unchanged.

Paths in each task are relative to the future code leg. New paths and checks are proposed. Include the named behavioral checks with the change, using disposable inputs and the linked expected outcomes. A missing check, skipped case or unavailable dependency leaves the corresponding evidence open. No verification command below runs during document review.

Each task has a local ID, an optional parallel marker `[P]`, a story label where applicable and a build tier. `[O]` covers new interfaces, security or cross-module decisions. `[S]` covers bounded work under an existing contract. New interfaces and protected data handling in this set require the higher tier. Read a case range inclusively in the [acceptance map](acceptance.md). All conditions in the linked OpenSpec scenario apply.

[R06](../../requirements/mobile-speckit-readiness.md#r06) · Follow the [shared file order](../../requirements/mobile-speckit-readiness.md#file-ownership). Only the declared within-story pairs may overlap. Record each scenario and applicable branch separately with feature, task, revision, expected and observed disposition, and missing evidence. Keep blocked, skipped and unknown outcomes distinct. Use redacted disposable fixtures.

[R05](../../requirements/mobile-speckit-readiness.md#r05) · Use the [forward route table](../../requirements/mobile-speckit-readiness.md#forward-routes). For a later destination, use simulated returns only in isolated exercises. An authoritative result must come from the owning feature and still match the original account, request and scope. Withhold the dependent effect on a missing, late or mismatched result. Keep permitted alternatives available without bypassing mandatory policy.

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Phase 1 — Setup

Establish the [research decisions](research.md#decisions) against the [proposed sequence](plan.md#proposed-delivery-sequence).

- [ ] T001 [O] Expose separate reference inputs for wallet resolution, holder proof, endpoint custody, issuer evidence and optional provider capability. Use distinct disposable endpoint identities and a controllable service clock. — files: `src/mobile_wallet/wallet_workflows/context.py`, `tests/mobile_wallet/wallet_workflows/test_026_setup.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_setup.py`

## Phase 2 — Foundational prerequisites

Complete this phase before any story.

- [ ] T002 [O] Bind every verification and consent to one holder, tenant, enrolled endpoint, purpose and request. Drop superseded callbacks and prove that control of a key cannot substitute for a claim, human presence or continuing authority. — files: `src/mobile_wallet/wallet_workflows/authority.py`, `tests/mobile_wallet/wallet_workflows/test_026_foundation.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_foundation.py`

**Checkpoint** · Disable an unsupported integration independently. Retain working originals, show unresolved site exposure and direct device-bound cases to site enrollment.

## Phase 3 — User Story 1 · Recognize the wallet and prepare a second device (P1)

**Goal** · A holder wants to return to the right wallet and know which credentials can actually be recovered.

**Independent test** · Repeat a prior setup attempt and compare a separate recovery tablet with the initiating phone presented a second time.

[FR-001](contracts/interactions.md#fr-001) · [SC-001](quickstart.md#1-recognize-the-wallet-and-prepare-a-second-device) · 12 primary cases

- [ ] T003 [US1] [O] Implement the Wallet holder record and validate its transitions. Repeat creation after a managed identity return and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#wallet-holder) · [Wallet holder.holder ID](data-model.md#wallet-holder), [Wallet holder.account](data-model.md#wallet-holder), [Wallet holder.tenant](data-model.md#wallet-holder), [Wallet holder.issuer evidence](data-model.md#wallet-holder), [Wallet holder.creation reference](data-model.md#wallet-holder), [Wallet holder.custody status](data-model.md#wallet-holder). — files: `src/mobile_wallet/wallet_workflows/wallet_holder.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_records.py`
- [ ] T004 [US1] [O] Implement the Recovery device record and validate its transitions. Remove the second endpoint during comparison and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#recovery-device) · [Recovery device.endpoint ID](data-model.md#recovery-device), [Recovery device.paired request](data-model.md#recovery-device), [Recovery device.independent proof](data-model.md#recovery-device), [Recovery device.covered credential references](data-model.md#recovery-device), [Recovery device.withdrawal status](data-model.md#recovery-device). — files: `src/mobile_wallet/wallet_workflows/recovery_device.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_records.py`
- [ ] T005 [US1] [O] Implement the Passkey record and validate its transitions. Compare transfer results for bound and eligible credentials and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#passkey) · [Passkey.site](data-model.md#passkey), [Passkey.holder](data-model.md#passkey), [Passkey.account binding](data-model.md#passkey), [Passkey.original eligibility](data-model.md#passkey), [Passkey.source](data-model.md#passkey), [Passkey.destination](data-model.md#passkey), [Passkey.site status](data-model.md#passkey). — files: `src/mobile_wallet/wallet_workflows/passkey.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_records.py`
- [ ] T006 [US1] [O] Implement the Integration check record and validate its transitions. Revisit an account after connection replacement and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#integration-check) · [Integration check.version](data-model.md#integration-check), [Integration check.request ID](data-model.md#integration-check), [Integration check.authenticated connection](data-model.md#integration-check), [Integration check.exact origin](data-model.md#integration-check), [Integration check.optional opaque binding](data-model.md#integration-check), [Integration check.validity](data-model.md#integration-check). — files: `src/mobile_wallet/wallet_workflows/integration_check.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_records.py`
- [ ] T007 [P] [US1] [O] Resolve the managed or personal account and current wallet before creating. Bind proof to the exact phone and reconcile a lost response without creating a second wallet. [FR-001](contracts/interactions.md#fr-001) · W01-01–W01-02, W01-05–W01-07, W01-10. — files: `src/mobile_wallet/wallet_workflows/enrollment.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_rules.py`
- [ ] T008 [P] [US1] [O] Present current phone, recovery device, covered credentials and optional app connection separately. Show incomplete coverage and a clear recovery alternative without implying that a trusted openPass phone has wallet authority. — files: `src/mobile_wallet/wallet_workflows/setup_view.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_view.py`
- [ ] T009 [US1] [O] Require independent verification on both distinct devices for the same request. Recheck eligibility at commit and return coverage for eligible credentials only. [FR-001](contracts/interactions.md#fr-001) · W01-03, W01-08, W01-11. — files: `src/mobile_wallet/wallet_workflows/recovery_enrollment.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_rules.py`
- [ ] T010 [US1] [O] Verify the selected accounts and requested purpose. Bound the integration response to the approved status. A check cannot issue a credential link or start a sign-in. Limit lookup to 60 seconds. Require separate wallet confirmation for a check-only binding, scoped approval for an opaque credential reference and fresh verification for each ceremony. [FR-001](contracts/interactions.md#fr-001) · W01-04, W01-09, W01-12. — files: `src/mobile_wallet/wallet_workflows/app_connection.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_rules.py`
- [ ] T011 [US1] [O] Route a resumed setup to the existing wallet. Compare a repeated phone with an independent tablet and withdraw the tablet while verification is pending. Keep ordinary wallet entry available when integration is absent. — files: `src/mobile_wallet/wallet_workflows/setup_flow.py`, `tests/mobile_wallet/wallet_workflows/test_026_us1_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us1_flow.py`

**Checkpoint** · One resumed creation resolves to one wallet. A single device cannot count as two independent endpoints. Compare [W01-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) and [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices).

## Phase 4 — User Story 2 · Choose what an app can learn or do (P2)

**Goal** · A holder wants to disclose selected information without giving an app continuing authority.

**Independent test** · Compare a request for an optional claim with a request to use key proof as continuing authority.

[FR-002](contracts/interactions.md#fr-002) · [SC-002](quickstart.md#2-choose-what-an-app-can-learn-or-do) · 11 primary cases

- [ ] T012 [US2] [O] Implement the Claim or grant record and validate its transitions. Use an expired issuer response in an app request and check the documented outcome. Bind the following fields to [data-model.md](data-model.md#claim-or-grant) · [Claim or grant.issuer](data-model.md#claim-or-grant), [Claim or grant.subject](data-model.md#claim-or-grant), [Claim or grant.evidence status](data-model.md#claim-or-grant), [Claim or grant.selected claims](data-model.md#claim-or-grant), [Claim or grant.audience](data-model.md#claim-or-grant), [Claim or grant.grant scope](data-model.md#claim-or-grant), [Claim or grant.expiry](data-model.md#claim-or-grant). — files: `src/mobile_wallet/wallet_workflows/claim_or_grant.py`, `tests/mobile_wallet/wallet_workflows/test_026_us2_records.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us2_records.py`
- [ ] T013 [P] [US2] [O] Validate presented evidence against its issuer and requested scope. Project only selected claims to the correct audience and refuse unsupported identity or presence assertions. [FR-002](contracts/interactions.md#fr-002) · W02-01–W02-03, W02-05–W02-08, W02-11. — files: `src/mobile_wallet/wallet_workflows/evidence.py`, `tests/mobile_wallet/wallet_workflows/test_026_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us2_rules.py`
- [ ] T014 [P] [US2] [O] Show issuer, subject, membership evidence, optional claim selection and the requested action side by side. Explain the effects of a single disclosure and a continuing grant independently. — files: `src/mobile_wallet/wallet_workflows/disclosure_view.py`, `tests/mobile_wallet/wallet_workflows/test_026_us2_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us2_view.py`
- [ ] T015 [US2] [O] Derive a narrower grant only when the current source permits it. Withdraw dependent authority without changing independent claims and preserve the disposition for review. [FR-002](contracts/interactions.md#fr-002) · W02-04, W02-09–W02-10. — files: `src/mobile_wallet/wallet_workflows/authority_changes.py`, `tests/mobile_wallet/wallet_workflows/test_026_us2_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us2_rules.py`
- [ ] T016 [US2] [O] Join the app review to consent, withdrawal and a scoped return. Omit an optional claim and try to reuse the same proof for continuing access. Confirm that no continuing grant exists. — files: `src/mobile_wallet/wallet_workflows/disclosure_flow.py`, `tests/mobile_wallet/wallet_workflows/test_026_us2_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us2_flow.py`

**Checkpoint** · A one-time disclosure creates zero continuing grants. The holder can identify every included claim before approval. Compare [W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) and [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope).

## Phase 5 — User Story 3 · Move eligible passkeys without losing a working login (P3)

**Goal** · A holder changing devices wants to keep the source until the destination works.

**Independent test** · Select one device-bound and one eligible credential. Interrupt the eligible transfer and review each site before retiring anything.

[FR-003](contracts/interactions.md#fr-003) · [SC-003](quickstart.md#3-move-eligible-passkeys-without-losing-a-working-login) · 15 primary cases

- [ ] T017 [P] [US3] [O] Check original eligibility and compatible endpoints before holder-approved encrypted exchange. Correlate one outcome per credential, require verified use at the target and a separate decision before source removal. [FR-003](contracts/interactions.md#fr-003) · W03-01–W03-02, W03-05–W03-07, W03-12–W03-13. — files: `src/mobile_wallet/wallet_workflows/exchange.py`, `tests/mobile_wallet/wallet_workflows/test_026_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us3_rules.py`
- [ ] T018 [P] [US3] [O] Display eligibility per site and account, verified target identity, destination sign-in evidence, remaining site exposure and separate removal choices. Explain re-enrollment for bound credentials. — files: `src/mobile_wallet/wallet_workflows/transfer_view.py`, `tests/mobile_wallet/wallet_workflows/test_026_us3_view.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us3_view.py`
- [ ] T019 [US3] [O] Withdraw a lost endpoint and re-evaluate exact recovery coverage. Distinguish independent copies, remaining site registration and local reference retirement. Preserve alternative recovery routes without claiming remote recall. [FR-003](contracts/interactions.md#fr-003) · W03-03–W03-04, W03-08–W03-11, W03-14–W03-15. — files: `src/mobile_wallet/wallet_workflows/endpoint_loss.py`, `tests/mobile_wallet/wallet_workflows/test_026_us3_rules.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us3_rules.py`
- [ ] T020 [US3] [O] Resume a mixed transfer after interruption. Reconcile one eligible item, keep the device-bound item separate and verify no original retires automatically. Return only the approved status to an external caller. — files: `src/mobile_wallet/wallet_workflows/transfer_flow.py`, `tests/mobile_wallet/wallet_workflows/test_026_us3_flow.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/test_026_us3_flow.py`

**Checkpoint** · Every selected credential has a separate outcome. Zero originals retire before verified destination use and an explicit removal choice. Compare [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) and [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer).

## Phase 6 — Polish and cross-cutting concerns

- [ ] T021 [O] Retire device comparisons, one-time disclosure previews and site details on lock or account change. Verify bounded status announcements, accessible return focus and safe cancellation of each provider handoff. — files: `src/mobile_wallet/wallet_workflows/privacy.py`, `src/mobile_wallet/wallet_workflows/presentation.py`, `tests/mobile_wallet/wallet_workflows/test_026_finish.py` — verify: `python3 -m pytest -q tests/mobile_wallet/wallet_workflows/`

Use the [fictional walkthrough](quickstart.md#fictional-walkthrough) for the combined result. Keep client, version, actual observation and blocked cases separate. Record no sensitive values.

## Dependencies and execution order

Follow the phases in order for delivery. The table identifies the minimum story inputs for an isolated exercise. A fixture may supply those inputs during independent validation. Finish all stories before the last phase.

| Story | Inputs after setup | Task range | Parallel example |
| --- | --- | --- | --- |
| US1 · P1 | Foundation only | T003–T011 | After T006, pair T007 with T008. |
| US2 · P2 | US1 | T012–T016 | After T012, pair T013 with T014. |
| US3 · P3 | US1 | T017–T020 | After T016, pair T017 with T018. |

The first behavior change and the isolated view in each pair use the same approved interaction contract. Build the view with simulated responses. Join both before the next step. Keep tasks sharing a file serial, including changes from other features.

## Acceptance coverage

Each case below has one primary behavior task. The story’s integration task checks the observable result through the caller. Model and view work support the same cases.

| Task | Story | Checks | Adopted scenarios |
| --- | --- | ---: | --- |
| T007 | US1 | 6 | [W01-01](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-01-create-or-return) · [W01-02](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-02-register-a-phone) · [W01-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) · [W01-06](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-06-validate-a-managed-identity) · [W01-07](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-07-register-this-exact-phone) · [W01-10](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-10-resume-a-returning-wallet) |
| T009 | US1 | 3 | [W01-03](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-03-set-up-recovery) · [W01-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-08-check-an-independent-recovery-device) · [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) |
| T010 | US1 | 3 | [W01-04](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-04-link-optionally) · [W01-09](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-09-link-one-intended-account) · [W01-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) |
| T013 | US2 | 8 | [W02-01](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-01-accept-a-credential) · [W02-02](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-02-inspect-authority) · [W02-03](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-03-review-an-app-disclosure) · [W02-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-05-review-presented-evidence) · [W02-06](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-06-distinguish-a-membership-card) · [W02-07](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-07-explain-usable-authority) · [W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) · [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) |
| T015 | US2 | 3 | [W02-04](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-04-delegate-and-withdraw) · [W02-09](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-09-delegate-within-the-source-grant) · [W02-10](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-10-withdraw-dependent-access) |
| T017 | US3 | 7 | [W03-01](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-01-share-with-consent) · [W03-02](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-02-move-to-a-new-phone) · [W03-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-05-review-whether-a-copy-is-possible) · [W03-06](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-06-check-the-receiving-endpoint) · [W03-07](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-07-move-without-prematurely-deleting) · [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) |
| T019 | US3 | 8 | [W03-03](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-03-recover-after-loss) · [W03-04](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-04-handle-missing-recovery) · [W03-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-08-prove-recovery-readiness) · [W03-09](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-09-separate-containment-from-site-security) · [W03-10](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-10-continue-without-a-recovery-device) · [W03-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-11-withdraw-a-missing-endpoint) · [W03-14](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-14-describe-remaining-site-exposure) · [W03-15](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference) |

**Return paths** · [Recheck the 1 reused route](contracts/interactions.md#return-routes) under current permissions before accepting a returned result.

## Implementation strategy

W01.13 offers the optional X01.1 connection. A check-only confirmation gives no linking or signing permission. A trusted openPass phone cannot satisfy wallet enrollment.

**Suggested first increment** · After setup and foundation, finish US1 through T011 and independently demonstrate its checkpoint. Then add one story at a time and repeat the earlier checks. This order leaves the original [release tiers](../../openspec/changes/define-mobile-wallet-workflows/coverage.md) unchanged.

1. Resolve the holder and compare independent endpoint proofs before issuing a coverage list. Recheck withdrawal immediately before accepting a recovery decision.
2. Minimize disclosure by audience. Require a distinct grant for continued use. Offer transfer only for covered eligible credentials and confirm destination use per site.

Approval of this document covers task scope only. Implementation, product qualification and release each need separate authorization.
