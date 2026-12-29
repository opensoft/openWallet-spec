## Why

A verified identity, a membership, a credential and authority to act are different claims. People need to see which one an app requests.

## What Changes

- Define **Wallet setup, identity and passkey continuity** for openWallet on mobile. Require consent for each disclosure and keep passkey custody inside approved wallet endpoints. Treat linking, identity presentation and authority delegation as separate decisions.
- Map 54 original previews to [observable acceptance criteria](specs/mobile-wallet-workflows/spec.md) in the [workflow index](coverage.md). Preserve each original destination and proposed release.
- Cover [W01 Wallet onboarding](coverage.md#w01), [W02 Identity and authorities](coverage.md#w02), [W03 Passkey transfer and recovery](coverage.md#w03).
- Detail [Wallet W01 Wallet onboarding](design.md#wallet-w01-wallet-onboarding) across [18 review states](coverage.md#w01). Start with an existing account or creation, confirm the wallet identity and separately qualify this phone.
- Detail [Wallet W02 Identity and authorities](design.md#wallet-w02-identity-and-authorities) across [18 review states](coverage.md#w02). Open My identity to inspect a credential, organization or authority.
- Detail [Wallet W03 Passkey transfer and recovery](design.md#wallet-w03-passkey-transfer-and-recovery) across [18 review states](coverage.md#w03). Choose sharing, moving devices or loss recovery from Passkey tools.
- Record [group D design approval](../../../requirements/mobile-design-catalog.md#batch-review) for W01, W02 and W03. Implementation and release require separate decisions.
- Record design approval for [W2-17 Wallet custody and recovery readiness](design.md#w2-17-wallet-custody-and-recovery-readiness) for W01, W02, W03. Require verified custody for each endpoint and independent approval before designating a recovery device. Show exactly which credentials it covers.
- Record design approval for [W2-18 Passkey transfer eligibility](design.md#w2-18-passkey-transfer-eligibility) for W03. Keep device-bound credentials on their original device. Offer eligible transfer only between verified, compatible wallet endpoints.
- Record design approval for [W2-23 Verified passkey handoff](design.md#w2-23-verified-passkey-handoff) for W01, W03. Keep lookup, linking and sign-in separate. Offer a passkey only for the verified caller, account and relying party with a compatible provider.

## Capabilities

### New Capabilities

- `mobile-wallet-workflows` covers W01–W03 in the [mobile design catalog](../../../requirements/mobile-design-catalog.md).

### Modified Capabilities

None. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) remain the governing references for existing behavior. Preserve the [passkey provider contract](../add-openwallet-passkey-provider/proposal.md) and keep all private passkey material in openWallet.

## Impact

**Speckit handoff** · [026-mobile-wallet-workflows](../../../specs/026-mobile-wallet-workflows/spec.md) is the approved feature specification for this change. Its [planned checks](../../../specs/026-mobile-wallet-workflows/acceptance.md) cover all 38 scenarios. Brett approved this handoff on 2026-12-28 for design and specification only.

**Formally adopted · 2026-12-28** · Brett approved all 38 scenarios for [W01–W03 in the adoption record](../../../requirements/mobile-spec-adoption.md#w01-w03) without exclusions. The [authority review and future checks](design.md#review-before-adoption) separate the approved target from implementation and qualification.

This adopted specification defines target behavior for mobile clients and the handoffs in the [design](design.md). It authorizes no runtime, storage, credential, policy or deployment changes. Release labels describe the original design inventory. They do not establish availability or qualification.
