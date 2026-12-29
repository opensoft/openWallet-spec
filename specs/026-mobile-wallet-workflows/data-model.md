# Data model — Set up and recover a wallet

**openWallet · 026-mobile-wallet-workflows · W01–W03**

[Plan](plan.md) · [Research](research.md) · **Data model** · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Records and ownership

These are logical records for review. Field names describe meaning and scope. Storage formats, wire names and migrations remain outside this plan.

### Wallet holder

**Fields** · holder ID, account, tenant, issuer evidence, creation reference, custody status.

Resolve the current holder before creating or resuming. Account verification alone cannot enroll an endpoint or recover a wallet.

### Recovery device

**Fields** · endpoint ID, paired request, independent proof, covered credential references, withdrawal status.

A second distinct endpoint must confirm the same request. Recheck both ends at completion. Withdrawal blocks later use even if a confirmation was already open.

### Claim or grant

**Fields** · issuer, subject, evidence status, selected claims, audience, grant scope, expiry.

Disclose only reviewed claims to the intended requester. Continued or delegated use requires a current source grant. Withdrawal invalidates dependent access.

### Passkey

**Fields** · site, holder, account binding, original eligibility, source, destination, site status.

Device-bound keys require a new site enrollment. A compatible encrypted exchange has a separate result for each eligible credential. Verified destination sign-in precedes any removal choice. Unlinking cannot recall independent copies.

### Integration check

**Fields** · version, request ID, authenticated connection, exact origin, optional opaque binding, validity.

Keep status transient. A changed connection or expired result requires a fresh lookup. A new opaque credential reference requires a separate approved linking interaction. Bound status to at most 60 seconds. An optional check-only binding requires wallet-side account confirmation. Lookup itself issues no binding, credential reference or assertion.

## Consistency checks

- A recovery device removed during verification cannot approve the replacement. Preserve any independently eligible recovery option.
- When a site still lists a lost endpoint, show site exposure separately from wallet exclusion. Local unlinking cannot recall a delivered independent copy.

## Exposure and lifetime

Keep key material in wallet custody. Retain the minimum authorized record of holder, decision version, time and outcome. Resolve private context only for a current reviewer. Clear working selections and comparisons on lock or change of holder.

When a reply is missing, the decision remains unresolved. Match the original operation and subject before displaying a later result. Never infer that a retry is safe from the absence of a receipt. See the [interaction and return rules](contracts/interactions.md).
