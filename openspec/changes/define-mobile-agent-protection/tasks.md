## 1. Map the mobile designs

- [x] 1.1 Match the 67 [source previews](coverage.md) to their destinations and release suggestions. Check each ID against the design inventory.
- [x] 1.2 Define [48 acceptance scenarios](specs/mobile-agent-protection/spec.md) with stable identifiers and observable outcomes. Link each preview to at least one scenario and each scenario to a preview.
- [x] 1.3 Map [Wallet W07 Agent security](design.md#wallet-w07-agent-security) to 16 original previews and W07-01 through W07-11.
- [x] 1.4 Map [Wallet W08 Security policies](design.md#wallet-w08-security-policies) to 18 original previews and W08-01 through W08-11.
- [x] 1.5 Map [Wallet W09 Credential rotation](design.md#wallet-w09-credential-rotation) to 16 original previews and W09-01 through W09-12.
- [x] 1.6 Map [Wallet W10 Compromised agent](design.md#wallet-w10-compromised-agent) to 17 original previews and W10-01 through W10-10.

## 2. Review each workflow

- [x] 2.1 Record group E design approval for [Wallet W07 Agent security](design.md#wallet-w07-agent-security) with [acceptance criteria](specs/mobile-agent-protection/spec.md#requirement-w07-agent-security). The design covers “Reconcile risk counts” and “Reconcile completed reviews”.
- [x] 2.2 Record group E design approval for [Wallet W08 Security policies](design.md#wallet-w08-security-policies) with [acceptance criteria](specs/mobile-agent-protection/spec.md#requirement-w08-security-policies). The design covers “Draft measurable triggers” and “Reconcile activation”.
- [x] 2.3 Record group E design approval for [Wallet W09 Credential rotation](design.md#wallet-w09-credential-rotation) with [acceptance criteria](specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation). The design covers “Identify the credential due” and “Audit a retry”.
- [x] 2.4 Record group E design approval for [Wallet W10 Compromised agent](design.md#wallet-w10-compromised-agent) with [acceptance criteria](specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent). The design covers “Contain the named branch” and “Retain the incident record”.

## Formal specification decision

- [x] Reconcile W07–W10 with the [governing requirements and future checks](design.md#review-before-adoption). Trace all 48 scenarios to the [original routes](coverage.md).
- [x] Record Brett’s formal approval for [W07–W10 in the adoption record](../../../requirements/mobile-spec-adoption.md#w07-w10) on 2026-12-28. All 48 scenarios adopted without exclusions. Scope limited to design and specification.

## Speckit handoff

- [x] Prepare the design-only feature draft [028-mobile-agent-protection](../../../specs/028-mobile-agent-protection/spec.md) for W07–W10 and link all [48 planned checks](../../../specs/028-mobile-agent-protection/acceptance.md) to adopted cases. Review the [specification checklist](../../../specs/028-mobile-agent-protection/checklists/requirements.md).
- [x] Record Brett’s approval of the [combined handoff](../../../requirements/mobile-speckit-handoff.md#evidence-and-decision) on 2026-12-28 for `028-mobile-agent-protection` without exclusions. Approval covers design and specification only.

## 3. Prepare a separate implementation handoff

- [ ] 3.1 Review the [design trade-offs](design.md#risks--trade-offs), the current authority boundary and the release labels. Confirm accessible names, safe cancellation, interrupted responses and loss of authorization in each affected path.
- [ ] 3.2 Before implementation, recheck the approved scope against current dependencies, name the delivery owner and map every selected scenario to its planned evidence. Keep any exclusions visible.
- [ ] 3.3 Obtain product and security review before starting implementation. Keep build, device and release evidence separate from the specification decision.

## Wave two decisions

- [x] Record design approval for [W2-19 Agent identity changes](design.md#w2-19-agent-identity-changes) with acceptance criteria [W07-12](specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence).

- [x] Record design approval for [W2-21 Approval rules and reviewer changes](design.md#w2-21-approval-rules-and-reviewer-changes) with acceptance criteria [W08-12](specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing).

- [x] Record design approval for [W2-22 Containment and external confirmation](design.md#w2-22-containment-and-external-confirmation) with acceptance criteria [W09-13](specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice), [W10-11](specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch).
