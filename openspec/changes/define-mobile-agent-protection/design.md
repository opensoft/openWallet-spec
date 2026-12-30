## Context

A warning, a policy preview and a containment decision should lead to different outcomes for an agent and its descendants. This proposal covers 4 workflows and 67 source previews. The [index](coverage.md) preserves the original labels and destinations. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) supply the existing constraints.

## Goals / Non-Goals

Give each mobile decision an entry, a visible result and a safe way back. Preserve the release boundaries in the catalog. This proposal does not activate a platform feature, issue a credential, expand a role or change a stored record.

## Decisions

Separate observation from enforcement. Show policy version, affected agents and exceptions before enabling a rule. Track provider action, wallet authority and restoration as distinct states. Keep every delegated action attributable to its own holder. A new composition invalidates the prior grants.

### Approved design paths

| Start | Decisions and outcomes in the [acceptance scenarios](specs/mobile-agent-protection/spec.md) | Original release guidance |
| --- | --- | --- |
| [W07 Agent security](coverage.md#w07) | Prioritize agents · Review excess or inactivity · Route to response · Record outcomes | Add portfolio risk, findings and remediation after individual controls. Deep branch investigations follow delegation. |
| [W08 Security policies](coverage.md#w08) | Draft a rule · Preview impact · Monitor first · Enable enforcement | Preview affected agents, observe outcomes and confirm enforcement before automating rules. |
| [W09 Credential rotation](coverage.md#w09) | Plan rotation · Rotate deliberately · Contain failed rotation · Inspect evidence | Ship manual signing key replacement, old-key rejection and failure handling first. Add linked approvals and reminders before automation. |
| [W10 Compromised agent](coverage.md#w10) | Contain a branch · Revoke and rotate · Restore one agent · Preserve the record | Suspend one agent first. Require revocation and checked recovery. Show descendants only after branch delegation ships. |

### Navigation and return

A risk row opens the affected agent, policy or credential. Route an active incident to containment before routine rotation. The incident owns its response checklist and restoration decision. Policy preview opens affected agents without enacting a rule. Return to the filtered dashboard with outstanding actions visible.

On return, recheck the account, authority and current record before displaying protected details. An interruption never advances a decision.

- Related paths include [W04 Agent registration](../define-mobile-agent-management/coverage.md#w04), [W05 Agent directory and groups](../define-mobile-agent-management/coverage.md#w05), [W06 Subagent delegation](../define-mobile-agent-management/coverage.md#w06), [W12 Approval Center](../define-mobile-agent-oversight/coverage.md#w12), [W13 Permission reviews](../define-mobile-agent-oversight/coverage.md#w13), [W14 Agent activity and audit](../define-mobile-agent-oversight/coverage.md#w14).
- In the companion openPass catalog, see X02.

### Wallet W07 Agent security

**Design approved** · [16 previews](../../../requirements/mobile-design-catalog.md#w07-agent-security) · [Original destinations](coverage.md#w07) · [W07-01 through W07-11](specs/mobile-agent-protection/spec.md#requirement-w07-agent-security)

Open Security from the agent directory, filter the portfolio and follow one finding to its owner. Back returns to the same filter, refreshed only when results are confirmed.

**Dependencies and limits.** The active W08 version defines thresholds. Example timings are illustrative. W05 owns the agent profile, W09 rotation and W10 containment. Evidence gaps remain visible.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Reconcile risk counts](specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) | Security overview, Category filter, Risk levels | count each visible agent once at its highest current level, explain the rule and timestamp and identify incomplete evidence separately. Allow overlapping work lists without inflating headcounts. |
| [Inspect the right wallet](specs/mobile-agent-protection/spec.md#scenario-w07-06-inspect-the-right-wallet) | Agents at risk, Agent profile | resolve the stable wallet identity and organization, show its owner and return to the originating finding. If access changed, withhold details and refresh the list. |
| [Narrow an unused permission](specs/mobile-agent-protection/spec.md#scenario-w07-07-narrow-an-unused-permission) | Excessive permissions, Review permissions | show the observation period, affected grants and dependent access before confirming removal. Cancel preserves all rights. Preserve independent in-scope grants after a confirmed change. |
| [Review inactivity with missing records](specs/mobile-agent-protection/spec.md#scenario-w07-08-review-inactivity-with-missing-records) | Inactive agents, Inactivity review | display collection gaps and the last known use. Require an explicit disposition or a later review and prevent silent removal based on missing evidence. |
| [Follow an expiry warning](specs/mobile-agent-protection/spec.md#scenario-w07-09-follow-an-expiry-warning) | Expiring credentials, Renew a credential | pass its wallet and credential identifiers to rotation review, display the actual renewal outcome on return and retain the warning while verification or retirement is outstanding. |
| [Investigate before containment](specs/mobile-agent-protection/spec.md#scenario-w07-10-investigate-before-containment) | Open incidents, Investigate, Suspend a branch | show the original event and affected branch, require a separate suspension decision and distinguish a local hold from unresolved provider actions. Opening the alert alone changes nothing. |
| [Reconcile completed reviews](specs/mobile-agent-protection/spec.md#scenario-w07-11-reconcile-completed-reviews) | Review receipt, Review history | show the reviewed scope, reviewer, date, result and continuing findings. Link history to the same decision and recalculate risk only from confirmed changes. |

### Wallet W08 Security policies

**Design approved** · [18 previews](../../../requirements/mobile-design-catalog.md#w08-security-policies) · [Original destinations](coverage.md#w08) · [W08-01 through W08-11](specs/mobile-agent-protection/spec.md#requirement-w08-security-policies)

Open Security policies, edit a draft and compare it with the active version before choosing monitoring or enforcement. Return through the version receipt to policy history.

**Dependencies and limits.** W07 supplies findings, W10 tracks holds, W13 handles review work and W09 manages credentials. Thresholds and activation examples require an authorized policy owner.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Draft measurable triggers](specs/mobile-agent-protection/spec.md#scenario-w08-05-draft-measurable-triggers) | Security policies, Policy scope, Risk thresholds | show scope, exceptions, units, boundary behavior and the active comparison version. Reject overlapping or invalid thresholds. Cancel discards the draft without changing enforcement. |
| [Separate automatic actions](specs/mobile-agent-protection/spec.md#scenario-w08-06-separate-automatic-actions) | Automatic suspension, Permission reviews, Credential rotation | show the trigger, target, schedule and approval conditions for each action. Identify cases that require manual action and prevent drafts from creating operational work. |
| [Preview affected branches](specs/mobile-agent-protection/spec.md#scenario-w08-07-preview-affected-branches) | Preview impact, Affected branch, Risk changes | show distinct direct matches, inherited holds, unaffected siblings and previous and proposed risk levels. A newer policy or changed population invalidates the preview. |
| [Inspect proposed work](specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) | Review queue, Rotation queue, Agent impact | label proposed actions separately from existing work, preserve the comparison on return and avoid creating requests, holds or replacement credentials from a preview. |
| [Observe without acting](specs/mobile-agent-protection/spec.md#scenario-w08-09-observe-without-acting) | Compare versions, Activation options, Monitor only | keep the existing enforcement version active, record hypothetical matches under the monitored version and issue no suspensions, review requests or key changes from monitoring. |
| [Confirm the exact version](specs/mobile-agent-protection/spec.md#scenario-w08-10-confirm-the-exact-version) | Confirm enforcement | recheck authority and the comparison version, present the affected population and execute only the confirmed rules. A cancelled or stale confirmation leaves the prior version active. |
| [Reconcile activation](specs/mobile-agent-protection/spec.md#scenario-w08-11-reconcile-activation) | Policy receipt, Policy history | identify the active version, actor, activation time, affected agents and individual action results. Preserve prior versions and route only unresolved work for follow-up. |

### Wallet W09 Credential rotation

**Design approved** · [16 previews](../../../requirements/mobile-design-catalog.md#w09-credential-rotation) · [Original destinations](coverage.md#w09) · [W09-01 through W09-12](specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation)

Follow an expiring credential from the rotation queue to its custodian. Track replacement, verification, cutover and retirement independently and return to the same queue row.

**Dependencies and limits.** Wallet signing keys remain with their custodian. Linked credentials require openPass authorization and service confirmation. W10 retains containment during incident recovery.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Identify the credential due](specs/mobile-agent-protection/spec.md#scenario-w09-05-identify-the-credential-due) | Rotation queue, Expiring credentials | show the agent identifier, purpose, custodian, current version, exact expiry and remaining time. Keep overdue and unconfirmed retirement work visible independently. |
| [Determine rotation eligibility](specs/mobile-agent-protection/spec.md#scenario-w09-06-determine-rotation-eligibility) | Automatic rotation, Policy preview, Rotation eligibility | show eligible credentials, exclusions, required approvals and impact. Route unsupported or policy-restricted changes to manual review without starting them. |
| [Bind the replacement signer](specs/mobile-agent-protection/spec.md#scenario-w09-07-bind-the-replacement-signer) | Credential details, Rotate a signing key | show old and proposed identifiers and verify the replacement for the same agent, purpose and permitted scope before switching. Refuse changes that expand authority. |
| [Request separate custody approval](specs/mobile-agent-protection/spec.md#scenario-w09-08-request-separate-custody-approval) | Approve in openPass | send only a scoped review reference to openPass, require a current authorized decision and withhold cutover after cancellation, denial or expiry. Do not disclose either credential to the agent. |
| [Prove completion](specs/mobile-agent-protection/spec.md#scenario-w09-09-prove-completion) | Rotation in progress, Successful rotation | report each stage independently and mark rotation complete only after required retirement and rejection of the old credential are confirmed. Reopening an interrupted job resumes the same operation. |
| [Distinguish failures across cutover](specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) | Verification failed, Retirement pending | keep a valid uncompromised original only before cutover and within its original lifetime. After cutover identify possible residual access and retry only outstanding retirement checks. |
| [Escalate a blocked credential](specs/mobile-agent-protection/spec.md#scenario-w09-11-escalate-a-blocked-credential) | Expired and blocked, Escalate a failure | block use, show the responsible owner and last confirmed step and offer escalation. Never extend validity or silently return to a compromised key. |
| [Audit a retry](specs/mobile-agent-protection/spec.md#scenario-w09-12-audit-a-retry) | Rotation history, Audit record | show linked attempts, actor, timestamps, version identifiers and individual outcomes. Exclude private material and avoid duplicate issuance or retirement for completed stages. |

### Wallet W10 Compromised agent

**Design approved** · [17 previews](../../../requirements/mobile-design-catalog.md#w10-compromised-agent) · [Original destinations](coverage.md#w10) · [W10-01 through W10-10](specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent)

Open an incident from Security and follow the affected branch from suspension to recovery. Return to the incident timeline with unresolved external actions and remaining holds visible.

**Dependencies and limits.** Use W06 for descendants and W09 for rotations. External provider sign-out and linked openPass changes need their own confirmations. Recovery checks cannot release an agent to work.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Contain the named branch](specs/mobile-agent-protection/spec.md#scenario-w10-05-contain-the-named-branch) | Compromise alert, Suspend a branch, Suspension receipt | block their use immediately, preserve the original alert and report which wallets were held. Keep independent branches intact and identify any unconfirmed provider sessions. |
| [Follow outstanding sign-out](specs/mobile-agent-protection/spec.md#scenario-w10-06-follow-outstanding-sign-out) | Response plan, Revoke permissions, Provider confirmation | show revoked grant references separately from the unconfirmed remote session, maintain containment and route unresolved sign-out to the responsible provider administrator. |
| [Replace affected credentials](specs/mobile-agent-protection/spec.md#scenario-w10-07-replace-affected-credentials) | Credential rotation, Wallet signing keys, Linked openPass credential | track each custodian, authorization and retirement result independently. Require separate approval in openPass. A replacement alone leaves the incident open. |
| [Gate recovery on evidence](specs/mobile-agent-protection/spec.md#scenario-w10-08-gate-recovery-on-evidence) | Recovery checks, Checks passed, Recovery blocked | verify current runtime identity, rejection of former keys and grants, connector state and absence of unintended inherited access. Keep restoration blocked for failed, missing or outdated evidence and identify the next check. |
| [Restore only the selected agent](specs/mobile-agent-protection/spec.md#scenario-w10-09-restore-only-the-selected-agent) | Restore one agent, Review new access | offer standby with zero permissions or review a fresh bounded grant. Require confirmation for that wallet and keep delegation off. Cancellation leaves the hold unchanged. |
| [Retain the incident record](specs/mobile-agent-protection/spec.md#scenario-w10-10-retain-the-incident-record) | Restoration receipt, Incident history, Original evidence | show what resumed, which descendants remain held and which permissions remain revoked. Link the dated decision and outstanding follow-up to the preserved original evidence without exposing credential data. |

### Shared interaction rules

- Use the existing destination for a reused screen. Keep the calling workflow and back destination. Returning must not repeat a decision or count as consent.
- Keep controls and explanations readable with larger text and a screen reader. Give every icon a name and every color state a text equivalent. Restore focus after a sheet closes.
- Until submission, Back or Cancel leaves confirmed state unchanged. After a lost response, look up the decision before retrying. Show unresolved work separately from success.
- On lock or identity change, dismiss protected views, clear sensitive drafts and ignore late results for the retired context. Keep receipts and notifications free of secrets.

### W2-19 Agent identity changes

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Suspend unverifiable use and immediately revoke grants and descendants on any confirmed composition change. Require a fresh human issuance decision.

In Agent details, identify the attested workload, accountable owner, issuer and covered components. Compare the declared model version, prompt contract, tools, policy version, parameters and applicable retrieval corpus. Distinguish missing evidence from confirmed change. On drift, show the changed component and affected chain without exposing private prompts. A new verification, batch resume or automatic key rotation cannot recreate authority.

**Before qualification.** Align with the [agent profile](../../specs/openxwallet-agent-profile/spec.md) and the separate [composition drift proposal](../add-composition-drift-cascade/proposal.md). Require current attestation and independent evidence that every former grant is unusable. Record any missing revocation confirmation as outstanding work.

[W07-12 Show incomplete containment evidence](specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence)

### W2-21 Approval rules and reviewer changes

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Read approval terms from the consuming system’s one current vocabulary. Require renewed review when the binding, policy or assigned reviewer changes.

Show the source, rule version and plain-language meaning alongside the requested action. Refuse posture-bearing grants when a binding is absent or a key is unknown. Do not copy terms into an independent wallet list or invent a permissive default. A request with no posture term still must meet its ordinary authority checks. Preserve the prior policy while editing. A reminder, category change or reassignment grants no access.

**Before qualification.** The consuming system must supply an unambiguous current binding, authorized reviewer assignment and live policy revision. Compare against the [agent authority rule](../../specs/openxwallet-agent-profile/spec.md#requirement-agent-authority-is-grant-scope-not-a-parallel-vocabulary) before enforcement.

[W08-12 Revalidate before enforcing](specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing)

### W2-22 Containment and external confirmation

| Observed result | What the operator can do |
| --- | --- |
| Wallet stopped, remote session unknown | Preserve the hold. Request provider status or escalate to the provider administrator. |
| Replacement verification failed before switch | Keep the previous key only while valid and uncompromised. Retry the failed verification with an eligible replacement. |
| Switched, old credential retirement unknown | Do not switch back or create another key. Confirm rejection with the original custodian. |
| All checks confirmed | Offer an explicit, individual return to standby or new bounded access. Keep every other wallet held until its own review. |


**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Track wallet suspension, grant revocation, provider sign-out and old credential retirement independently. Keep incident recovery blocked on missing evidence.

Show one dated result per affected system. If the provider times out, say “Wallet access stopped. Provider sign-out unconfirmed.” Offer a targeted status check or escalation to the provider administrator. A routine key retirement blocks only that key if the wallet remains eligible. Compromise of the holder or confirmed composition change invalidates affected authority and descendants. Keep a private link between the original event, containment, credential change and restore review.

**Before qualification.** Each provider must report status for the correct subject, session and credential version. Require rejection of compromised keys and old grants before selective recovery. An outbound request, a new key or a closed ticket is insufficient evidence.

[W09-13 Avoid rotating twice](specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) · [W10-11 Hold an unresolved branch](specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)

## Risks / Trade-offs

Partial containment or failed retirement can leave live access. Display outstanding providers or branches and require fresh evidence before restoration.

A separate screen for every entry route would duplicate policy and allow conflicting decisions. The [coverage table](coverage.md) instead keeps route-specific checks alongside the common destination. When only part of a path is available, hide unsupported actions or explain the required capability without implying completion.

## Review before adoption

[Approved Speckit handoff](../../../specs/028-mobile-agent-protection/spec.md) · [Dependency order](../../../requirements/mobile-speckit-handoff.md#order) · [Handoff decision](tasks.md#speckit-handoff)

**openWallet · W07–W10 · 48 scenarios · Formally adopted by Brett on 2026-12-28 without exclusions**

The [agent profile](../../specs/openxwallet-agent-profile/spec.md) supplies the binding rule. The [revocation contract](../../specs/openxwallet/spec.md#requirement-revocation-propagates-through-the-chain) and [drift proposal](../add-composition-drift-cascade/specs/openxwallet-agent-profile/spec.md) control affected descendants. Routine key retirement alone leaves other eligible keys intact.

Open [W07–W10 in the adoption record](../../../requirements/mobile-spec-adoption.md#w07-w10) for the approved scope and decision. Each row applies to the full linked range. The last column gives an example of evidence to collect later.

| Workflow | Adopted rule | Future check |
| --- | --- | --- |
| [W07 Agent security](coverage.md#w07) · [W07-01…W07-12](specs/mobile-agent-protection/spec.md#requirement-w07-agent-security) | A risk finding remains open until the relevant response is evidenced. A changed identity alone cannot prove containment. | Omit descendant results and supply partial activity. Verify incomplete coverage, the remaining finding and the linked response. |
| [W08 Security policies](coverage.md#w08) · [W08-01…W08-12](specs/mobile-agent-protection/spec.md#requirement-w08-security-policies) | Preview and monitoring do not enforce rules. Activation binds a reviewed version to the consuming system’s current approval vocabulary. | Remove a term after preview and lose an activation reply. Verify rejection of stale approval and preservation of the previous policy. |
| [W09 Credential rotation](coverage.md#w09) · [W09-01…W09-13](specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation) | Routine rotation separates replacement verification, cutover and old-key rejection. A routine retirement affects only that key. | Fail before cutover, then lose retirement confirmation after a switch. Check the active signer and targeted retry without a second switch. |
| [W10 Compromised agent](coverage.md#w10) · [W10-01…W10-11](specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent) | Compromise contains the affected branch. Provider sessions, grant revocation and credential retirement need independent evidence before individual restoration. | Withhold a provider receipt, then restore one eligible agent. Verify the outstanding exposure and continued hold on descendants. |
<!-- deferred-beta:start -->

## Deferred Beta review

**openWallet · Beta 12 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Keep replacement and retirement separate.** Show the result from each custodian independently. New-key success cannot establish old-key rejection or a linked vault credential change.

On a routine rotation, show the intended purpose, replacement status and old-version status separately. In an incident, also show affected grants and provider confirmation. Keep containment active while any linked step remains unresolved.

**Dependencies.** Use the named agent and current authority from 027. Require an independent openPass decision for a linked credential. Do not substitute 013 sign-in permission, an agent signing key or a passkey link for custody approval.

**Before wider use.** Require independent verifier and retirement results for the exact versions and a scoped openPass receipt. A missing response leaves only the disputed effect open. Never repeat an already confirmed switch.

[Review all 5 combinations](../../../specs/028-mobile-agent-protection/deferred-beta.md) · [Joint decisions](../../../requirements/mobile-deferred-beta.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-beta:end -->
<!-- deferred-future:start -->

## Deferred Future review

**openWallet · Future 12 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Risk, policy preview and credential safeguards.** Count each wallet once at its highest current risk and show incomplete evidence separately. Require an independent branch decision before containment.

Compare population, conditions, exclusions and effects. Monitor first without creating work. Any enforcement review binds the exact version, population, current consumer terms, owner and time. Separate activation from each triggered result.

**Dependencies.** Use the 027 branch and grant identities. Reuse W10.2 for a scoped response, W09.1 for projected rotation and W13.1 at 029 for projected reviews. Navigation never creates work or authority.

**Before wider use.** An unavailable or unknown consumer binding blocks affected decisions. Keep prior enforcement intact after a rejected change. Do not restore descendants automatically, infer external sign-out or mark an old key retired from a successful replacement.

[Review all 57 combinations](../../../specs/028-mobile-agent-protection/deferred-future.md) · [Joint decisions](../../../requirements/mobile-deferred-future.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-future:end -->
