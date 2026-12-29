## Why

A warning, a policy preview and a containment decision should lead to different outcomes for an agent and its descendants.

## What Changes

- Define **Agent risk, policies, rotation and response** for openWallet on mobile. Separate observation from enforcement. Show policy version, affected agents and exceptions before enabling a rule. Track provider action, wallet authority and restoration as distinct states.
- Map 67 original previews to [observable acceptance criteria](specs/mobile-agent-protection/spec.md) in the [workflow index](coverage.md). Preserve each original destination and proposed release.
- Cover [W07 Agent security](coverage.md#w07), [W08 Security policies](coverage.md#w08), [W09 Credential rotation](coverage.md#w09), [W10 Compromised agent](coverage.md#w10).
- Detail [Wallet W07 Agent security](design.md#wallet-w07-agent-security) across [16 review states](coverage.md#w07). Open Security from the agent directory, filter the portfolio and follow one finding to its owner.
- Detail [Wallet W08 Security policies](design.md#wallet-w08-security-policies) across [18 review states](coverage.md#w08). Open Security policies, edit a draft and compare it with the active version before choosing monitoring or enforcement.
- Detail [Wallet W09 Credential rotation](design.md#wallet-w09-credential-rotation) across [16 review states](coverage.md#w09). Follow an expiring credential from the rotation queue to its custodian.
- Detail [Wallet W10 Compromised agent](design.md#wallet-w10-compromised-agent) across [17 review states](coverage.md#w10). Open an incident from Security and follow the affected branch from suspension to recovery.
- Record [group E design approval](../../../requirements/mobile-design-catalog.md#batch-review) for W07, W08, W09 and W10. Implementation and release require separate decisions.
- Record design approval for [W2-19 Agent identity changes](design.md#w2-19-agent-identity-changes) for W07. Suspend unverifiable use and immediately revoke grants and descendants on any confirmed composition change. Require a fresh human issuance decision.
- Record design approval for [W2-21 Approval rules and reviewer changes](design.md#w2-21-approval-rules-and-reviewer-changes) for W08. Read approval terms from the consuming system’s one current vocabulary. Require renewed review when the binding, policy or assigned reviewer changes.
- Record design approval for [W2-22 Containment and external confirmation](design.md#w2-22-containment-and-external-confirmation) for W09, W10. Track wallet suspension, grant revocation, provider sign-out and old credential retirement independently. Keep incident recovery blocked on missing evidence.

## Capabilities

### New Capabilities

- `mobile-agent-protection` covers W07–W10 in the [mobile design catalog](../../../requirements/mobile-design-catalog.md).

### Modified Capabilities

None. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) remain the governing references for existing behavior. Keep every delegated action attributable to its own holder. A new composition invalidates the prior grants.

## Impact

**Speckit handoff** · [028-mobile-agent-protection](../../../specs/028-mobile-agent-protection/spec.md) is the approved feature specification for this change. Its [planned checks](../../../specs/028-mobile-agent-protection/acceptance.md) cover all 48 scenarios. Brett approved this handoff on 2026-12-28 for design and specification only.

**Formally adopted · 2026-12-28** · Brett approved all 48 scenarios for [W07–W10 in the adoption record](../../../requirements/mobile-spec-adoption.md#w07-w10) without exclusions. The [authority review and future checks](design.md#review-before-adoption) separate the approved target from implementation and qualification.

This adopted specification defines target behavior for mobile clients and the handoffs in the [design](design.md). It authorizes no runtime, storage, credential, policy or deployment changes. Release labels describe the original design inventory. They do not establish availability or qualification.
