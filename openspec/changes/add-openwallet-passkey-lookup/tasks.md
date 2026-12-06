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
