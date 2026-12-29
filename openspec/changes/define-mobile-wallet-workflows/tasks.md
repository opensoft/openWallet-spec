## 1. Map the mobile designs

- [x] 1.1 Match the 54 [source previews](coverage.md) to their destinations and release suggestions. Check each ID against the design inventory.
- [x] 1.2 Define [38 acceptance scenarios](specs/mobile-wallet-workflows/spec.md) with stable identifiers and observable outcomes. Link each preview to at least one scenario and each scenario to a preview.
- [x] 1.3 Map [Wallet W01 Wallet onboarding](design.md#wallet-w01-wallet-onboarding) to 18 original previews and W01-01 through W01-10.
- [x] 1.4 Map [Wallet W02 Identity and authorities](design.md#wallet-w02-identity-and-authorities) to 18 original previews and W02-01 through W02-10.
- [x] 1.5 Map [Wallet W03 Passkey transfer and recovery](design.md#wallet-w03-passkey-transfer-and-recovery) to 18 original previews and W03-01 through W03-10.

## 2. Review each workflow

- [x] 2.1 Record group D design approval for [Wallet W01 Wallet onboarding](design.md#wallet-w01-wallet-onboarding) with [acceptance criteria](specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding). The design covers “Resolve the wallet before creation” and “Resume a returning wallet”.
- [x] 2.2 Record group D design approval for [Wallet W02 Identity and authorities](design.md#wallet-w02-identity-and-authorities) with [acceptance criteria](specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities). The design covers “Review presented evidence” and “Withdraw dependent access”.
- [x] 2.3 Record group D design approval for [Wallet W03 Passkey transfer and recovery](design.md#wallet-w03-passkey-transfer-and-recovery) with [acceptance criteria](specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery). The design covers “Review whether a copy is possible” and “Continue without a recovery device”.

## Formal specification decision

- [x] Reconcile W01–W03 with the [governing requirements and future checks](design.md#review-before-adoption). Trace all 38 scenarios to the [original routes](coverage.md).
- [x] Record Brett’s formal approval for [W01–W03 in the adoption record](../../../requirements/mobile-spec-adoption.md#w01-w03) on 2026-12-28. All 38 scenarios adopted without exclusions. Scope limited to design and specification.

## Speckit handoff

- [x] Prepare the design-only feature draft [026-mobile-wallet-workflows](../../../specs/026-mobile-wallet-workflows/spec.md) for W01–W03 and link all [38 planned checks](../../../specs/026-mobile-wallet-workflows/acceptance.md) to adopted cases. Review the [specification checklist](../../../specs/026-mobile-wallet-workflows/checklists/requirements.md).
- [x] Record Brett’s approval of the [combined handoff](../../../requirements/mobile-speckit-handoff.md#evidence-and-decision) on 2026-12-28 for `026-mobile-wallet-workflows` without exclusions. Approval covers design and specification only.

## 3. Prepare a separate implementation handoff

- [ ] 3.1 Review the [design trade-offs](design.md#risks--trade-offs), the current authority boundary and the release labels. Confirm accessible names, safe cancellation, interrupted responses and loss of authorization in each affected path.
- [ ] 3.2 Before implementation, recheck the approved scope against current dependencies, name the delivery owner and map every selected scenario to its planned evidence. Keep any exclusions visible.
- [ ] 3.3 Obtain product and security review before starting implementation. Keep build, device and release evidence separate from the specification decision.

## Wave two decisions

- [x] Record design approval for [W2-17 Wallet custody and recovery readiness](design.md#w2-17-wallet-custody-and-recovery-readiness) with acceptance criteria [W01-11](specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices), [W02-11](specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope), [W03-11](specs/mobile-wallet-workflows/spec.md#scenario-w03-11-withdraw-a-missing-endpoint).

- [x] Record design approval for [W2-18 Passkey transfer eligibility](design.md#w2-18-passkey-transfer-eligibility) with acceptance criteria [W03-12](specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility), [W03-13](specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer), [W03-14](specs/mobile-wallet-workflows/spec.md#scenario-w03-14-describe-remaining-site-exposure).

- [x] Record design approval for [W2-23 Verified passkey handoff](design.md#w2-23-verified-passkey-handoff) with acceptance criteria [W01-12](specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response), [W03-15](specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference).
