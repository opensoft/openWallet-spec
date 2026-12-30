## 1. Define and publish the lookup contract

- [x] 1.1 Add the versioned request, bounded response, and capability advertisement to the existing handoff contract. Verify supported and unknown versions against contract fixtures.
- [x] 1.2 Specify account confirmation and binding issuance as a separate wallet action. Test that confirming an account returns only an opaque binding and leaves links and signing permissions untouched.

## 2. Enforce wallet authorization and freshness

- [x] 2.1 Resolve an active credential from the authorized site and account binding. Test confirmed match, confirmed absence, ambiguity, and wallet locked or disconnected.
- [x] 2.2 Reject substituted origins, relying parties, wallet accounts, tenants and clients with an indistinguishable refusal. Test that the request and audit contract exclude inventory and secret material.
- [x] 2.3 Check existing references against removal and replacement. Verify that a stale or retired reference never appears as current and that lookup cannot authorize a link or an assertion.

## 3. Qualify the consumer contract

- [ ] 3.1 Publish immutable provider fixtures for matching, account confirmation, unavailable states, expiry, retirement, and replacement. Verify the openPass consumer can validate them from the released contract.

## Implementation evidence

[Wallet reference and fixtures](https://github.com/opensoft/openWallet-code/pull/14)
Provider release publication remains open.

### Portable lookup fixture candidate

[Lookup v1 conformance vectors](../../../contracts/openwallet-passkey-lookup/passkey-lookup-v1.fixtures.json) were replayed offline against [the openWallet provider](https://github.com/opensoft/openWallet-code/blob/dc080049e2e87ec02704b7eb97403987ad049ffa/openwallet_runtime/passkey_lookup.py) and [the openPass response validator](https://github.com/opensoft/openPass-code/blob/df02a5413f2775086df326f8e6c02e07506fb71e/src/human-vault/wallet-lookup.ts). The provider passed 16 scenarios, including distinct retirement and replacement cases. The consumer passed 26 response vectors and separate unsupported-capability and no-provider checks. The exact 14,661 Git blob bytes used in both replays have SHA-256 `72bd07fe3ea80e9d2bff02713fdf0c977b8e8fe5fdf687928ddfbabf95a7368f`.

Task 3.1 remains open for an assembly release that pins the fixture and provider, followed by openPass verification against that release.
