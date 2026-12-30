# openWallet passkey handoff compatibility profile

The [reference schema](reference-preview-v1.schema.json) and
[conformance vectors](handoff-preview-v1.fixtures.json) describe the implemented
`openpass-wallet-preview-1` reference and the consumer-visible link and use
outcomes. This is a compatibility candidate for release review.

The reference contains the provider, version, opaque 32-byte handle encoded as
canonical unpadded base64url, and exact relying-party HTTPS origin. Compare the
origin with its canonical web origin in addition to applying the schema. For
example, an explicit default port is structurally valid and still fails the
canonical-origin check. The authenticated connection establishes the client,
enrollment, holder, tenant, and wallet account. An opaque handle alone grants
no authority.

A link outcome of `approved` requires separate holder approval. A
`handed-off` use outcome follows the provider-mediated ceremony. The relying
party receives the WebAuthn response. The consumer receives only the bounded
outcome. An unavailable provider or version leaves independent password vault
actions available. Account names, private keys, signatures, and recovery or
sync material stay outside the consumer reference and outcome.

Replay the reference vectors with the schema and the consuming application's
canonical-origin check. Replay the outcomes through a disposable consumer
adapter, and exercise the authorization vectors against a disposable wallet
with one approved reference and verified relying-party registration. Each
authorization vector changes only its named condition. The registered
relying party verifies the assertion in the allowed case.

For a release, add the exact schema and fixture blobs to the approved wallet
assembly's digest inventory. Pin the spec and provider revisions through that
assembly, then replay the released vectors offline from the pinned bytes.
Platform ceremony and distribution acceptance are tracked separately.
