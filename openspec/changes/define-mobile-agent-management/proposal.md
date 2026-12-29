## Why

An owner managing hundreds of agents must be able to tell which identity acts and why it has permission.

## What Changes

- Define **Agent identities, groups and delegation** for openWallet on mobile. Assign each holder its own identity and composition. Treat categories as navigation, groups as policy scope and grants as the source of authority. Preview the affected branch before acting.
- Map 54 original previews to [observable acceptance criteria](specs/mobile-agent-management/spec.md) in the [workflow index](coverage.md). Preserve each original destination and proposed release.
- Cover [W04 Agent registration](coverage.md#w04), [W05 Agent directory and groups](coverage.md#w05), [W06 Subagent delegation](coverage.md#w06).
- Detail [Wallet W04 Agent registration](design.md#wallet-w04-agent-registration) across [19 review states](coverage.md#w04). Start in Agents and choose Register an agent for a named organization.
- Detail [Wallet W05 Agent directory and groups](design.md#wallet-w05-agent-directory-and-groups) across [19 review states](coverage.md#w05). Browse Agents by organization, category, status or group and return from a detail view to the same filtered list.
- Detail [Wallet W06 Subagent delegation](design.md#wallet-w06-subagent-delegation) across [16 review states](coverage.md#w06). Open an agent’s delegation tree, select a parent and assign a narrower task to one verified child.
- Record [group E design approval](../../../requirements/mobile-design-catalog.md#batch-review) for W04, W05 and W06. Implementation and release require separate decisions.
- Record design approval for [W2-19 Agent identity changes](design.md#w2-19-agent-identity-changes) for W04, W05. Suspend unverifiable use and immediately revoke grants and descendants on any confirmed composition change. Require a fresh human issuance decision.
- Record design approval for [W2-20 Delegation and live limits](design.md#w2-20-delegation-and-live-limits) for W06. Recheck the complete grant chain when approving and using a task. Make the last remaining use available only once across descendants.
- Record design approval for [W2-24 Independent agent sign-in decisions](design.md#w2-24-independent-agent-sign-in-decisions) for W04. Allow one enrolled broker operation only when the wallet grant and an independent openPass decision still match. Keep the sign-in unavailable otherwise.

## Capabilities

### New Capabilities

- `mobile-agent-management` covers W04–W06 in the [mobile design catalog](../../../requirements/mobile-design-catalog.md).

### Modified Capabilities

None. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) remain the governing references for existing behavior. Keep every delegated action attributable to its own holder. A new composition invalidates the prior grants.

## Impact

**Speckit handoff** · [027-mobile-agent-management](../../../specs/027-mobile-agent-management/spec.md) is the approved feature specification for this change. Its [planned checks](../../../specs/027-mobile-agent-management/acceptance.md) cover all 38 scenarios. Brett approved this handoff on 2026-12-28 for design and specification only.

**Formally adopted · 2026-12-28** · Brett approved all 38 scenarios for [W04–W06 in the adoption record](../../../requirements/mobile-spec-adoption.md#w04-w06) without exclusions. The [authority review and future checks](design.md#review-before-adoption) separate the approved target from implementation and qualification.

This adopted specification defines target behavior for mobile clients and the handoffs in the [design](design.md). It authorizes no runtime, storage, credential, policy or deployment changes. Release labels describe the original design inventory. They do not establish availability or qualification.
