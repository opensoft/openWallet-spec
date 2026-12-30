# openWallet passkey lookup v1 conformance fixtures

[The vectors](passkey-lookup-v1.fixtures.json) use synthetic HTTPS origins,
UUIDs, and opaque handles. Each vector contains the request and response
as JSON objects, the consumer's clock in Unix milliseconds, and the
expected consumer status. A vector with `consumerRejectsResponse` expects
the consumer to discard the response and return `unavailable`.

Run consumer cases offline with an adapter that returns the supplied
response. Where the consumer generates its own UUID, substitute it in the
request and in a response that originally had the same UUID. Preserve a
deliberately mismatched response UUID. Feed an unsupported request directly
to the provider when the consumer can only send its supported request
version.

For cases with `providerSetup`, use a disposable wallet with the indicated
authenticated enrollment and state. Set the provider's clock to 100,000 ms
since the Unix epoch. Use the handles returned by the provider for later
requests in the same scope. Compare the status, correlation, expiry and
exact response field set. For `binding` and `reference` replies, check the
opaque handle format instead of comparing the random value. Retirement and
replacement each begin from an active linked credential. Replacement leaves
the account binding valid and requires a separate approval for a new link.

The spec leg owns this fixture candidate. For a release, pin the spec and
provider through the openWallet assembly. Include the fixture file in the
release's digest inventory and verify its exact Git blob bytes before running
the consumer cases. These development vectors support the lookup and link
messages. Passkey use and platform transport have their own acceptance.
