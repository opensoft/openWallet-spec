## Context

A verified identity, a membership, a credential and authority to act are different claims. People need to see which one an app requests. This proposal covers 3 workflows and 54 source previews. The [index](coverage.md) preserves the original labels and destinations. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) supply the existing constraints.

## Goals / Non-Goals

Give each mobile decision an entry, a visible result and a safe way back. Preserve the release boundaries in the catalog. This proposal does not activate a platform feature, issue a credential, expand a role or change a stored record.

## Decisions

Require consent for each disclosure and keep passkey custody inside approved wallet endpoints. Treat linking, identity presentation and authority delegation as separate decisions. Preserve the [passkey provider contract](../add-openwallet-passkey-provider/proposal.md) and keep all private passkey material in openWallet.

### Approved design paths

| Start | Decisions and outcomes in the [acceptance scenarios](specs/mobile-wallet-workflows/spec.md) | Original release guidance |
| --- | --- | --- |
| [W01 Wallet onboarding](coverage.md#w01) | Create or return · Register a phone · Set up recovery · Link optionally | Keep identity verification, trusted devices, recovery and optional linking together. |
| [W02 Identity and authorities](coverage.md#w02) | Accept a credential · Inspect authority · Review an app disclosure · Delegate and withdraw | Show identity, authority and active app access first. Add new issuers, memberships and selective disclosure later. |
| [W03 Passkey transfer and recovery](coverage.md#w03) | Share with consent · Move to a new phone · Recover after loss · Handle missing recovery | Protect lost-device recovery from day one. Add planned migration next. Defer sharing pending support and policy review. |

### Navigation and return

Wallet home links to identity, recovery and connected apps. Inspect a credential before sharing its claims. Manage eligible passkey moves under Passkey tools and use the lost-phone path when the source is unavailable. Return to the activity receipt for the exact credential and destination.

On return, recheck the account, authority and current record before displaying protected details. An interruption never advances a decision.

- Related paths include [W04 Agent registration](../define-mobile-agent-management/coverage.md#w04), [W11 Agent access requests](../define-mobile-agent-oversight/coverage.md#w11).
- In the companion openPass catalog, see X01.

### Wallet W01 Wallet onboarding

**Design approved** · [18 previews](../../../requirements/mobile-design-catalog.md#w01-wallet-onboarding) · [Original destinations](coverage.md#w01) · [W01-01 through W01-10](specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding)

Start with an existing account or creation, confirm the wallet identity and separately qualify this phone. Return home after recovery setup or optional linking, preserving incomplete steps.

**Dependencies and limits.** The recovery endpoint must be independently verified. X01 owns the openPass-side link. Neither product requires the other for standalone use.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Resolve the wallet before creation](specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) | First launch, Create a wallet, Confirm email | identify the service and verified account, check for an existing wallet and distinguish creation from return. Reject stale links and reconcile an interrupted creation before offering another. |
| [Validate a managed identity](specs/mobile-wallet-workflows/spec.md#scenario-w01-06-validate-a-managed-identity) | Work account, Verify identity | show the intended issuer and organization. Bind the return to the initiating request and subject. An unverified domain match or mismatched response cannot attach an identity or issue credentials. |
| [Register this exact phone](specs/mobile-wallet-workflows/spec.md#scenario-w01-07-register-this-exact-phone) | Check this phone, Register trusted phone, Wallet ready | show supported custody, device label and local verification. Confirm registration only on matching success. Explain unsupported hardware without claiming trust or recovery coverage. |
| [Check an independent recovery device](specs/mobile-wallet-workflows/spec.md#scenario-w01-08-check-an-independent-recovery-device) | Recovery setup, Match devices, Approve on tablet, Recovery status | compare identifying details on both devices and require independent approval of the same current request. Reject a stale or wrong match. Show enrolled endpoint status separately from the number of protected passkeys. |
| [Link one intended account](specs/mobile-wallet-workflows/spec.md#scenario-w01-09-link-one-intended-account) | Link openPass, Choose openPass account, Review permissions | show both account identities, purpose and requested permissions. Require a matched approval and return to wallet setup after denial, cancellation or success. Never expose a private passkey or grant general vault access. |
| [Resume a returning wallet](specs/mobile-wallet-workflows/spec.md#scenario-w01-10-resume-a-returning-wallet) | Phone settings, Wallet home, Returning user | show this registration, incomplete recovery steps and links independently. Recheck the current owner before disclosing wallet details and avoid reissuing a credential or repeating enrollment. |

### Wallet W02 Identity and authorities

**Design approved** · [18 previews](../../../requirements/mobile-design-catalog.md#w02-identity-and-authorities) · [Original destinations](coverage.md#w02) · [W02-01 through W02-10](specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities)

Open My identity to inspect a credential, organization or authority. Follow an app request to a disclosure preview or a grant, then return through the receipt and activity.

**Dependencies and limits.** An identity claim identifies a subject. Delegable authority needs an eligible source grant. Ending membership invalidates only the rights that depend on it.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Review presented evidence](specs/mobile-wallet-workflows/spec.md#scenario-w02-05-review-presented-evidence) | My identity, Credentials, Credential details, Accept a credential | identify the issuer, subject, covered claims, verification state and validity window before acceptance. Reject an expired, altered or wrong-subject offer. Storing an unverified claim cannot mark it valid. |
| [Distinguish a membership card](specs/mobile-wallet-workflows/spec.md#scenario-w02-06-distinguish-a-membership-card) | Organizations, Member card | show the current organization, role and source of membership separately from identity credentials. Do not derive authority from the displayed name or matching email. |
| [Explain usable authority](specs/mobile-wallet-workflows/spec.md#scenario-w02-07-explain-usable-authority) | Authorities, What I can delegate | distinguish valid evidence, allowed use, remaining time, scope and explicit onward delegation. Exclude expired and nondelegable rights from the selectable set. |
| [Minimize a disclosure](specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) | App request, Choose what to share, What the app will see, Sharing receipt | show the verified requester, purpose, exact fields and any issuer information inherently revealed. Require separate consent if selective disclosure cannot meet the request. A one-time presentation creates no continuing grant. Record only a redacted receipt. |
| [Delegate within the source grant](specs/mobile-wallet-workflows/spec.md#scenario-w02-09-delegate-within-the-source-grant) | Delegate access, Approve an authority, Manage a grant | bind audience, action, resource, expiry and limits to a current delegable source. Reject expansion and stale approval. Show a distinct active grant only after confirmed issue. |
| [Withdraw dependent access](specs/mobile-wallet-workflows/spec.md#scenario-w02-10-withdraw-dependent-access) | App access, Activity, Membership ended | disable derived rights and outstanding approvals immediately, refresh the affected app and activity views and preserve unrelated credentials. Explain that an earlier disclosure may already have been retained. |

### Wallet W03 Passkey transfer and recovery

**Design approved** · [18 previews](../../../requirements/mobile-design-catalog.md#w03-passkey-transfer-and-recovery) · [Original destinations](coverage.md#w03) · [W03-01 through W03-10](specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery)

Choose sharing, moving devices or loss recovery from Passkey tools. Review each credential’s eligibility and return through the wallet receipt with unresolved site actions visible.

**Dependencies and limits.** Only eligible wallet endpoints handle protected material. Device-bound credentials require site enrollment. The openPass Emergency Kit and an app link cannot restore wallet keys.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Review whether a copy is possible](specs/mobile-wallet-workflows/spec.md#scenario-w03-05-review-whether-a-copy-is-possible) | Passkey tools, Choose a passkey, Choose a recipient, Sharing consent | show the site, account, eligibility, recipient wallet identity and consequence of creating an independent copy. Require direct identity comparison and explicit informed approval. Never offer an unsupported transfer. |
| [Check the receiving endpoint](specs/mobile-wallet-workflows/spec.md#scenario-w03-06-check-the-receiving-endpoint) | Accept a share, Sharing receipt | require acceptance by the intended eligible wallet for that exact request. A decline or mismatch delivers nothing. Show a redacted receipt and explain that replacing access at the site may be necessary after delivery. |
| [Move without prematurely deleting](specs/mobile-wallet-workflows/spec.md#scenario-w03-07-move-without-prematurely-deleting) | Move to a new phone, Check both phones, Select passkeys, Check sign-in | check both endpoints, report each transfer separately and require successful destination sign-in before offering source removal. Keep failed source entries usable and identify device-only credentials for site enrollment. |
| [Prove recovery readiness](specs/mobile-wallet-workflows/spec.md#scenario-w03-08-prove-recovery-readiness) | Set up recovery, Lost phone, Recovery approval | show the recovery device and which passkeys it protects. Require current designated recovery approval for the intended replacement. Deny unrecognized, expired or repeated requests. |
| [Separate containment from site security](specs/mobile-wallet-workflows/spec.md#scenario-w03-09-separate-containment-from-site-security) | Block lost phone, Restore passkeys, Secure accounts | distinguish wallet eligibility, individual restore outcomes and site sessions. Keep failed entries visible and list sites needing separate replacement or sign-out. Do not claim remote erasure. |
| [Continue without a recovery device](specs/mobile-wallet-workflows/spec.md#scenario-w03-10-continue-without-a-recovery-device) | No recovery device, Activity | stop wallet restoration, route to the applicable provider or site enrollment and retain a private activity result. No support route may disclose private material or silently substitute another wallet. |

### Shared interaction rules

- Use the existing destination for a reused screen. Keep the calling workflow and back destination. Returning must not repeat a decision or count as consent.
- Keep controls and explanations readable with larger text and a screen reader. Give every icon a name and every color state a text equivalent. Restore focus after a sheet closes.
- Until submission, Back or Cancel leaves confirmed state unchanged. After a lost response, look up the decision before retrying. Show unresolved work separately from success.
- On lock or identity change, dismiss protected views, clear sensitive drafts and ignore late results for the retired context. Keep receipts and notifications free of secrets.

### W2-17 Wallet custody and recovery readiness

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Require verified custody for each endpoint and independent approval before designating a recovery device. Show exactly which credentials it covers.

Wallet Home should show this device, recovery device and eligible passkey count independently. Keep setup incomplete when the target cannot prove custody, the same device is presented twice or identity comparison fails. Distinguish verified claims, wallet proof and authority. A trusted phone in openPass cannot stand in for wallet enrollment. Neither service support nor a synced app login can authorize recovery.

**Before qualification.** Qualify the protected store, key purpose, current holder binding, independent endpoint check and lost-device exclusion on each eligible platform. Keep wallet identity separate from the service account identifier.

[W01-11 Compare distinct recovery devices](specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) · [W02-11 Keep custody evidence in scope](specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · [W03-11 Withdraw a missing endpoint](specs/mobile-wallet-workflows/spec.md#scenario-w03-11-withdraw-a-missing-endpoint)

### W2-18 Passkey transfer eligibility

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Keep device-bound credentials on their original device. Offer eligible transfer only between verified, compatible wallet endpoints.

Show one outcome for each site and account. Require eligibility fixed at registration, allowed sharing or migration, current endpoint proofs and the intended holder’s approval. Use a new site enrollment for a non-transferable credential. A shared independent copy cannot be recalled by local unlinking. On a move, preserve the original until a successful destination sign-in is verified and the owner separately chooses removal. Keep site registration status distinct from local storage.

**Before qualification.** Require the [wallet provider proposal](../add-openwallet-passkey-provider/proposal.md) for the exact operation, version, credential and receiving provider. An inability to confirm the exchange leaves the source intact. No private material enters openPass.

[W03-12 Respect original backup eligibility](specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [W03-13 Reconcile a partial transfer](specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) · [W03-14 Describe remaining site exposure](specs/mobile-wallet-workflows/spec.md#scenario-w03-14-describe-remaining-site-exposure)

### W2-23 Verified passkey handoff

Use the [scoped lookup](../add-openwallet-passkey-lookup/proposal.md) and [provider handoff](../add-openwallet-passkey-provider/proposal.md) for distinct check, link and sign-in operations. The openPass side is X01-13 and X01-14. The wallet returns the ceremony through the verified platform and limits integration status to the authorized request.

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Keep lookup, linking and sign-in separate. Offer a passkey only for the verified caller, account and relying party with a compatible provider.

Use “Check in openWallet” for an unconfirmed account, “Passkey in openWallet” only for a current match and “No matching passkey” only for a verified negative. Distinguish unavailability from no match. Require explicit wallet consent to save the allowed encrypted reference. A failed lookup leaves independent local unlink and password use available. A separately supported legacy handoff may still operate under its own checks. End a cancelled request before starting a new method.

**Before qualification.** Qualify provider version, opt-in account binding, exact HTTPS origin or platform-verified native app association, transaction expiry and user verification for each client. A successful lookup issues neither a link nor a sign-in. Keep private keys and recovery material inside openWallet.

[W01-12 Limit the integration response](specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · [W03-15 Retire a replaced reference](specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference)

## Risks / Trade-offs

A user may mistake copying a reference for moving a passkey. Show eligibility per credential, the actual destination and any remaining site action.

A separate screen for every entry route would duplicate policy and allow conflicting decisions. The [coverage table](coverage.md) instead keeps route-specific checks alongside the common destination. When only part of a path is available, hide unsupported actions or explain the required capability without implying completion.

## Review before adoption

[Approved Speckit handoff](../../../specs/026-mobile-wallet-workflows/spec.md) · [Dependency order](../../../requirements/mobile-speckit-handoff.md#order) · [Handoff decision](tasks.md#speckit-handoff)

**openWallet · W01–W03 · 38 scenarios · Formally adopted by Brett on 2026-12-28 without exclusions**

The [wallet core](../../specs/openxwallet/spec.md) governs custody and proof. [Scoped lookup](../add-openwallet-passkey-lookup/specs/openwallet-passkey-lookup/spec.md) and [provider handoff](../add-openwallet-passkey-provider/specs/openwallet-passkey-handoff-contract/spec.md) separate account checks from credential references. [Provider lifecycle](../add-openwallet-passkey-provider/specs/openwallet-passkey-provider/spec.md) governs transfer eligibility. X01 consumes bounded results only.

Open [W01–W03 in the adoption record](../../../requirements/mobile-spec-adoption.md#w01-w03) for the approved scope and decision. Each row applies to the full linked range. The last column gives an example of evidence to collect later.

| Workflow | Adopted rule | Future check |
| --- | --- | --- |
| [W01 Wallet onboarding](coverage.md#w01) · [W01-01…W01-12](specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding) | Wallet identity, this phone, a distinct recovery endpoint and app linking have separate proofs. An openPass enrollment proves none of them. | Offer the initiating device as its own backup, expire a pairing and decline linking. Check the eligible count and preserved access. |
| [W02 Identity and authorities](coverage.md#w02) · [W02-01…W02-11](specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities) | Custody proof, identity evidence and delegable authority have different meanings. Disclosure conveys only the approved claims. | Present a membership as authority, minimize disclosure and withdraw the parent grant. Check refused claims and descendant access. |
| [W03 Passkey transfer and recovery](coverage.md#w03) · [W03-01…W03-15](specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery) | Original backup eligibility limits sharing and migration. A move preserves the source through verified destination use and separate retirement approval. | Mix bound and eligible credentials, interrupt a move and replay a retired entry. Check each destination, site registration and independent copy. |

## Deferred MVP review

**Brett approved this design on 2026-12-29 as part of D1–D6. Delivery remains deferred.** **D3 · Work sign-in.** At W01.4 name the configured issuer and organization before redirect. At W01.5 accept only a current, matching return. Resolve an existing wallet first. A domain, login or membership card supplies no further authority.

**D4 · App access.** At W02.15 separate a one-time disclosure from approval of a narrower grant. At W02.16 and W02.17 show the confirmed grant, dependent withdrawal and independent remaining rights consistently. Refuse expanded or stale requests. Preserve W02-10 withdrawal in First. The four deferred grant rows do not promote the Beta organization card screens.

[Seven decision examples and Spec Kit mapping](../../../specs/026-mobile-wallet-workflows/deferred-mvp.md) · [Joint review D3 and D4](../../../requirements/mobile-deferred-mvp.md#decisions). Keep passkey use independent of these grants.
<!-- deferred-beta:start -->

## Deferred Beta review

**openWallet · Beta 10 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Membership, delegated access and passkey sharing.** Treat membership, actual permissions and permission to delegate as three different facts. Make each independent copy a separate recipient decision.

A fictional Northstar member can inspect a role before reviewing a narrower permission for Field Notes. Show exactly what would stop if the source ended. For a passkey copy, name the destination wallet and explain that later local unlinking cannot recall an independently accepted copy.

**Dependencies.** Begin with independent holder verification. Apply D3 to work identity and D4 to grant issue and withdrawal. Keep D6 and the original account binding intact. W03 sharing requires a distinct recipient, unlike a move between the holder’s own devices.

**Before wider use.** Require verified membership, source authority, current transfer policy and independently authorized eligible wallets. A reference example cannot establish a supported installed provider or permit sharing in First or Next.

[Review all 14 combinations](../../../specs/026-mobile-wallet-workflows/deferred-beta.md) · [Joint decisions](../../../requirements/mobile-deferred-beta.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-beta:end -->
<!-- deferred-future:start -->

## Deferred Future review

**openWallet · Future 10 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Recipient consent for an independent passkey copy.** Require direct comparison of the recipient wallet, explicit holder approval and separate acceptance for one site registration at a time. Reject unsupported paths before exchange.

Preview independent custody and possible site action. Never treat a reference, a provider match, a protected backup or an owned device as recipient consent. Show separate outcomes in a mixed selection.

**Dependencies.** Extend the W03.1 and W03.2 Beta comparison. Keep the registration’s original backup eligibility binding. At 013 an accepted copy cannot prove use of a different replacement credential.

**Before wider use.** Use the existing protected exchange only for authorized compatible endpoints with fresh proofs. Keep keys inside openWallet. Refuse mismatched, expired or retired copies. An unknown reply requires lookup, never another import.

[Review all 12 combinations](../../../specs/026-mobile-wallet-workflows/deferred-future.md) · [Joint decisions](../../../requirements/mobile-deferred-future.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-future:end -->
