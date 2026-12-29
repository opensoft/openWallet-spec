# 026 · Set up and recover a wallet

**openWallet · 10 of 14 · Readiness design approved by Brett · 2026-12-28**

[Combined decision](../../requirements/mobile-speckit-readiness.md) · [Specification](spec.md) · [Plan](plan.md) · [Tasks](tasks.md) · [Acceptance](acceptance.md) · [Review checklist](checklists/readiness.md)

**Assessment** · Independent wallet start. The first story has a self-contained design boundary. Implementation remains deferred.

**Before integration** · The reference service is suitable for describing offline interactions only. The mobile package boundary, native client and provider are separate decisions. A missing lookup fixture cannot establish a verified negative match.

**Approved decisions** · [R01](../../requirements/mobile-speckit-readiness.md#r01) · [R03](../../requirements/mobile-speckit-readiness.md#r03) · [R05](../../requirements/mobile-speckit-readiness.md#r05) · [R06](../../requirements/mobile-speckit-readiness.md#r06) · [R07](../../requirements/mobile-speckit-readiness.md#r07)

**Approved clarifications** · [A01](../../requirements/mobile-speckit-convergence.md#a01)

**Original preview tiers** · 34 MVP · 16 Beta · 4 Future

## First bounded scope

Begin with one wallet creation reference and two distinct disposable endpoints. Compare a resumed creation, a missing endpoint and a device-bound credential. Keep openPass linking optional.

Start with T001 and T002, then T003–T011 for US1. Keep T021 as the cross-cutting check after the stories. Use the approved task paths and require a reviewed change for any further revision. The first scope does not promote later tiers.

## Evidence from predecessors

No predecessor feature. The reference exercise assumes a verified holder and disposable service, issuer and endpoint fixtures. Platform availability remains open.

Use independent decisions for identity disclosure, delegation, account confirmation, credential linking and platform authentication. Verify the destination before any retirement choice. Private keys stay with openWallet.

**If a dependency fails** · Disable an unsupported integration independently. Retain working originals, show unresolved site exposure and direct device-bound cases to site enrollment.

**Later destinations** · W01.13 → X01.1 (013). Use the [return rules](../../requirements/mobile-speckit-readiness.md#forward-routes) before treating a result as authoritative.

## Story checkpoints

The two examples per story identify the independent check. The full [acceptance map](tasks.md#acceptance-coverage) remains binding. Only the named pairs have disjoint file scopes within their own story. Each pair waits for its documented predecessor and rejoins before integration.

### US1 · Recognize the wallet and prepare a second device

P1 · T003–T011 · 12 primary cases · [FR-001](contracts/interactions.md#fr-001)

**Independent check** · Repeat a prior setup attempt and compare a separate recovery tablet with the initiating phone presented a second time. [W01-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) → T007 · [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) → T009

**SC-001** · One resumed creation resolves to one wallet. A single device cannot count as two independent endpoints.

**Order** · After T006, T007 and T008 may proceed together. Finish with T011.

### US2 · Choose what an app can learn or do

P2 · T012–T016 · 11 primary cases · [FR-002](contracts/interactions.md#fr-002)

**Independent check** · Compare a request for an optional claim with a request to use key proof as continuing authority. [W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) → T013 · [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) → T013

**SC-002** · A one-time disclosure creates zero continuing grants. The holder can identify every included claim before approval.

**Order** · After T012, T013 and T014 may proceed together. Finish with T016.

### US3 · Move eligible passkeys without losing a working login

P3 · T017–T020 · 15 primary cases · [FR-003](contracts/interactions.md#fr-003)

**Independent check** · Select one device-bound and one eligible credential. Interrupt the eligible transfer and review each site before retiring anything. [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) → T017 · [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) → T017

**SC-003** · Every selected credential has a separate outcome. Zero originals retire before verified destination use and an explicit removal choice.

**Order** · After T016, T017 and T018 may proceed together. Finish with T020.

## Evidence boundary

Record wallet and endpoint aliases, coverage by credential, exact disclosure purpose, expiry and transfer disposition. Never retain private keys, full claims or recovery material. Preserve the original where destination evidence is missing.

The [quickstart](quickstart.md) defines the planned walkthrough. Associate future results with the exact revision, scenario, supported client, expected and observed disposition, and any missing evidence. Separate synthetic checks from platform and physical evidence. A pending reply remains unknown until the original owner resolves it.

### Reference boundary

Keep private fixtures and the mobile presentation model independent of an installed native client. [R03](../../requirements/mobile-speckit-readiness.md#r03) defines the source-only namespace `src.mobile_wallet` and unique test-module names for both feature and full-suite collection.

## File review

Compared with the local openWallet code reference `6fb72ed4c820`. Present means a path exists in that snapshot. Proposed means it is absent there. Neither establishes behavior.

**22 source paths** · 0 present · 22 proposed · 0 shared across features. **14 planned test files** · 4 used by several tasks. No listed test path exists in this reference.

The final selector covers the planned filenames on paper. Preserve the individual checks and separate build requirements. No command was run against product code.

| Code-relative source | Reference | Tasks | Feature order |
| --- | --- | --- | --- |
| `src/mobile_wallet/wallet_workflows/context.py` | Proposed | T001 | 026 |
| `src/mobile_wallet/wallet_workflows/authority.py` | Proposed | T002 | 026 |
| `src/mobile_wallet/wallet_workflows/wallet_holder.py` | Proposed | T003 | 026 |
| `src/mobile_wallet/wallet_workflows/recovery_device.py` | Proposed | T004 | 026 |
| `src/mobile_wallet/wallet_workflows/passkey.py` | Proposed | T005 | 026 |
| `src/mobile_wallet/wallet_workflows/integration_check.py` | Proposed | T006 | 026 |
| `src/mobile_wallet/wallet_workflows/enrollment.py` | Proposed | T007 | 026 |
| `src/mobile_wallet/wallet_workflows/setup_view.py` | Proposed | T008 | 026 |
| `src/mobile_wallet/wallet_workflows/recovery_enrollment.py` | Proposed | T009 | 026 |
| `src/mobile_wallet/wallet_workflows/app_connection.py` | Proposed | T010 | 026 |
| `src/mobile_wallet/wallet_workflows/setup_flow.py` | Proposed | T011 | 026 |
| `src/mobile_wallet/wallet_workflows/claim_or_grant.py` | Proposed | T012 | 026 |
| `src/mobile_wallet/wallet_workflows/evidence.py` | Proposed | T013 | 026 |
| `src/mobile_wallet/wallet_workflows/disclosure_view.py` | Proposed | T014 | 026 |
| `src/mobile_wallet/wallet_workflows/authority_changes.py` | Proposed | T015 | 026 |
| `src/mobile_wallet/wallet_workflows/disclosure_flow.py` | Proposed | T016 | 026 |
| `src/mobile_wallet/wallet_workflows/exchange.py` | Proposed | T017 | 026 |
| `src/mobile_wallet/wallet_workflows/transfer_view.py` | Proposed | T018 | 026 |
| `src/mobile_wallet/wallet_workflows/endpoint_loss.py` | Proposed | T019 | 026 |
| `src/mobile_wallet/wallet_workflows/transfer_flow.py` | Proposed | T020 | 026 |
| `src/mobile_wallet/wallet_workflows/privacy.py` | Proposed | T021 | 026 |
| `src/mobile_wallet/wallet_workflows/presentation.py` | Proposed | T021 | 026 |

### Planned test ownership

| Approved R03 test path | Tasks | Primary cases |
| --- | --- | --- |
| `tests/mobile_wallet/wallet_workflows/test_026_setup.py` | T001 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_foundation.py` | T002 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us1_records.py` | T003, T004, T005, T006 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us1_rules.py` | T007, T009, T010 | 12 |
| `tests/mobile_wallet/wallet_workflows/test_026_us1_view.py` | T008 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us1_flow.py` | T011 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us2_records.py` | T012 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us2_rules.py` | T013, T015 | 11 |
| `tests/mobile_wallet/wallet_workflows/test_026_us2_view.py` | T014 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us2_flow.py` | T016 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us3_rules.py` | T017, T019 | 15 |
| `tests/mobile_wallet/wallet_workflows/test_026_us3_view.py` | T018 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_us3_flow.py` | T020 | 0 |
| `tests/mobile_wallet/wallet_workflows/test_026_finish.py` | T021 | 0 |

A zero identifies supporting work such as a record, view or integration check. It does not waive the linked story outcome. The primary case column counts scenario assignments, not completed tests.
