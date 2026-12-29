## Why

Reviewers need a single trace from an exact request through the decision, an agent action and its subsequent review.

## What Changes

- Define **Agent requests, approvals, reviews and audit** for openWallet on mobile. Bind decisions to the named holder, task, action, resource and limits. Link receipts to their request and chain. Separate a pending action decision from periodic review of an existing grant.
- Map 73 original previews to [observable acceptance criteria](specs/mobile-agent-oversight/spec.md) in the [workflow index](coverage.md). Preserve each original destination and proposed release.
- Cover [W11 Agent access requests](coverage.md#w11), [W12 Approval Center](coverage.md#w12), [W13 Permission reviews](coverage.md#w13), [W14 Agent activity and audit](coverage.md#w14).
- Detail [Wallet W11 Agent access requests](design.md#wallet-w11-agent-access-requests) across [16 review states](coverage.md#w11). Open a task from Approvals or begin with an approved directory agent.
- Detail [Wallet W12 Approval Center](design.md#wallet-w12-approval-center) across [25 review states](coverage.md#w12). Filter Approvals by category or agent, inspect one request and return to the original queue.
- Detail [Wallet W13 Permission reviews](design.md#wallet-w13-permission-reviews) across [16 review states](coverage.md#w13). Open the review inbox, inspect the next deadline and decide each permission on its current evidence.
- Detail [Wallet W14 Agent activity and audit](design.md#wallet-w14-agent-activity-and-audit) across [16 review states](coverage.md#w14). Open Activity, choose a task run and trace an event through its approvals.
- Record [group E design approval](../../../requirements/mobile-design-catalog.md#batch-review) for W11, W12, W13 and W14. Implementation and release require separate decisions.
- Record design approval for [W2-20 Delegation and live limits](design.md#w2-20-delegation-and-live-limits) for W11, W12. Recheck the complete grant chain when approving and using a task. Make the last remaining use available only once across descendants.
- Record design approval for [W2-21 Approval rules and reviewer changes](design.md#w2-21-approval-rules-and-reviewer-changes) for W12, W13. Read approval terms from the consuming system’s one current vocabulary. Require renewed review when the binding, policy or assigned reviewer changes.
- Record design approval for [W2-22 Containment and external confirmation](design.md#w2-22-containment-and-external-confirmation) for W14. Track wallet suspension, grant revocation, provider sign-out and old credential retirement independently. Keep incident recovery blocked on missing evidence.
- Record design approval for [W2-24 Independent agent sign-in decisions](design.md#w2-24-independent-agent-sign-in-decisions) for W12. Allow one enrolled broker operation only when the wallet grant and an independent openPass decision still match. Keep the sign-in unavailable otherwise.

## Capabilities

### New Capabilities

- `mobile-agent-oversight` covers W11–W14 in the [mobile design catalog](../../../requirements/mobile-design-catalog.md).

### Modified Capabilities

None. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) remain the governing references for existing behavior. Keep every delegated action attributable to its own holder. A new composition invalidates the prior grants.

## Impact

**Speckit handoff** · [029-mobile-agent-oversight](../../../specs/029-mobile-agent-oversight/spec.md) is the approved feature specification for this change. Its [planned checks](../../../specs/029-mobile-agent-oversight/acceptance.md) cover all 46 scenarios. Brett approved this handoff on 2026-12-28 for design and specification only.

**Formally adopted · 2026-12-28** · Brett approved all 46 scenarios for [W11–W14 in the adoption record](../../../requirements/mobile-spec-adoption.md#w11-w14) without exclusions. The [authority review and future checks](design.md#review-before-adoption) separate the approved target from implementation and qualification.

This adopted specification defines target behavior for mobile clients and the handoffs in the [design](design.md). It authorizes no runtime, storage, credential, policy or deployment changes. Release labels describe the original design inventory. They do not establish availability or qualification.
