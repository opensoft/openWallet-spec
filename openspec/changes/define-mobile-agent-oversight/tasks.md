## 1. Map the mobile designs

- [x] 1.1 Match the 73 [source previews](coverage.md) to their destinations and release suggestions. Check each ID against the design inventory.
- [x] 1.2 Define [46 acceptance scenarios](specs/mobile-agent-oversight/spec.md) with stable identifiers and observable outcomes. Link each preview to at least one scenario and each scenario to a preview.
- [x] 1.3 Map [Wallet W11 Agent access requests](design.md#wallet-w11-agent-access-requests) to 16 original previews and W11-01 through W11-09.
- [x] 1.4 Map [Wallet W12 Approval Center](design.md#wallet-w12-approval-center) to 25 original previews and W12-01 through W12-12.
- [x] 1.5 Map [Wallet W13 Permission reviews](design.md#wallet-w13-permission-reviews) to 16 original previews and W13-01 through W13-10.
- [x] 1.6 Map [Wallet W14 Agent activity and audit](design.md#wallet-w14-agent-activity-and-audit) to 16 original previews and W14-01 through W14-09.

## 2. Review each workflow

- [x] 2.1 Record group E design approval for [Wallet W11 Agent access requests](design.md#wallet-w11-agent-access-requests) with [acceptance criteria](specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests). The design covers “Verify the actual requester” and “Start a fresh task”.
- [x] 2.2 Record group E design approval for [Wallet W12 Approval Center](design.md#wallet-w12-approval-center) with [acceptance criteria](specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center). The design covers “Triage without changing rights” and “Create a category”.
- [x] 2.3 Record group E design approval for [Wallet W13 Permission reviews](design.md#wallet-w13-permission-reviews) with [acceptance criteria](specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews). The design covers “Preview future review dates” and “Read the review record”.
- [x] 2.4 Record group E design approval for [Wallet W14 Agent activity and audit](design.md#wallet-w14-agent-activity-and-audit) with [acceptance criteria](specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit). The design covers “Reconstruct one task run” and “Record findings and close the review”.

## Formal specification decision

- [x] Reconcile W11–W14 with the [governing requirements and future checks](design.md#review-before-adoption). Trace all 46 scenarios to the [original routes](coverage.md).
- [x] Record Brett’s formal approval for [W11–W14 in the adoption record](../../../requirements/mobile-spec-adoption.md#w11-w14) on 2026-12-28. All 46 scenarios adopted without exclusions. Scope limited to design and specification.

## Speckit handoff

- [x] Prepare the design-only feature draft [029-mobile-agent-oversight](../../../specs/029-mobile-agent-oversight/spec.md) for W11–W14 and link all [46 planned checks](../../../specs/029-mobile-agent-oversight/acceptance.md) to adopted cases. Review the [specification checklist](../../../specs/029-mobile-agent-oversight/checklists/requirements.md).
- [x] Record Brett’s approval of the [combined handoff](../../../requirements/mobile-speckit-handoff.md#evidence-and-decision) on 2026-12-28 for `029-mobile-agent-oversight` without exclusions. Approval covers design and specification only.

## 3. Prepare a separate implementation handoff

- [ ] 3.1 Review the [design trade-offs](design.md#risks--trade-offs), the current authority boundary and the release labels. Confirm accessible names, safe cancellation, interrupted responses and loss of authorization in each affected path.
- [ ] 3.2 Before implementation, recheck the approved scope against current dependencies, name the delivery owner and map every selected scenario to its planned evidence. Keep any exclusions visible.
- [ ] 3.3 Obtain product and security review before starting implementation. Keep build, device and release evidence separate from the specification decision.

## Wave two decisions

- [x] Record design approval for [W2-20 Delegation and live limits](design.md#w2-20-delegation-and-live-limits) with acceptance criteria [W11-10](specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once), [W12-13](specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval).

- [x] Record design approval for [W2-21 Approval rules and reviewer changes](design.md#w2-21-approval-rules-and-reviewer-changes) with acceptance criteria [W12-14](specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning), [W13-11](specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide).

- [x] Record design approval for [W2-22 Containment and external confirmation](design.md#w2-22-containment-and-external-confirmation) with acceptance criteria [W14-10](specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes).

- [x] Record design approval for [W2-24 Independent agent sign-in decisions](design.md#w2-24-independent-agent-sign-in-decisions) with acceptance criteria [W12-15](specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities).
