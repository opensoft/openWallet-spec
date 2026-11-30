## Purpose

Defines the neutral, versioned passkey reference and authorized native handoff used by vault clients and other wallet consumers.

## ADDED Requirements

### Requirement: Versioned account-bound passkey reference

openWallet SHALL publish a neutral, versioned contract for authorized passkey integration clients. The reference SHALL carry provider identity, contract version, an opaque credential reference, and permitted display and relying-party metadata. openWallet SHALL verify the caller, account, tenant, and relying-party context independently before accepting a referenced credential request.

#### Scenario: A vault links an approved passkey

- **WHEN** a holder authorizes a supported client to link a passkey to a vault item for the verified relying party
- **THEN** openWallet SHALL provide the opaque reference and permitted presentation metadata
- **AND** openWallet SHALL keep the passkey private key and its recovery material inside the authorized provider boundary

#### Scenario: A client passes a reference from a different account

- **WHEN** a client presents a real passkey reference with a different holder, tenant, or relying party than the authenticated context
- **THEN** openWallet SHALL refuse the operation and protect credential metadata from the requester

### Requirement: Provider-mediated use and graceful fallback

openWallet SHALL allow an authorized integration client to invoke the supported registration or sign-in flow and expose bounded status through the versioned contract. The WebAuthn ceremony SHALL run under the validated platform context and holder interaction required by the provider.

#### Scenario: Authorized client initiates a passkey sign-in

- **WHEN** a supported vault client requests use of a linked openWallet passkey in the expected relying-party context
- **THEN** openWallet SHALL hand the request to the supported platform ceremony and return the resulting status to the authorized client

#### Scenario: Client requests an unavailable provider or contract version

- **WHEN** an integration encounters an unavailable provider or a version mismatch
- **THEN** the handoff contract SHALL let the client surface the affected operation as unavailable and leave its independent vault workflows available
