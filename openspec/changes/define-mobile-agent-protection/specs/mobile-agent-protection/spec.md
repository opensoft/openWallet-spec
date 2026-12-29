## Purpose

Define how openWallet handles agent risk, policies, rotation and response on mobile. A warning, a policy preview and a containment decision should lead to different outcomes for an agent and its descendants.

## ADDED Requirements

### Requirement: W07 Agent security

openWallet SHALL present risk and remediation across the authorized agent portfolio.

#### Scenario: W07-01 Prioritize agents

- **WHEN** an owner selects a category and risk level
- **THEN** openWallet SHALL show scoped counts, reasons, freshness and affected agents. Distinguish incomplete evidence from low risk and open the same agent profile from every finding.

#### Scenario: W07-02 Review excess or inactivity

- **WHEN** the reviewer inspects unused permission or an inactive identity
- **THEN** openWallet SHALL show granted scope, observed use and observation window, then require a decision before removing access. A missing event alone never proves inactivity.

#### Scenario: W07-03 Route to response

- **WHEN** a credential approaches expiry or an incident is open
- **THEN** openWallet SHALL route to the relevant rotation or investigation and require explicit branch scope before manual suspension. Viewing a warning changes no authority.

#### Scenario: W07-04 Record outcomes

- **WHEN** an owner returns after review
- **THEN** openWallet SHALL show a dated decision receipt, keep incomplete actions visible and refresh the affected risk counts only from confirmed results.

#### Scenario: W07-05 Reconcile risk counts

- **WHEN** the reviewer filters a portfolio containing overlapping findings
- **THEN** openWallet SHALL count each visible agent once at its highest current level, explain the rule and timestamp and identify incomplete evidence separately. Allow overlapping work lists without inflating headcounts.
- **AND** The accessible summary SHALL distinguish unique affected agents from the number of findings when filters change.

#### Scenario: W07-06 Inspect the right wallet

- **WHEN** a finding links to an agent with a common display name
- **THEN** openWallet SHALL resolve the stable wallet identity and organization, show its owner and return to the originating finding. If access changed, withhold details and refresh the list.

#### Scenario: W07-07 Narrow an unused permission

- **WHEN** the reviewer compares actual use with granted scope
- **THEN** openWallet SHALL show the observation period, affected grants and dependent access before confirming removal. Cancel preserves all rights. Preserve independent in-scope grants after a confirmed change.

#### Scenario: W07-08 Review inactivity with missing records

- **WHEN** an agent has no recorded activity during part of the review period
- **THEN** openWallet SHALL display collection gaps and the last known use. Require an explicit disposition or a later review and prevent silent removal based on missing evidence.

#### Scenario: W07-09 Follow an expiry warning

- **WHEN** the owner opens a credential due for renewal
- **THEN** openWallet SHALL pass its wallet and credential identifiers to rotation review, display the actual renewal outcome on return and retain the warning while verification or retirement is outstanding.

#### Scenario: W07-10 Investigate before containment

- **WHEN** a reviewer opens an incident from the portfolio
- **THEN** openWallet SHALL show the original event and affected branch, require a separate suspension decision and distinguish a local hold from unresolved provider actions. Opening the alert alone changes nothing.

#### Scenario: W07-11 Reconcile completed reviews

- **WHEN** the reviewer returns from a decision or an interrupted action
- **THEN** openWallet SHALL show the reviewed scope, reviewer, date, result and continuing findings. Link history to the same decision and recalculate risk only from confirmed changes.

#### Scenario: W07-12 Show incomplete containment evidence

- **WHEN** an operator can see the changed composition but cannot confirm every descendant revocation
- **THEN** openWallet SHALL deny affected use, show unconfirmed descendants and keep the finding open. A changed identity record alone cannot serve as a revocation receipt.

### Requirement: W08 Security policies

openWallet SHALL version agent security policies and separate preview, monitoring and enforcement.

#### Scenario: W08-01 Draft a rule

- **WHEN** a policy owner selects scope, risk thresholds, suspension criteria, review cadence and rotation requirements
- **THEN** openWallet SHALL validate boundaries, show exact trigger conditions and exclusions and retain the active version when the draft is cancelled.

#### Scenario: W08-02 Preview impact

- **WHEN** the owner compares the draft with active rules
- **THEN** openWallet SHALL show affected agents and descendants, changed risk levels and planned review and rotation work without executing actions. A stale comparison must be refreshed.

#### Scenario: W08-03 Monitor first

- **WHEN** the owner selects observation only
- **THEN** openWallet SHALL show would-be actions separately from enforcement and change no grants, suspensions or credentials.

#### Scenario: W08-04 Enable enforcement

- **WHEN** an authorized reviewer confirms the exact current version and effective time
- **THEN** openWallet SHALL activate only the approved scope, record triggered actions against the version and show prior versions and failures. An unapproved draft cannot suspend an agent.

#### Scenario: W08-05 Draft measurable triggers

- **WHEN** an editor chooses a population and revises risk boundaries
- **THEN** openWallet SHALL show scope, exceptions, units, boundary behavior and the active comparison version. Reject overlapping or invalid thresholds. Cancel discards the draft without changing enforcement.

#### Scenario: W08-06 Separate automatic actions

- **WHEN** a draft combines suspension, review and rotation rules
- **THEN** openWallet SHALL show the trigger, target, schedule and approval conditions for each action. Identify cases that require manual action and prevent drafts from creating operational work.

#### Scenario: W08-07 Preview affected branches

- **WHEN** the operator compares risk and suspension results
- **THEN** openWallet SHALL show distinct direct matches, inherited holds, unaffected siblings and previous and proposed risk levels. A newer policy or changed population invalidates the preview.
- **AND** The preview SHALL name each affected branch and distinguish projected effects from enforced actions in text.

#### Scenario: W08-08 Inspect proposed work

- **WHEN** an editor opens projected reviews, rotations or a single agent
- **THEN** openWallet SHALL label proposed actions separately from existing work, preserve the comparison on return and avoid creating requests, holds or replacement credentials from a preview.

#### Scenario: W08-09 Observe without acting

- **WHEN** an authorized editor chooses monitor only after comparing versions
- **THEN** openWallet SHALL keep the existing enforcement version active, record hypothetical matches under the monitored version and issue no suspensions, review requests or key changes from monitoring.

#### Scenario: W08-10 Confirm the exact version

- **WHEN** the policy owner enables enforcement for current matches and future events
- **THEN** openWallet SHALL recheck authority and the comparison version, present the affected population and execute only the confirmed rules. A cancelled or stale confirmation leaves the prior version active.

#### Scenario: W08-11 Reconcile activation

- **WHEN** a triggered action fails after the policy is activated
- **THEN** openWallet SHALL identify the active version, actor, activation time, affected agents and individual action results. Preserve prior versions and route only unresolved work for follow-up.

#### Scenario: W08-12 Revalidate before enforcing

- **WHEN** an editor previews a rule and the consuming system then removes a referenced approval term
- **THEN** openWallet SHALL invalidate the comparison and prevent activation of the reviewed draft. Keep the previous policy record, deny unsupported new decisions and require a refreshed preview. Monitoring issues no grants.
- **AND** For approval terms the preview SHALL show the consuming system’s single current vocabulary, rule version and meaning. The wallet SHALL refuse absent or unknown bindings for posture-bearing grants and SHALL NOT maintain a substitute vocabulary.

### Requirement: W09 Credential rotation

openWallet SHALL distinguish an expiring credential, a verified replacement and confirmed old-key retirement.

#### Scenario: W09-01 Plan rotation

- **WHEN** an owner inspects the queue or configures a schedule
- **THEN** openWallet SHALL show credential purpose, expiry, custody and eligible automation, preview affected agents and require manual approval where policy forbids unattended changes.

#### Scenario: W09-02 Rotate deliberately

- **WHEN** a signing key owner authorizes a replacement
- **THEN** openWallet SHALL verify the new credential for its intended purpose, request separate openPass approval for linked vault changes and mark success only when required old-key retirement and rejection are confirmed.

#### Scenario: W09-03 Contain failed rotation

- **WHEN** verification fails, retirement remains pending or a credential expires
- **THEN** openWallet SHALL show the precise incomplete step, block expired or compromised credentials, never silently extend validity and route the remaining work to the responsible owner.

#### Scenario: W09-04 Inspect evidence

- **WHEN** an owner opens rotation history
- **THEN** openWallet SHALL show credential identifiers, actions, timestamps, actor and outcome without any private key or token. A retry must not duplicate a successful rotation.

#### Scenario: W09-05 Identify the credential due

- **WHEN** an owner opens an expiry warning
- **THEN** openWallet SHALL show the agent identifier, purpose, custodian, current version, exact expiry and remaining time. Keep overdue and unconfirmed retirement work visible independently.

#### Scenario: W09-06 Determine rotation eligibility

- **WHEN** an operator previews an automatic rotation rule
- **THEN** openWallet SHALL show eligible credentials, exclusions, required approvals and impact. Route unsupported or policy-restricted changes to manual review without starting them.

#### Scenario: W09-07 Bind the replacement signer

- **WHEN** the owner confirms a wallet signing key change
- **THEN** openWallet SHALL show old and proposed identifiers and verify the replacement for the same agent, purpose and permitted scope before switching. Refuse changes that expand authority.

#### Scenario: W09-08 Request separate custody approval

- **WHEN** a linked service credential is selected
- **THEN** openWallet SHALL send only a scoped review reference to openPass, require a current authorized decision and withhold cutover after cancellation, denial or expiry. Do not disclose either credential to the agent.

#### Scenario: W09-09 Prove completion

- **WHEN** the replacement is verified and in use
- **THEN** openWallet SHALL report each stage independently and mark rotation complete only after required retirement and rejection of the old credential are confirmed. Reopening an interrupted job resumes the same operation.

#### Scenario: W09-10 Distinguish failures across cutover

- **WHEN** replacement verification fails or old credential rejection is uncertain
- **THEN** openWallet SHALL keep a valid uncompromised original only before cutover and within its original lifetime. After cutover identify possible residual access and retry only outstanding retirement checks.
- **AND** The client SHALL distinguish replacement and retirement status in accessible text and return focus to the unresolved step.

#### Scenario: W09-11 Escalate a blocked credential

- **WHEN** an expired or compromised credential lacks a verified replacement
- **THEN** openWallet SHALL block use, show the responsible owner and last confirmed step and offer escalation. Never extend validity or silently return to a compromised key.

#### Scenario: W09-12 Audit a retry

- **WHEN** an owner opens a historical rotation after a retry
- **THEN** openWallet SHALL show linked attempts, actor, timestamps, version identifiers and individual outcomes. Exclude private material and avoid duplicate issuance or retirement for completed stages.

#### Scenario: W09-13 Avoid rotating twice

- **WHEN** the replacement has switched successfully but rejection of the old version is unknown
- **THEN** openWallet SHALL mark retirement pending and query only the former version. Never repeat cutover, extend an expired credential or mark retirement complete from the new key’s success. Leave unaffected keys intact on routine retirement.

### Requirement: W10 Compromised agent

openWallet SHALL contain a compromised agent and its dependent grants before selective restoration.

#### Scenario: W10-01 Contain a branch

- **WHEN** an authorized responder opens an incident and confirms suspension
- **THEN** openWallet SHALL show the affected tree, block use immediately, preserve original evidence and distinguish confirmed suspension from outstanding external actions.

#### Scenario: W10-02 Revoke and rotate

- **WHEN** the responder follows the response plan
- **THEN** openWallet SHALL revoke affected grants and derived permissions, track provider confirmations and separate wallet signing-key rotation from linked credential changes in openPass.

#### Scenario: W10-03 Restore one agent

- **WHEN** the responder reviews new identity, composition, credentials and outstanding failures
- **THEN** openWallet SHALL block restoration until checks pass. Require an explicit decision, issue only newly approved access and leave descendants suspended unless separately cleared.

#### Scenario: W10-04 Preserve the record

- **WHEN** an investigator reopens the incident
- **THEN** openWallet SHALL show the original alert, timeline, residual exposure and restoration receipt without replacing the original evidence or exposing secrets.

#### Scenario: W10-05 Contain the named branch

- **WHEN** the incident owner confirms the affected wallet and descendants
- **THEN** openWallet SHALL block their use immediately, preserve the original alert and report which wallets were held. Keep independent branches intact and identify any unconfirmed provider sessions.

#### Scenario: W10-06 Follow outstanding sign-out

- **WHEN** local grants are revoked while the provider is unavailable
- **THEN** openWallet SHALL show revoked grant references separately from the unconfirmed remote session, maintain containment and route unresolved sign-out to the responsible provider administrator.
- **AND** The status SHALL identify the unconfirmed provider session accessibly and separately from confirmed local containment.

#### Scenario: W10-07 Replace affected credentials

- **WHEN** a response plan includes signing keys and a linked service credential
- **THEN** openWallet SHALL track each custodian, authorization and retirement result independently. Require separate approval in openPass. A replacement alone leaves the incident open.

#### Scenario: W10-08 Gate recovery on evidence

- **WHEN** the operator runs recovery checks while the branch is held
- **THEN** openWallet SHALL verify current runtime identity, rejection of former keys and grants, connector state and absence of unintended inherited access. Keep restoration blocked for failed, missing or outdated evidence and identify the next check.

#### Scenario: W10-09 Restore only the selected agent

- **WHEN** all required evidence is current and an operator selects a single wallet
- **THEN** openWallet SHALL offer standby with zero permissions or review a fresh bounded grant. Require confirmation for that wallet and keep delegation off. Cancellation leaves the hold unchanged.

#### Scenario: W10-10 Retain the incident record

- **WHEN** the operator reviews the restoration receipt
- **THEN** openWallet SHALL show what resumed, which descendants remain held and which permissions remain revoked. Link the dated decision and outstanding follow-up to the preserved original evidence without exposing credential data.

#### Scenario: W10-11 Hold an unresolved branch

- **WHEN** a provider cannot confirm session termination after wallet suspension
- **THEN** openWallet SHALL show affected grants as revoked only on confirmation, keep the implicated wallets contained, track the remote exposure and require positive evidence and explicit individual restoration. Never resume descendants automatically.
- **AND** The response SHALL show dated results separately for wallet suspension, descendant revocation, provider sign-out and old credential retirement. It SHALL offer a targeted status check or provider escalation for missing confirmation.
