# Feature Specification — Set up and recover a wallet

**openWallet · W01–W03 · 3 requirements · 38 scenarios**

**Handoff approved by Brett** · 2026-12-28 · Provisional feature `026-mobile-wallet-workflows` · Design and specification only

**Input** · Adopted `define-mobile-wallet-workflows` requirements. The holder must distinguish device custody, identity claims, delegated authority and recovery eligibility.

[Adoption](../../requirements/mobile-spec-adoption.md#w01-w03) · [OpenSpec](../../openspec/changes/define-mobile-wallet-workflows/proposal.md) · [Design](../../openspec/changes/define-mobile-wallet-workflows/design.md#review-before-adoption) · [Original routes](../../openspec/changes/define-mobile-wallet-workflows/coverage.md) · [Dependency order](../../requirements/mobile-speckit-handoff.md#order) · [Planned checks](acceptance.md) · [Quality checklist](checklists/requirements.md)

## User Scenarios & Testing

Story priorities describe the order of review within this feature. The original release suggestions and all adopted scenarios still apply.

### User Story 1 - Recognize the wallet and prepare a second device (Priority P1)

A holder wants to return to the right wallet and know which credentials can actually be recovered.

**Why this priority** · All other actions depend on the holder and current custody.

**Independent test** · Repeat a prior setup attempt and compare a separate recovery tablet with the initiating phone presented a second time.

**Acceptance scenarios** · [FR-001](acceptance.md#fr-001)

1. **Given** a resumed first visit, **when** the holder confirms the address, **then** an existing wallet is resolved before creation. [W01-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation)
2. **Given** a proposed recovery endpoint, **when** the holder presents the same phone again, **then** the prior protection remains intact and enrollment fails. [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices)

### User Story 2 - Choose what an app can learn or do (Priority P2)

A holder wants to disclose selected information without giving an app continuing authority.

**Why this priority** · Identity evidence and permission to act need independent consent.

**Independent test** · Compare a request for an optional claim with a request to use key proof as continuing authority.

**Acceptance scenarios** · [FR-002](acceptance.md#fr-002)

1. **Given** a request with optional claims, **when** the holder reviews disclosure, **then** the requester, purpose, fields and issuer exposure are visible. [W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure)
2. **Given** valid key possession, **when** an app treats it as an ongoing grant, **then** the wallet refuses that inference. [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope)

### User Story 3 - Move eligible passkeys without losing a working login (Priority P3)

A holder changing devices wants to keep the source until the destination works.

**Why this priority** · Device loss or a partial exchange can otherwise strand the holder.

**Independent test** · Select one device-bound and one eligible credential. Interrupt the eligible transfer and review each site before retiring anything.

**Acceptance scenarios** · [FR-003](acceptance.md#fr-003)

1. **Given** a mixed selection, **when** the holder reviews transfer, **then** the bound credential stays behind and offers a separate site enrollment. [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility)
2. **Given** a partially confirmed exchange, **when** the holder retries, **then** only unresolved entries are retried and removed entries stay removed. [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer)

### Edge Cases

- A recovery device removed during verification cannot approve the replacement. Preserve any independently eligible recovery option.
- When a site still lists a lost endpoint, show site exposure separately from wallet exclusion. Local unlinking cannot recall a delivered independent copy.

## Requirements

### Functional Requirements

Each requirement includes every condition and exception in its linked OpenSpec scenarios. The examples above illustrate a subset.

**FR-001** · [W01 Wallet onboarding](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding) · [12 checks](acceptance.md#fr-001)

openWallet must distinguish identity verification, trusted-device enrollment, recovery readiness and optional app links.

**FR-002** · [W02 Identity and authorities](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities) · [11 checks](acceptance.md#fr-002)

openWallet must show identity evidence, membership and delegable grant scope separately.

**FR-003** · [W03 Passkey transfer and recovery](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery) · [15 checks](acceptance.md#fr-003)

openWallet must keep passkey exchange and recovery within eligible wallet endpoints under holder control.

### Decision rules

- Compare both devices and require independent confirmation of the same request. Show only credentials the enrolled endpoint can recover. [W01-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-08-check-an-independent-recovery-device) · [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices)
- Respect original backup eligibility. A move needs verified destination sign-in before offering removal. Unlinking cannot recall an independent copy. [W03-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-05-review-whether-a-copy-is-possible) · [W03-07](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-07-move-without-prematurely-deleting)
- [A01](../../requirements/mobile-speckit-convergence.md#a01) · Keep account sign-in separate from saved-login lookup. Only openWallet can confirm a check-only binding, approve a credential reference separately or answer a fresh platform request.

### Key Entities

- **Wallet holder** · the person who can demonstrate custody and authorize a specific action.
- **Recovery device** · a distinct verified endpoint with an explicit set of covered credentials.
- **Claim or grant** · evidence supplied by an issuer, or authority to perform a bounded action. One does not imply the other.
- **Passkey** · a site credential with a fixed eligibility for backup and an independent registration at the relying site.

## Success Criteria

### Measurable Outcomes

- **SC-001** · One resumed creation resolves to one wallet. A single device cannot count as two independent endpoints.
- **SC-002** · A one-time disclosure creates zero continuing grants. The holder can identify every included claim before approval.
- **SC-003** · Every selected credential has a separate outcome. Zero originals retire before verified destination use and an explicit removal choice.

## Assumptions

This feature can be specified independently of other mobile changes.

The wallet core governs custody and proof. The provider and lookup contracts must be available for their respective paths. A credential bound to one device needs separate site enrollment elsewhere.

W01.13 offers the optional X01.1 connection. A check-only confirmation gives no linking or signing permission. A trusted openPass phone cannot satisfy wallet enrollment.

**Scope** · These are target behaviors. Provider availability, platform qualification, implementation and release require separate evidence and authorization.

**Adopted decisions** · [W2-17](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-17-wallet-custody-and-recovery-readiness) · [W2-18](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-18-passkey-transfer-eligibility) · [W2-23](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-23-verified-passkey-handoff)
