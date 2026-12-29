## Purpose

Define how openWallet handles wallet setup, identity and passkey continuity on mobile. A verified identity, a membership, a credential and authority to act are different claims. People need to see which one an app requests.

## ADDED Requirements

### Requirement: W01 Wallet onboarding

openWallet SHALL distinguish identity verification, trusted-device enrollment, recovery readiness and optional app links.

#### Scenario: W01-01 Create or return

- **WHEN** the holder chooses a new or existing wallet
- **THEN** openWallet SHALL route email and work accounts through their configured identity checks, resolve an existing wallet before creation and stop on an invalid return without creating a duplicate.

#### Scenario: W01-02 Register a phone

- **WHEN** the holder checks the phone and approves enrollment
- **THEN** openWallet SHALL show supported custody and local verification, bind the approved phone only and show its status in settings. Failure or cancellation leaves the phone untrusted.

#### Scenario: W01-03 Set up recovery

- **WHEN** the holder chooses an eligible recovery device
- **THEN** openWallet SHALL match both devices and require independent confirmation on the intended endpoint, show readiness only after validation and reject a mismatched, expired or replayed pairing.

#### Scenario: W01-04 Link optionally

- **WHEN** the holder chooses openPass from wallet setup
- **THEN** openWallet SHALL show both accounts and requested permissions, record only the approved link and return home. Skipping or refusing leaves wallet recovery and standalone openPass unaffected.

#### Scenario: W01-05 Resolve the wallet before creation

- **WHEN** a person confirms an email for a first visit or resumes a prior attempt
- **THEN** openWallet SHALL identify the service and verified account, check for an existing wallet and distinguish creation from return. Reject stale links and reconcile an interrupted creation before offering another.

#### Scenario: W01-06 Validate a managed identity

- **WHEN** the user follows a required work sign-in
- **THEN** openWallet SHALL show the intended issuer and organization. Bind the return to the initiating request and subject. An unverified domain match or mismatched response cannot attach an identity or issue credentials.

#### Scenario: W01-07 Register this exact phone

- **WHEN** the person reviews local security checks and approves registration
- **THEN** openWallet SHALL show supported custody, device label and local verification. Confirm registration only on matching success. Explain unsupported hardware without claiming trust or recovery coverage.

#### Scenario: W01-08 Check an independent recovery device

- **WHEN** the owner pairs a tablet for recovery
- **THEN** openWallet SHALL compare identifying details on both devices and require independent approval of the same current request. Reject a stale or wrong match. Show enrolled endpoint status separately from the number of protected passkeys.
- **AND** Both endpoints SHALL prove current custody. A trusted openPass phone, a synced sign-in or a support decision cannot enroll an endpoint or authorize wallet recovery.
- **AND** The accessible comparison SHALL distinguish this phone from the proposed recovery device and report a mismatch without relying on color.

#### Scenario: W01-09 Link one intended account

- **WHEN** the owner optionally continues through X01.1
- **THEN** openWallet SHALL show both account identities, purpose and requested permissions. Require a matched approval and return to wallet setup after denial, cancellation or success. Never expose a private passkey or grant general vault access.

#### Scenario: W01-10 Resume a returning wallet

- **WHEN** the owner revisits Home or phone settings
- **THEN** openWallet SHALL show this registration, incomplete recovery steps and links independently. Recheck the current owner before disclosing wallet details and avoid reissuing a credential or repeating enrollment.

#### Scenario: W01-11 Compare distinct recovery devices

- **WHEN** a person confirms pairing but the supposed recovery endpoint is the initiating device or the holder proof is stale
- **THEN** openWallet SHALL decline enrollment, explain the failed comparison and keep previous protection intact. After an independently confirmed pairing show only credentials actually covered.

#### Scenario: W01-12 Limit the integration response

- **WHEN** an owner approves only an account check or later authorizes a link for a single login
- **THEN** openWallet SHALL limit a read-only lookup to its version, request correlation, bounded status and any validity, at most 60 seconds. Separate account confirmation in openWallet may issue an opaque binding solely for later checks. Neither action links a credential. Issue a versioned credential reference only on separate scoped link approval. Revalidate each ceremony independently.

### Requirement: W02 Identity and authorities

openWallet SHALL show identity evidence, membership and delegable grant scope separately.

#### Scenario: W02-01 Accept a credential

- **WHEN** the holder inspects an offered credential
- **THEN** openWallet SHALL show issuer, subject, validity and verification status, require explicit acceptance and reject invalid evidence without marking a claim verified.

#### Scenario: W02-02 Inspect authority

- **WHEN** the holder views a membership and its grants
- **THEN** openWallet SHALL show what is valid, usable and further delegable separately. On membership termination invalidate dependent authority while preserving unrelated credentials.

#### Scenario: W02-03 Review an app disclosure

- **WHEN** an identified app requests claims
- **THEN** openWallet SHALL show purpose, required and optional fields and the exact supported disclosure. Share only confirmed data and record a redacted receipt. If selective disclosure is unavailable require a separate choice or cancel.

#### Scenario: W02-04 Delegate and withdraw

- **WHEN** the holder reviews a narrower grant to a recipient
- **THEN** openWallet SHALL verify the source permits delegation, show scope and end time, require approval and link the resulting grant to app access and activity. Revocation ends dependent grants at once.

#### Scenario: W02-05 Review presented evidence

- **WHEN** an issuer offers a credential
- **THEN** openWallet SHALL identify the issuer, subject, covered claims, verification state and validity window before acceptance. Reject an expired, altered or wrong-subject offer. Storing an unverified claim cannot mark it valid.

#### Scenario: W02-06 Distinguish a membership card

- **WHEN** the holder opens an organization card
- **THEN** openWallet SHALL show the current organization, role and source of membership separately from identity credentials. Do not derive authority from the displayed name or matching email.

#### Scenario: W02-07 Explain usable authority

- **WHEN** the holder inspects rights and available delegation
- **THEN** openWallet SHALL distinguish valid evidence, allowed use, remaining time, scope and explicit onward delegation. Exclude expired and nondelegable rights from the selectable set.

#### Scenario: W02-08 Minimize a disclosure

- **WHEN** an app requests required and optional claims
- **THEN** openWallet SHALL show the verified requester, purpose, exact fields and any issuer information inherently revealed. Require separate consent if selective disclosure cannot meet the request. A one-time presentation creates no continuing grant. Record only a redacted receipt.
- **AND** The review SHALL label required and optional claims for screen readers and restore focus on cancellation without transmitting a selection.

#### Scenario: W02-09 Delegate within the source grant

- **WHEN** a holder reviews an authority for another app or principal
- **THEN** openWallet SHALL bind audience, action, resource, expiry and limits to a current delegable source. Reject expansion and stale approval. Show a distinct active grant only after confirmed issue.

#### Scenario: W02-10 Withdraw dependent access

- **WHEN** membership ends or the owner revokes an app grant
- **THEN** openWallet SHALL disable derived rights and outstanding approvals immediately, refresh the affected app and activity views and preserve unrelated credentials. Explain that an earlier disclosure may already have been retained.

#### Scenario: W02-11 Keep custody evidence in scope

- **WHEN** a requesting app treats proof of a wallet key as a verified identity claim or ongoing permission
- **THEN** openWallet SHALL show the issuer and available evidence separately, refuse unsupported claims and require a distinct authorized grant for ongoing use. A valid signature alone cannot attest human presence.

### Requirement: W03 Passkey transfer and recovery

openWallet SHALL keep passkey exchange and recovery within eligible wallet endpoints under holder control.

#### Scenario: W03-01 Share with consent

- **WHEN** an eligible holder selects a passkey and designated recipient
- **THEN** openWallet SHALL show eligibility and consequences, require holder approval and recipient acceptance, use protected wallet exchange and show a receipt without raw key data. A refused or unsupported destination gets no credential.

#### Scenario: W03-02 Move to a new phone

- **WHEN** the owner verifies both phones and selects passkeys
- **THEN** openWallet SHALL report each transfer outcome, offer site enrollment for device-bound entries and verify destination sign-in before offering source removal. Preserve the source on failure.

#### Scenario: W03-03 Recover after loss

- **WHEN** the holder reports a lost phone and uses previously configured recovery
- **THEN** openWallet SHALL block lost-device eligibility, require the designated recovery proof and restore only eligible credentials to the authorized replacement. Show separate actions to secure affected sites.

#### Scenario: W03-04 Handle missing recovery

- **WHEN** no authorized recovery endpoint exists or a restored copy is ineligible
- **THEN** openWallet SHALL show provider recovery or new site enrollment steps and a private activity record. Neither an openPass link nor its Emergency Kit can recover wallet keys.

#### Scenario: W03-05 Review whether a copy is possible

- **WHEN** the holder chooses a passkey and recipient
- **THEN** openWallet SHALL show the site, account, eligibility, recipient wallet identity and consequence of creating an independent copy. Require direct identity comparison and explicit informed approval. Never offer an unsupported transfer.
- **AND** The wallet SHALL enforce the backup eligibility fixed at registration, current transfer policy, compatible endpoints and fresh custody proofs. It SHALL warn that unlinking locally cannot recall an independent copy.

#### Scenario: W03-06 Check the receiving endpoint

- **WHEN** a recipient considers an approved share
- **THEN** openWallet SHALL require acceptance by the intended eligible wallet for that exact request. A decline or mismatch delivers nothing. Show a redacted receipt and explain that replacing access at the site may be necessary after delivery.

#### Scenario: W03-07 Move without prematurely deleting

- **WHEN** the owner pairs a new phone and selects compatible credentials
- **THEN** openWallet SHALL check both endpoints, report each transfer separately and require successful destination sign-in before offering source removal. Keep failed source entries usable and identify device-only credentials for site enrollment.
- **AND** Each result SHALL associate the accessible status with the correct site and account. Source removal must be distinguishable from retry.

#### Scenario: W03-08 Prove recovery readiness

- **WHEN** the owner enrolls recovery or needs it after a loss
- **THEN** openWallet SHALL show the recovery device and which passkeys it protects. Require current designated recovery approval for the intended replacement. Deny unrecognized, expired or repeated requests.

#### Scenario: W03-09 Separate containment from site security

- **WHEN** the owner blocks the lost device and restores eligible passkeys
- **THEN** openWallet SHALL distinguish wallet eligibility, individual restore outcomes and site sessions. Keep failed entries visible and list sites needing separate replacement or sign-out. Do not claim remote erasure.

#### Scenario: W03-10 Continue without a recovery device

- **WHEN** no eligible backup endpoint is available
- **THEN** openWallet SHALL stop wallet restoration, route to the applicable provider or site enrollment and retain a private activity result. No support route may disclose private material or silently substitute another wallet.

#### Scenario: W03-11 Withdraw a missing endpoint

- **WHEN** a recovery device is removed during approval of a replacement
- **THEN** openWallet SHALL invalidate its pending decision, exclude it from future recovery and retain access through independent eligible devices only. List sites needing their own recovery when no eligible endpoint remains.

#### Scenario: W03-12 Respect original backup eligibility

- **WHEN** a mixed selection includes a device-bound entry and a shareable credential
- **THEN** openWallet SHALL exclude the bound entry before exchange, offer separate site enrollment and require informed acceptance of the eligible credential by the intended destination. Do not infer permission from account or provider similarity.

#### Scenario: W03-13 Reconcile a partial transfer

- **WHEN** one credential arrives, another is unverified and an earlier delivery is retried after removal
- **THEN** openWallet SHALL report each outcome separately, refuse overwrites or recreation of removed entries and retry only unresolved work. Require verified destination use and explicit confirmation before offering source retirement.

#### Scenario: W03-14 Describe remaining site exposure

- **WHEN** a lost endpoint is blocked but a site still lists its registration
- **THEN** openWallet SHALL show managed wallet exclusion and site registration separately. Offer site replacement and session review without asserting that the device was wiped or the site registration removed.

#### Scenario: W03-15 Retire a replaced reference

- **WHEN** a credential is replaced or removed after a successful lookup
- **THEN** openWallet SHALL stop presenting the old reference as eligible, refuse replay of removed material and require separate approval for any replacement association. Deleting the local login link cannot delete a wallet key.
