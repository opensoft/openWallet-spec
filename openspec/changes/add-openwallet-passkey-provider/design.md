## Context

openWallet specifies wallet authority, holder identity and custody, and proofs for delegated actions. Passkeys add a WebAuthn authentication capability. The passkey provider will protect per-site authentication keys and preserve a clear boundary between website sign-in and authority delegation. A linked vault client can present the integrated experience while openWallet owns passkey custody.

## Related WebAuthn work

The [WebAuthn possession proof draft](https://github.com/opensoft/openWallet-spec/pull/11) concerns verification of a wallet-bound proof in a relying domain. This change concerns provider-side key custody and standard relying-party sign-in ceremonies. Provider sync eligibility applies to passkey authentication in this capability. Enrollment in any wallet proof profile follows that profile's own binding and custody rules.

## Goals

- Let a holder enroll and use a passkey through supported platform authenticator integrations.
- Protect passkey private keys and require the holder's verification or other WebAuthn interaction required for each eligible operation.
- Let authorized consumers show a linked passkey, invoke the native flow, and observe its status through a neutral, versioned contract.
- Support holder-controlled recovery, sync, sharing, and transfer on supported platforms as required by the integrated parity target.

## Decisions

1. **Use the platform's authenticator integration.** Route registration and assertion through supported operating-system or browser provider interfaces. Bind key selection and signing to the verified relying-party ID, origin, challenge, and user account. Require user verification as specified by the relying party and openWallet policy. The relying party receives the WebAuthn registration or assertion response, and openWallet retains custody of the private key.
2. **Keep passkeys under holder control.** Make device-bound storage the first support profile and use protected key storage available on the platform. Generate a distinct credential for each registration. Use purpose-specific keys and policy for WebAuthn, and test that delegation keys, grants, and agent proofs cannot authorize passkey signing.
3. **Specify sync and transfer as explicit custody policies.** Eligible synced keys travel in end-to-end encrypted form. Only authorized enrolled devices or the holder-controlled recovery process can unwrap them. Support authenticated provider-to-provider transfer and policy-authorized sharing for eligible credentials, with scope and user confirmation. Device-bound items use independent relying-party enrollment on another device. Track supported standards and platform implementations in a compatibility matrix, including the FIDO Credential Exchange interfaces where available.
4. **Share an opaque reference contract.** The versioned link carries provider identity, contract version, opaque credential reference, and permitted display and relying-party metadata. Prove the caller and signed-in account independently of the reference, bind the request to the intended relying party, and return bounded statuses for cancellation, unavailability, mismatch, unsupported version, and completed handoff. The consumer uses the link to request a ceremony. The native platform mediates account selection and any user verification.
5. **Provide explicit lifecycle status.** Support account and device enrollment, listing, naming, recovery, unlinking, deletion, and recipient or device removal consistent with custody policy. Distinguish removal from an app's display, deletion or revocation within openWallet, and deregistration at the relying party. Expose the relevant relying-party action and the observed status. Record only authorized operational metadata in logs and diagnostics.

### Local ES256 reference

The first development slice uses a wallet-local Python reference behind a
trusted in-process adapter. It accepts one exact HTTPS origin and hostname for
the relying-party ID, a 32-byte challenge, and the original top-level client
data bytes. The adapter independently establishes the wallet tenant and account,
verifies the browser context, and confirms both holder presence and local user
verification for the exact operation and selected credential. The fixture
supplies that decision. A native platform adapter still needs qualification.

Registration creates a distinct P-256 key and exposes its public COSE key in a
WebAuthn `none` attestation. Assertion uses the selected credential and signs
the relying-party data and client-data digest. The wallet stores AES-GCM
ciphertext bound to the tenant, account, relying party, origin, user handle, and
credential ID. The adapter must keep the storage key and database in protected
local storage. The reference has no remote transport or generic signing
operation. The relying party must enforce challenge freshness and single use.

Tests verify the assertion with the registered public key after reopening the
wallet, then exercise denied user verification, origin and challenge mismatch,
account and tenant isolation, and encrypted database copies under a different
storage key. Supported native provider interfaces, actual user verification,
hardware-backed storage, and live relying-party qualification remain open.
[Reference implementation and fixtures](https://github.com/opensoft/openWallet-code/pull/10)

### Enrolled-device sync reference

Device-bound registration is the default. The holder can approve a sync-eligible
registration for an account with an explicit outgoing device pairing.
Eligibility is authenticated with the wrapped local key and fixed at
registration. The wallet rejects sync packaging for device-bound credentials.
Local assertion remains available without a pairing.

The trusted adapter provisions distinct local storage keys and a separate
256-bit channel key to two enrolled wallet devices. A channel is directed and
binds the device pair to one tenant and account. Each device verifies the
holder before a transfer operation. Encryption binds the credential to both
devices, the tenant and account, credential ID, user handle, origin, and
relying-party ID. The recipient rewraps the key locally. An import cannot
overwrite a local credential.

The source leaves its backed-up flag clear without a receipt. The recipient
sets it after authenticated import. Native enrollment, network transport and
acknowledgment, key recovery, and removal of devices with local copies remain
open.

The fixture enrolls two wallet devices for one tenant and account and gives
each device its own storage key. With holder approval simulated at both ends,
the receiving wallet imports an encrypted eligible credential and produces an
assertion accepted against the original relying-party public key. The fixture
checks backup flags, refuses device-bound sync even after metadata tampering,
and rejects wrong scope, missing approval, ciphertext modification, and
replayed imports. [Implementation and checks](https://github.com/opensoft/openWallet-code/pull/11)

### Approved exchange and recovery reference

The local reference authorizes one sharing, transfer, or recovery operation for
one sync-eligible credential and two exact wallet endpoints. The trusted
adapter provisions an exchange key independently of either wallet's local
storage key. Both endpoints verify and ask the local holder to approve the
exact operation. The ciphertext is bound to the source and recipient,
tenant and accounts, operation, relying-party ID, exact origin, user handle,
credential ID, and registered public-key fingerprint. The destination
verifies the public key and rewraps the private key under its own storage key.

Sharing creates a separate recipient copy for the same relying-party
registration. Transfer between reference provider instances leaves the source
copy available. Recovery requires a package and a protected preauthorized
replacement configuration prepared before source loss. Successful import and
its receipt commit together. The receipt makes identical import retries
safe and prevents using the original grant to recreate a removed copy.

The fixture authorizes a same-tenant recipient, a different reference
provider instance for the same holder, and a preauthorized replacement.
Each recipient imports the encrypted credential and produces a valid
WebAuthn assertion against the original registered public key. Recovery
works after the source wallet is removed. The tests refuse device-bound
credentials, missing approval, substituted scope, and tampered data. An
identical retry reports the existing import. A consumed grant cannot overwrite
or recreate a removed local copy.
[Implementation and checks](https://github.com/opensoft/openWallet-code/pull/12)

Native enrollment and key delivery, live third-party interoperability,
and relying-party retirement of copies remain open.

### Local passkey retirement and replacement

The reference checks the exact wallet tenant, account, relying-party ID, origin,
user handle, and credential ID before requesting holder approval. It retires the
local copy and records a digest in the same database transaction. Assertion and
new exports through that entry fail. An already-issued sync, exchange, or recovery
packet cannot restore that copy into the same database.

Replacement requires a distinct credential registered to the same site account.
The trusted adapter confirms that an assertion from the new credential was
accepted by the site before the wallet retires the old one. The wallet checks
both entries again before committing. The holder then removes the old
registration in the site's security settings and confirms the intended
registration remains.

The fixture verifies removal, replay refusal, and a replacement assertion
against the new public key. Native inventory, selection, and deregistration
guidance, plus live site and multi-copy qualification, remain open.
[Reference implementation and checks](https://github.com/opensoft/openWallet-code/pull/13)

### References

- [WebAuthn](https://www.w3.org/TR/webauthn-3/) for platform and relying-party boundaries.
- [FIDO Credential Exchange](https://fidoalliance.org/specifications-credential-exchange-specifications/) for interoperable credential transfer.
- [1Password passkey workflows](https://support.1password.com/save-use-passkeys/) for the integrated product's passkey experience baseline.

## Risks / Trade-offs

- Native provider capabilities vary by operating system, browser, and enterprise policy. [Mitigation] Qualify each advertised combination and give users an explicit unsupported state.
- Sync and recovery expand the authorized device boundary. [Mitigation] Release them with separately reviewed key enrollment, device removal, and account recovery tests.
- An opaque link can be copied between accounts or apps. [Mitigation] Reject requests that fail provider, caller, tenant, account, or relying-party validation and test the boundary with two accounts.

## Migration Plan

Release the optional device-bound provider and reference contract after standalone conformance testing. Integrate a consumer using the released assembly contract and verify platform and outage behavior. Qualify sync, sharing, transfer, and recovery on each supported provider before enabling them. Roll back a failing integration by disabling its handoff and use the documented openWallet and relying-party lifecycle controls for registered credentials.
