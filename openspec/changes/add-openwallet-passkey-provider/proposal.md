## Why

People need a user-controlled place to create and use passkeys as part of the integrated password-manager experience. OpenWallet can provide that capability to browsers, operating systems, and vault clients while preserving the holder's control of passkey use and recovery.

## What Changes

- Add an optional WebAuthn passkey provider for supported browser and operating-system integrations.
- Give openWallet custody of passkey private keys. Start with device-bound storage and specify holder-controlled encrypted sync, recovery, and authorized transfer for eligible credentials.
- Publish a versioned handoff contract for vault clients. Clients can present an opaque link and start a provider-mediated ceremony in the correct account and relying-party context.
- Qualify registration, assertion, local user verification, device and account recovery, revocation, and misuse cases against the supported platform matrix.
- Keep passkey signing authority distinct from authority-delegation keys and proofs.

## Capabilities

### New Capabilities

- `openwallet-passkey-provider` defines user-controlled WebAuthn registration, assertion, custody, and lifecycle.
- `openwallet-passkey-handoff-contract` defines the neutral interface for authorized vault clients to link and invoke the provider.

### Modified Capabilities

None.

## Impact

The openWallet spec leg owns this change. The openWallet code and release artifacts will define the provider, conformance fixtures, and versioned contract through the assembly's release process. The companion `expand-openpass-password-manager` change in [openPass-spec](https://github.com/opensoft/openPass-spec) consumes the contract and keeps the openPass vault available on its own.
