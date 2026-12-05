## Purpose

Defines the holder-controlled passkey authenticator, protected key custody, device lifecycle, and approved sync and transfer workflows.

## ADDED Requirements

### Requirement: User-controlled WebAuthn ceremonies

openWallet SHALL provide passkey registration and assertion through supported WebAuthn authenticator integrations. It SHALL validate the relying-party scope, verified platform context, user account, and user verification required by the applicable policy before completing an operation.

#### Scenario: Register and use a passkey for a site

- **WHEN** the holder approves registration through a supported platform integration and later signs in to that relying party
- **THEN** openWallet SHALL generate a purpose-specific credential and return a valid WebAuthn registration and assertion in their respective ceremonies
- **AND** openWallet SHALL keep the passkey private key in the holder's authorized custody

#### Scenario: Wrong relying party or missing user verification

- **WHEN** an assertion has a mismatched relying-party or account context or lacks required user verification
- **THEN** openWallet SHALL refuse the signing operation and release no assertion

### Requirement: Passkey custody and purpose-specific keys

openWallet SHALL provide device-bound passkey custody in protected local storage on supported platforms. It SHALL keep WebAuthn key purpose and authorization distinct from delegation-signing keys and SHALL reject requests to expose a passkey private key to connected vaults, workloads, application APIs, or diagnostic records.

#### Scenario: Workload presents an authority grant for passkey use

- **WHEN** a workload presents a valid delegation grant to request a passkey assertion outside the user-verified WebAuthn ceremony
- **THEN** openWallet SHALL reject passkey signing at that boundary

#### Scenario: User removes a device from authorization

- **WHEN** the holder removes an authorized device under the configured custody policy
- **THEN** openWallet SHALL revoke the device's eligibility for future sync, transfer, and recovery operations and show which relying-party actions remain available for any registered credential

### Requirement: Holder-controlled sync, sharing, and transfer

openWallet SHALL implement end-to-end encrypted sync and recovery for supported sync-eligible passkeys. It SHALL require holder authorization for eligible sharing or provider-to-provider transfer and identify relying-party enrollment options when a credential is device-bound or a destination is unsupported.

#### Scenario: Synchronize an eligible passkey

- **WHEN** the holder enrolls a second device and enables sync for an eligible credential
- **THEN** openWallet SHALL authorize the enrolled device to recover the encrypted credential under the holder's key policy
- **AND** the storage and sync services SHALL receive only encrypted private-key material

#### Scenario: Refuse sync outside the enrolled scope

- **WHEN** a caller attempts to sync a device-bound credential or uses an unapproved device, wallet account, or relying-party context
- **THEN** openWallet SHALL refuse to package or import the credential and preserve the existing entry
- **AND** backup eligibility SHALL be fixed at registration and authenticated with stored credential state

#### Scenario: Transfer a credential to an approved provider

- **WHEN** the holder verifies and approves an eligible credential transfer to a supported destination
- **THEN** openWallet SHALL complete a protected exchange, show the transfer result for each credential, and preserve a retryable outcome for any failure

#### Scenario: Share or recover with an approved endpoint

- **WHEN** an authorized holder approves an eligible credential for a designated recipient or preauthorized recovery endpoint
- **THEN** openWallet SHALL protect the key for that endpoint and the exact relying-party registration
- **AND** the destination SHALL verify the admitted context and retain the imported key inside authorized wallet custody

#### Scenario: Retry an exchange or retire its received copy

- **WHEN** an authenticated exchange packet is submitted again after a committed import
- **THEN** openWallet SHALL preserve the existing entry and return a bounded retry result
- **AND** it SHALL refuse an overwrite or a replay that would recreate a removed copy

### Requirement: Passkey lifecycle and recovery evidence

openWallet SHALL provide supported passkey inventory, selection, naming, device enrollment, recovery, and removal controls. It SHALL report wallet status and observed relying-party registration status independently and scope its audit records to authorized operational metadata.

#### Scenario: Delete a passkey from openWallet

- **WHEN** the holder deletes a passkey from openWallet custody
- **THEN** openWallet SHALL prevent subsequent use through that managed entry and surface the relying party's deregistration action where needed
- **AND** a previously issued sync or exchange packet SHALL be unable to recreate that credential in the same wallet after deletion

#### Scenario: Replace a passkey after a verified site sign-in

- **WHEN** the holder approves replacement and the site has accepted a distinct, active credential for the same wallet and relying-party account
- **THEN** openWallet SHALL retire the old local entry and identify the old registration for site deregistration
- **AND** if the replacement cannot be verified or either entry is unavailable when the update commits, openWallet SHALL preserve any remaining credential
