## Purpose

Define how openWallet handles agent requests, approvals, reviews and audit on mobile. Reviewers need a single trace from an exact request through the decision, an agent action and its subsequent review.

## ADDED Requirements

### Requirement: W11 Agent access requests

openWallet SHALL require an explicit, attributable decision for a bounded agent task.

#### Scenario: W11-01 Assess a request

- **WHEN** the holder initiates delegation or opens a verified request
- **THEN** openWallet SHALL show agent, owner, action, resource, purpose, expiry and use cap, allow narrowing or denial and refuse an unverifiable identity or request outside the holder's authority.

#### Scenario: W11-02 Exercise a grant

- **WHEN** an agent presents proof for one approved action
- **THEN** openWallet SHALL check current grant and ancestor status, proof, scope, expiry and remaining budget at use. Record the result once and refuse replay, excess scope and exhausted grants.

#### Scenario: W11-03 End access

- **WHEN** the owner revokes or a grant expires
- **THEN** openWallet SHALL reject further use including descendants, show effective status and a redacted receipt, and route alerts back to the current decision without permitting reactivation.

#### Scenario: W11-04 Verify the actual requester

- **WHEN** two requests use the same display name
- **THEN** openWallet SHALL identify the organization, wallet, owner, workload and task. Block the unverifiable sender with a safe reason and keep it separate from the verified request.

#### Scenario: W11-05 Narrow the proposed scope

- **WHEN** a reviewer changes the selected action, time or use cap
- **THEN** openWallet SHALL show the effective resource, purpose, expiry and remaining uses before approval. Reject expansion beyond the original request or reviewer authority. Denial or cancellation issues no grant.

#### Scenario: W11-06 Decide one read

- **WHEN** an active grant requires a separate confirmation for a read
- **THEN** openWallet SHALL show the exact resource and cost to the remaining budget. Verify current proof, ancestor status and limits again, consume one use at most once and leave duration unchanged. Denial permits no read.
- **AND** The confirmation SHALL give the one permitted read an accessible name and make cancellation possible without consuming a use.

#### Scenario: W11-07 Explain an attempted action

- **WHEN** an action is outside scope or has already been consumed
- **THEN** openWallet SHALL show the action, safe reason and related grant in activity, return the existing outcome for a duplicate and prevent repeated delivery or a second charge.

#### Scenario: W11-08 End current access

- **WHEN** the owner confirms revocation or the grant expires
- **THEN** openWallet SHALL show affected descendants and the effective end time. Deny further use, retain a redacted receipt and distinguish any outstanding external action from confirmed wallet revocation.

#### Scenario: W11-09 Start a fresh task

- **WHEN** an owner revisits a notification for ended access
- **THEN** openWallet SHALL authenticate before showing details, display the current outcome and offer a separate request for an eligible directory agent. Never reactivate the ended permission.

#### Scenario: W11-10 Spend a shared limit once

- **WHEN** two separately eligible children attempt to use the final permitted parent action
- **THEN** openWallet SHALL allow at most one confirmed use, bind its result to the exact reviewed operation and show exhaustion to the other child. An uncertain response cannot trigger another delivery or budget charge.

### Requirement: W12 Approval Center

openWallet SHALL keep approvals bound to a current request, authorized reviewer and exact action.

#### Scenario: W12-01 Triage at scale

- **WHEN** a reviewer groups or filters pending requests across ten categories and 200 agents
- **THEN** openWallet SHALL retain accurate distinct counts and access to the original profiles. Creating or moving a category cannot approve its requests or change reviewer rights.

#### Scenario: W12-02 Review risk and chain

- **WHEN** a reviewer opens a low-risk read, high-risk sign-in or subagent request
- **THEN** openWallet SHALL explain risk reasons, source authority, delegation chain, login selection and required verification, reject credential sharing and require a separate deliberate decision per request.

#### Scenario: W12-03 Decide once

- **WHEN** the reviewer approves or denies a live request or opens an expired decision
- **THEN** openWallet SHALL record actor, time, scope and result once, issue nothing for denial or expiry and show the prior receipt for a duplicate tap. A changed request needs fresh review.

#### Scenario: W12-04 Respond from a notification

- **WHEN** a protected alert opens a request whose parent may have been stopped
- **THEN** openWallet SHALL hide details until authentication, apply notification preferences, recheck the chain and block approval after parent revocation. Stopping a parent requires its own impact review.

#### Scenario: W12-05 Triage without changing rights

- **WHEN** a reviewer filters pending work or moves an agent to another category
- **THEN** openWallet SHALL retain distinct agent and request counts, show the same profile identifier and preserve the current selection. Moving an agent changes organization of the list only.

#### Scenario: W12-06 Review a high risk sign-in

- **WHEN** a reviewer opens a request for one service login
- **THEN** openWallet SHALL show the verified agent, origin, reason for the risk level, permitted output, lifetime and remaining review window. Route login selection to openPass and wait for its independent decision.

#### Scenario: W12-07 Separate assignment from authority

- **WHEN** a parent assigns work to another agent
- **THEN** openWallet SHALL identify both holders, the grantor and authorized reviewer. Require independent proof and a scoped grant for the child. Reject a request to share a parent credential or session.

#### Scenario: W12-08 Record a deliberate decision

- **WHEN** the reviewer approves one eligible read or denies a request
- **THEN** openWallet SHALL recheck authority and request version, record a single decision and issue at most the reviewed access. Denial issues nothing. A repeated tap retrieves the existing receipt.
- **AND** The review SHALL expose the decision and current request to assistive technology and restore focus to the matching row after the sheet closes.

#### Scenario: W12-09 Resolve an older request

- **WHEN** a reviewer opens a changed, expired or completed request
- **THEN** openWallet SHALL show current status, timestamp and actor when known. Require renewed review for changed terms, prevent decisions on ended requests and keep the original record available.

#### Scenario: W12-10 Open a private alert

- **WHEN** a request arrives while the device is locked
- **THEN** openWallet SHALL honor notification preferences, conceal identifying details and require authentication before opening the current request. No lock screen control may approve access.

#### Scenario: W12-11 Stop a parent separately

- **WHEN** a reviewer chooses to end parent access from a child request
- **THEN** openWallet SHALL show affected grants and pending descendants, require an authorized confirmation and reject any later approval under the revoked chain. Back returns without altering the request.

#### Scenario: W12-12 Create a category

- **WHEN** an operator adds a category and opens its pending list
- **THEN** openWallet SHALL validate the category within the organization and show only matching requests. Creating a category neither changes the designated reviewer nor makes a batch decision.

#### Scenario: W12-13 Prevent duplicate holder approval

- **WHEN** two keys for the same holder are presented where the assignment requires different holders
- **THEN** openWallet SHALL decline the second decision, show the remaining independent approval and reread the parent before accepting any replacement. Two devices cannot satisfy a two-holder requirement by themselves.

#### Scenario: W12-14 Refuse an unknown approval meaning

- **WHEN** a queued grant names a posture but the binding is unavailable, ambiguous or no longer contains it
- **THEN** openWallet SHALL disable approval, show why review is unavailable and offer a fresh check. Do not substitute a cached meaning. A changed request requires another explicit decision.
- **AND** A changed binding, policy or assigned reviewer SHALL invalidate the old review. A request without an approval posture SHALL still satisfy ordinary grant, chain and reviewer checks.

#### Scenario: W12-15 Show the result from both authorities

- **WHEN** a matching login is chosen but the wallet decision expires or a parent is revoked before admission
- **THEN** openWallet SHALL stop the pending task, record that broker use was not authorized and require a new current request. Display successful completion only on the corresponding broker receipt.

### Requirement: W13 Permission reviews

openWallet SHALL schedule reviews of current grants and distinguish overdue work from grant expiry.

#### Scenario: W13-01 Plan a review

- **WHEN** the owner selects a reviewer and cadence
- **THEN** openWallet SHALL show the covered grants, next due dates and original expiry. A cancelled schedule change leaves prior dates in force.

#### Scenario: W13-02 Confirm decisions

- **WHEN** an eligible reviewer examines scope, history and actual use
- **THEN** openWallet SHALL require an explicit keep, narrow or revoke decision for each selected grant, record reasons for retaining unused access and prevent stale decisions from extending or reviving grants.

#### Scenario: W13-03 Escalate overdue work

- **WHEN** a review is late, escalated early or reassigned
- **THEN** openWallet SHALL show the responsible reviewer and timeline, notify the authorized replacement once and leave access unchanged solely because the review was missed. Independent expirations still apply.

#### Scenario: W13-04 Inspect review history

- **WHEN** the owner opens a prior review
- **THEN** openWallet SHALL show reviewer, decision, effective change and unresolved provider outcomes without exposing credentials or allowing a historical approval to be replayed.

#### Scenario: W13-05 Preview future review dates

- **WHEN** a scheduler edits the interval, decision window or reminder time
- **THEN** openWallet SHALL show the time zone, next opening and deadline, covered grants and original expiries. Apply approved dates only to future reviews and retain the old schedule on cancel.

#### Scenario: W13-06 Explain unused access

- **WHEN** a reviewer compares a permission with its recent use
- **THEN** openWallet SHALL show the resource, original grant, observation window, evidence gaps and relevant history. Require a reason to retain unused access. Keep undecided permissions open.

#### Scenario: W13-07 Confirm individual decisions

- **WHEN** the reviewer submits a mixture of keep, narrow and revoke decisions
- **THEN** openWallet SHALL recheck each grant and reviewer, reject stale entries and show each confirmed result and any outstanding action. A keep decision cannot extend, revive or broaden a grant.
- **AND** Each decision SHALL have a distinct accessible label identifying the affected grant and its proposed effect.

#### Scenario: W13-08 Handle a missed deadline

- **WHEN** a review passes its due time and is reassigned
- **THEN** openWallet SHALL show reminder history, current accountable reviewer and escalation time. Prevent the former reviewer from deciding. Preserve current rights only within their independent existing limits.

#### Scenario: W13-09 Escalate before the due date

- **WHEN** a reviewer reports a conflict or inability to finish
- **THEN** openWallet SHALL require an eligible alternate and a reason, then record a single reassignment with the original deadline and one notification per intended reviewer. A cancelled escalation leaves ownership unchanged.

#### Scenario: W13-10 Read the review record

- **WHEN** an auditor opens a prior decision
- **THEN** openWallet SHALL show permitted reviewer identity, original scope, disposition, reason and effective result, including outstanding provider actions. Keep the historical decision read-only and free of credential values.

#### Scenario: W13-11 Recheck who can decide

- **WHEN** an alternate reviewer takes over while the first reviewer has a decision sheet open
- **THEN** openWallet SHALL reject the earlier reviewer’s confirmation, record one reassignment and show current ownership and the original deadline. Never renew or revive a grant through reassignment.

### Requirement: W14 Agent activity and audit

openWallet SHALL connect each exercised action to its task, acting holder, key, grant and approval chain.

#### Scenario: W14-01 Trace a delegated task

- **WHEN** an investigator opens a task and selects an action
- **THEN** openWallet SHALL show ordered parent and child events, accountable identities, key references, approval path and outcomes. Mark missing evidence explicitly rather than inferring success.

#### Scenario: W14-02 Investigate an alert

- **WHEN** a reviewer filters audit history by agent, time or result
- **THEN** openWallet SHALL open the original event, explain the alert and show permitted data categories and counts without revealing returned secrets or raw payloads.

#### Scenario: W14-03 Record a response

- **WHEN** the reviewer previews revocation and confirms a scoped response
- **THEN** openWallet SHALL show affected descendants, record the decision and effective outcome alongside findings and generate a redacted summary. Cancelling preserves evidence and changes no access.

#### Scenario: W14-04 Reconstruct one task run

- **WHEN** multiple agents performed related actions in a single task
- **THEN** openWallet SHALL group events by task and run, distinguish parent and delegated actions and retain ordered timestamps, actor and outcome. Do not merge different runs with the same name.
- **AND** The activity view SHALL preserve reading order and label each acting holder and outcome without relying on a diagram or color.

#### Scenario: W14-05 Follow grant provenance

- **WHEN** an investigator opens one blocked event
- **THEN** openWallet SHALL link the acting wallet, key reference, exact grant, approval and ancestor chain. Identify evidence gaps explicitly and return to the same event after inspecting agent history.

#### Scenario: W14-06 Find a historic event

- **WHEN** a reviewer filters by time or event identifier
- **THEN** openWallet SHALL apply the indicated time zone and authorized scope, distinguish unavailable evidence from zero results and restore filters when leaving the read-only record.

#### Scenario: W14-07 Account for returned data

- **WHEN** an alert follows a permitted read and two blocked export attempts
- **THEN** openWallet SHALL show the allowed aggregate count separately from refused row requests and distinguish unconfirmed delivery from zero data. Never display raw results, credentials or reusable sessions.

#### Scenario: W14-08 Review the response scope

- **WHEN** a reviewer chooses to revoke one branch
- **THEN** openWallet SHALL preview dependent grants, preserve unrelated branches, require current authority and record confirmed and outstanding outcomes. Cancelling leaves both authority and original evidence unchanged.

#### Scenario: W14-09 Record findings and close the review

- **WHEN** an investigator saves a conclusion and opens the summary
- **THEN** openWallet SHALL retain the original event, append reviewer, action, time and remaining exposure and show a redacted account of the run. Closing the alert does not certify an unresolved response.

#### Scenario: W14-10 Retain independent outcomes

- **WHEN** the originally admitted action completes after a hold while the external session is still uncertain
- **THEN** openWallet SHALL record its original admission, completion time, bounded result and later hold separately. Do not count it as a new authorization or mark the incident resolved from an incomplete provider receipt.
- **AND** The audit SHALL link the original event, containment, credential change and individual restore review with their independent timestamps and outcomes. A missing receipt SHALL remain visibly unresolved.
