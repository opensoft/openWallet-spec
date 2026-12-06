## Purpose

Expose the presence of a passkey for one authorized login without providing passkey custody or use authority to the client.

## ADDED Requirements

### Requirement: Scoped wallet passkey lookup

openWallet SHALL expose a versioned, read-only lookup for one selected login to an authorized integration client. It SHALL derive caller, holder, wallet account, and tenant from authenticated connection context and independently verify the exact HTTPS origin, relying party, and any supplied account binding or existing reference.

#### Scenario: Report availability for a verified login

- **WHEN** the client checks a verified site and login account through an authorized connection
- **THEN** the provider SHALL report whether an active matching credential is available and bound the result lifetime to at most 60 seconds
- **AND** a confirmed negative SHALL be returned only when the provider can check the verified scope

#### Scenario: Resolve an ambiguous login in the wallet

- **WHEN** the saved login cannot be tied to a verified relying-party account or a holder selection is required
- **THEN** the provider SHALL return a selection-required status without exposing wallet account names, candidate counts, or identifiers
- **AND** account confirmation SHALL occur in openWallet and MAY issue an opaque binding for subsequent lookup without linking a credential
- **AND** any subsequent link approval SHALL be a separate wallet action

#### Scenario: Refuse an out-of-scope lookup

- **WHEN** an unsupported version, unauthorized client, wrong tenant, wallet-account mismatch, invalid origin, or out-of-scope binding reaches lookup
- **THEN** the provider SHALL return a bounded unavailable status without revealing whether a credential exists

### Requirement: Discovery preserves custody and lifecycle

openWallet SHALL keep discovery separate from linking and signing. The lookup response SHALL contain only version, request correlation, bounded status, and validity where applicable. Private keys, signing outputs, passkey recovery and sync material, and account identifiers SHALL remain outside discovery responses.

#### Scenario: Check a retired or replaced link

- **WHEN** an authorized client checks a previously linked credential that the wallet retired or replaced
- **THEN** the provider SHALL stop reporting that reference as available and require a new holder-approved link for a replacement

#### Scenario: Lookup does not grant use

- **WHEN** a lookup confirms an available credential
- **THEN** it SHALL neither issue a new credential reference nor authorize an assertion
- **AND** the provider SHALL recheck current context, lifecycle state, and holder authorization during the existing link or use flow.
