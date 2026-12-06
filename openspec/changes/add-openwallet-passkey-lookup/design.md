## Context

The existing handoff contract issues opaque references after holder approval and validates caller, wallet account, tenant, and relying-party context. Separately, wallet lifecycle operations can retire or replace a credential. Availability needs to work before a reference exists and reflect current wallet state.

## Goals / Non-Goals

**Goals** include exact-login matching, bounded answers, and explicit selection and linking inside openWallet. The lookup supplies no signing authority and does not initiate WebAuthn, create a credential, or deregister one. Native Android registration and transport deployment are outside this change.

## Decisions

### Version a read-only lookup operation

Advertise `passkey-lookup.v1` through the authenticated handoff transport. A request carries a fresh correlation ID and the exact canonical HTTPS origin of one selected login. It may carry a wallet-issued opaque login-account binding and, when refreshing an existing link, its opaque reference. The provider derives caller, holder, account, and tenant from the enrolled connection. It rejects unsupported versions, invalid context, and bindings outside that connection. The authorization for a lookup is separate from authorization to link or use a passkey.

| Status | Meaning |
| --- | --- |
| `available` | An active wallet credential matches the verified relying party and bound login account. If an existing reference was supplied, that reference is current. |
| `no-match` | The authorized lookup established that no active credential matches the verified relying party and bound login account. |
| `selection-required` | Only a wallet-side review can resolve the intended account or select among eligible credentials. |
| `reference-unavailable` | The authorized lookup could no longer confirm the supplied linked credential. |
| `locked` | A recognized connection needs a wallet unlock before discovery can continue. |
| `unavailable` | The lookup could not be authorized or completed. |

Return the version, correlation ID, status and, for a result from current wallet inventory, a validity limit of at most 60 seconds. The response carries no candidate count, account names, reasons for reference failure, credential identifier, or newly issued reference. The consumer treats a timeout, malformed response or version mismatch as unavailable. Return the same bounded refusal for invalid and out-of-scope lookups before exposing wallet metadata.

### Resolve account ambiguity inside the wallet

Verify the full HTTPS origin against the wallet's relying-party policy and any existing binding. A binding represents a holder-confirmed relationship between this login and the wallet's relying-party account. A shared hostname or a client-supplied username cannot establish account identity. When identity is unresolved, return `selection-required` and let the enrolled client start an authenticated account confirmation through the handoff transport. In a distinct check-only action, the holder confirms the relying-party account inside openWallet. The wallet can then return an opaque login-account binding scoped to the client enrollment and exact origin. The client can use it for a new lookup without linking a credential. A separate link action requires explicit approval before issuing or reissuing a reference under the existing contract. Recheck lifecycle state before issuing or using any reference. A retired reference cannot silently become a link to its replacement.

### Bound lookup exposure

Operate on one selected login at a time. The transport authenticates both sides, binds the request to the authorized session, rate-limits repeated requests, and prevents background inventory scans. Logs contain only approved operational metadata. They exclude origin, usernames, references, responses tied to a specific login, and credential material.

## Risks / Trade-offs

A wallet can confirm local availability while a site can independently deregister a passkey. The status describes wallet availability. Short-lived responses and an independent use-time check reduce stale information around retirement or replacement. Legacy provider versions can continue using their existing manual-link behavior.
