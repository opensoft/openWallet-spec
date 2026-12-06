## Why

A vault client can link a passkey through an approved reference today, but it needs a way to ask whether the holder's openWallet already has a passkey for a selected login. The wallet needs to answer without disclosing its inventory or suggesting another account's credential.

## What Changes

- Add a versioned, read-only, single-login lookup for an authorized wallet consumer.
- Return availability for the verified site and login account. Use the wallet's chooser when the account is ambiguous.
- Reuse the holder-approved reference and handoff flow to link or use a credential.

## Capabilities

### New Capabilities

- `openwallet-passkey-lookup` provides scoped availability and a path to wallet-side account selection.

### Modified Capabilities

None.

## Impact

Complements [the openWallet passkey provider change](../add-openwallet-passkey-provider/proposal.md) and supplies the contract for the openPass change `show-openwallet-passkey-availability`. The wallet owns passkey storage, lifecycle and authorization. The lookup adds a read-only operation to the existing provider integration.
