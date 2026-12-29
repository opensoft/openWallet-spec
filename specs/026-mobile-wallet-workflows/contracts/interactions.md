# Interaction contracts — Set up and recover a wallet

**openWallet · W01–W03** · [Plan](../plan.md) · [Records](../data-model.md) · [Validation](../quickstart.md) · [Original routes](../../../openspec/changes/define-mobile-wallet-workflows/coverage.md)

## Shared boundary

These are proposed user and service interactions. Existing governed names, versions and authority checks still apply. Do not treat these descriptions as transport schemas.

A key proof alone cannot establish human presence, a verified claim or ongoing authority. Never move a device-bound credential. Keep the source until verified destination use and a separate removal choice.

Bind an action to the current actor, scope, selected object, applicable version and originating view. Before a protected effect, check permission and freshness again. A changed context invalidates the review. A lost reply offers a status check against the same operation. Retire a dismissed view before accepting any return.

## FR-001

[W01 Wallet onboarding](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding) · [12 planned cases](../acceptance.md#fr-001)

**Request** · Create or resume a wallet and compare distinct device proofs.

**Permitted result** · Report identity, device enrollment, coverage and optional links independently.

**Refusal or interruption** · Duplicate or removed devices cannot approve recovery. Return only the allowed status for a linked request.

**Dependency cases** · [W01-11](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) · [W01-12](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response)

[A01](../../../requirements/mobile-speckit-convergence.md#a01) · A lookup returns bounded status for at most 60 seconds. It cannot confirm a binding, issue a reference or sign in. Require independent scoped approval for each stronger action.

[R07](../../../requirements/mobile-speckit-readiness.md#r07) · The lookup needs a versioned contract and matching wallet and consumer fixtures. Linking and a fresh ceremony each require their own consent and applicable platform evidence. Keep unsupported paths unavailable without blocking standalone vault access. Private passkey material stays in openWallet.

## FR-002

[W02 Identity and authorities](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities) · [11 planned cases](../acceptance.md#fr-002)

**Request** · Review issuer evidence, membership, claims and requested actions.

**Permitted result** · Show exactly what a one-time disclosure shares. Delegate only within current scope.

**Refusal or interruption** · Reject unsupported claims and attempts to infer continuing permission from custody.

**Dependency cases** · [W02-11](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope)

## FR-003

[W03 Passkey transfer and recovery](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery) · [15 planned cases](../acceptance.md#fr-003)

**Request** · Compare the source, recipient, site policy and original eligibility.

**Permitted result** · Allow an approved eligible transfer and reconcile each site before offering removal.

**Refusal or interruption** · Retain originals on uncertain results. Show remaining site exposure after local exclusion and explain separate enrollment.

**Dependency cases** · [W03-11](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-11-withdraw-a-missing-endpoint) · [W03-12](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [W03-13](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) · [W03-14](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-14-describe-remaining-site-exposure) · [W03-15](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference)

[R07](../../../requirements/mobile-speckit-readiness.md#r07) · Keep transfer and recovery outcomes separate from provider capability and from approval to link or retire a credential.

## Return routes

Keep the caller and its selected record separate from the destination. Verify the result on return. Cancelling creates no new authority.

| From | Existing destination | Review before accepting a result |
| --- | --- | --- |
| [W01.13 Link openPass](../../../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) | openPass X01.1 Link openWallet | [W01-04](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-04-link-optionally) · [W01-09](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-09-link-one-intended-account) · [W01-12](../../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) |
