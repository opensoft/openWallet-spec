## 1. Map the mobile designs

- [x] 1.1 Match the 54 [source previews](coverage.md) to their destinations and release suggestions. Check each ID against the design inventory.
- [x] 1.2 Define [38 acceptance scenarios](specs/mobile-agent-management/spec.md) with stable identifiers and observable outcomes. Link each preview to at least one scenario and each scenario to a preview.
- [x] 1.3 Map [Wallet W04 Agent registration](design.md#wallet-w04-agent-registration) to 19 original previews and W04-01 through W04-12.
- [x] 1.4 Map [Wallet W05 Agent directory and groups](design.md#wallet-w05-agent-directory-and-groups) to 19 original previews and W05-01 through W05-11.
- [x] 1.5 Map [Wallet W06 Subagent delegation](design.md#wallet-w06-subagent-delegation) to 16 original previews and W06-01 through W06-11.

## 2. Review each workflow

- [x] 2.1 Record group E design approval for [Wallet W04 Agent registration](design.md#wallet-w04-agent-registration) with [acceptance criteria](specs/mobile-agent-management/spec.md#requirement-w04-agent-registration). The design covers “Identify a registered workload” and “Explain loss of authority”.
- [x] 2.2 Record group E design approval for [Wallet W05 Agent directory and groups](design.md#wallet-w05-agent-directory-and-groups) with [acceptance criteria](specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups). The design covers “Find a specific agent” and “Lift a hold safely”.
- [x] 2.3 Record group E design approval for [Wallet W06 Subagent delegation](design.md#wallet-w06-subagent-delegation) with [acceptance criteria](specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation). The design covers “Choose a distinct child” and “Trace a blocked descendant”.

## Formal specification decision

- [x] Reconcile W04–W06 with the [governing requirements and future checks](design.md#review-before-adoption). Trace all 38 scenarios to the [original routes](coverage.md).
- [x] Record Brett’s formal approval for [W04–W06 in the adoption record](../../../requirements/mobile-spec-adoption.md#w04-w06) on 2026-12-28. All 38 scenarios adopted without exclusions. Scope limited to design and specification.

## Speckit handoff

- [x] Prepare the design-only feature draft [027-mobile-agent-management](../../../specs/027-mobile-agent-management/spec.md) for W04–W06 and link all [38 planned checks](../../../specs/027-mobile-agent-management/acceptance.md) to adopted cases. Review the [specification checklist](../../../specs/027-mobile-agent-management/checklists/requirements.md).
- [x] Record Brett’s approval of the [combined handoff](../../../requirements/mobile-speckit-handoff.md#evidence-and-decision) on 2026-12-28 for `027-mobile-agent-management` without exclusions. Approval covers design and specification only.

## 3. Prepare a separate implementation handoff

- [ ] 3.1 Review the [design trade-offs](design.md#risks--trade-offs), the current authority boundary and the release labels. Confirm accessible names, safe cancellation, interrupted responses and loss of authorization in each affected path.
- [ ] 3.2 Before implementation, recheck the approved scope against current dependencies, name the delivery owner and map every selected scenario to its planned evidence. Keep any exclusions visible.
- [ ] 3.3 Obtain product and security review before starting implementation. Keep build, device and release evidence separate from the specification decision.

## Wave two decisions

- [x] Record design approval for [W2-19 Agent identity changes](design.md#w2-19-agent-identity-changes) with acceptance criteria [W04-13](specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift), [W05-12](specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift).

- [x] Record design approval for [W2-20 Delegation and live limits](design.md#w2-20-delegation-and-live-limits) with acceptance criteria [W06-12](specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor).

- [x] Record design approval for [W2-24 Independent agent sign-in decisions](design.md#w2-24-independent-agent-sign-in-decisions) with acceptance criteria [W04-14](specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision).
