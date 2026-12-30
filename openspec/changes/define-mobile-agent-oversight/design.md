## Context

Reviewers need a single trace from an exact request through the decision, an agent action and its subsequent review. This proposal covers 4 workflows and 73 source previews. The [index](coverage.md) preserves the original labels and destinations. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) supply the existing constraints.

## Goals / Non-Goals

Give each mobile decision an entry, a visible result and a safe way back. Preserve the release boundaries in the catalog. This proposal does not activate a platform feature, issue a credential, expand a role or change a stored record.

## Decisions

Bind decisions to the named holder, task, action, resource and limits. Link receipts to their request and chain. Separate a pending action decision from periodic review of an existing grant. Keep every delegated action attributable to its own holder. A new composition invalidates the prior grants.

### Approved design paths

| Start | Decisions and outcomes in the [acceptance scenarios](specs/mobile-agent-oversight/spec.md) | Original release guidance |
| --- | --- | --- |
| [W11 Agent access requests](coverage.md#w11) | Assess a request · Exercise a grant · End access | Start with one verified agent and a specific action, expiry, denial, history and revocation. |
| [W12 Approval Center](coverage.md#w12) | Triage at scale · Review risk and chain · Decide once · Respond from a notification | Give owners one queue and clear receipts first. Category management and branch actions follow later. |
| [W13 Permission reviews](coverage.md#w13) | Plan a review · Confirm decisions · Escalate overdue work · Inspect review history | Start with an owner review and a visible due date. Keep access unchanged on a missed review. Add schedules, reassignment and escalation together. |
| [W14 Agent activity and audit](coverage.md#w14) | Trace a delegated task · Investigate an alert · Record a response | Keep attributable events and response actions available immediately. Delegation chains require branch support. |

### Navigation and return

An alert opens the original request in Approval Center. Resolve agent identity, risk and parent scope before a decision. The receipt links to the task timeline. Scheduled review starts from a live grant, while an investigation starts from a recorded event. Return to the corresponding queue with filters intact.

On return, recheck the account, authority and current record before displaying protected details. An interruption never advances a decision.

- Related paths include [W02 Identity and authorities](../define-mobile-wallet-workflows/coverage.md#w02), [W05 Agent directory and groups](../define-mobile-agent-management/coverage.md#w05), [W06 Subagent delegation](../define-mobile-agent-management/coverage.md#w06), [W07 Agent security](../define-mobile-agent-protection/coverage.md#w07), [W08 Security policies](../define-mobile-agent-protection/coverage.md#w08), [W10 Compromised agent](../define-mobile-agent-protection/coverage.md#w10).
- In the companion openPass catalog, see X02.

### Wallet W11 Agent access requests

**Design approved** · [16 previews](../../../requirements/mobile-design-catalog.md#w11-agent-access-requests) · [Original destinations](coverage.md#w11) · [W11-01 through W11-09](specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests)

Open a task from Approvals or begin with an approved directory agent. Return to the active grant, denial or expiry record without reopening the original decision.

**Dependencies and limits.** W04 establishes the agent, W06 supplies any ancestor chain and W12 owns routing. A notification conveys no authority. A one-action decision cannot extend an underlying grant.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Verify the actual requester](specs/mobile-agent-oversight/spec.md#scenario-w11-04-verify-the-actual-requester) | Agent access, Access request, Agent identity, Unverified request | identify the organization, wallet, owner, workload and task. Block the unverifiable sender with a safe reason and keep it separate from the verified request. |
| [Narrow the proposed scope](specs/mobile-agent-oversight/spec.md#scenario-w11-05-narrow-the-proposed-scope) | Permissions, Time & usage, Review and approve | show the effective resource, purpose, expiry and remaining uses before approval. Reject expansion beyond the original request or reviewer authority. Denial or cancellation issues no grant. |
| [Decide one read](specs/mobile-agent-oversight/spec.md#scenario-w11-06-decide-one-read) | Active access, Approve one action | show the exact resource and cost to the remaining budget. Verify current proof, ancestor status and limits again, consume one use at most once and leave duration unchanged. Denial permits no read. |
| [Explain an attempted action](specs/mobile-agent-oversight/spec.md#scenario-w11-07-explain-an-attempted-action) | Activity log, Blocked action | show the action, safe reason and related grant in activity, return the existing outcome for a duplicate and prevent repeated delivery or a second charge. |
| [End current access](specs/mobile-agent-oversight/spec.md#scenario-w11-08-end-current-access) | Revoke access, Revocation receipt, Time expired | show affected descendants and the effective end time. Deny further use, retain a redacted receipt and distinguish any outstanding external action from confirmed wallet revocation. |
| [Start a fresh task](specs/mobile-agent-oversight/spec.md#scenario-w11-09-start-a-fresh-task) | Delegate to an agent, Notifications | authenticate before showing details, display the current outcome and offer a separate request for an eligible directory agent. Never reactivate the ended permission. |

### Wallet W12 Approval Center

**Design approved** · [25 previews](../../../requirements/mobile-design-catalog.md#w12-approval-center) · [Original destinations](coverage.md#w12) · [W12-01 through W12-12](specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center)

Filter Approvals by category or agent, inspect one request and return to the original queue. A receipt opens the exact decision in history and cannot replay it.

**Dependencies and limits.** W05 owns directory records, W06 owns delegated authority and X02 owns the separate openPass login choice. Only the current assigned reviewer can decide. Sample category totals illustrate scale.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Triage without changing rights](specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) | Pending requests, 10 categories, All 200 agents, Reporting agents, Agent profile, Move to category | retain distinct agent and request counts, show the same profile identifier and preserve the current selection. Moving an agent changes organization of the list only. |
| [Review a high risk sign-in](specs/mobile-agent-oversight/spec.md#scenario-w12-06-review-a-high-risk-sign-in) | High risk sign-in, Why this risk?, Choose a login | show the verified agent, origin, reason for the risk level, permitted output, lifetime and remaining review window. Route login selection to openPass and wait for its independent decision. |
| [Separate assignment from authority](specs/mobile-agent-oversight/spec.md#scenario-w12-07-separate-assignment-from-authority) | Subagent request, Who grants access?, Credential sharing blocked | identify both holders, the grantor and authorized reviewer. Require independent proof and a scoped grant for the child. Reject a request to share a parent credential or session. |
| [Record a deliberate decision](specs/mobile-agent-oversight/spec.md#scenario-w12-08-record-a-deliberate-decision) | Low risk read, Deny a request, Approval receipt, Denial receipt | recheck authority and request version, record a single decision and issue at most the reviewed access. Denial issues nothing. A repeated tap retrieves the existing receipt. |
| [Resolve an older request](specs/mobile-agent-oversight/spec.md#scenario-w12-09-resolve-an-older-request) | Approval history, Decision details, Expired request | show current status, timestamp and actor when known. Require renewed review for changed terms, prevent decisions on ended requests and keep the original record available. |
| [Open a private alert](specs/mobile-agent-oversight/spec.md#scenario-w12-10-open-a-private-alert) | Notifications, Alert preferences, Lock screen alert | honor notification preferences, conceal identifying details and require authentication before opening the current request. No lock screen control may approve access. |
| [Stop a parent separately](specs/mobile-agent-oversight/spec.md#scenario-w12-11-stop-a-parent-separately) | Stop parent access | show affected grants and pending descendants, require an authorized confirmation and reject any later approval under the revoked chain. Back returns without altering the request. |
| [Create a category](specs/mobile-agent-oversight/spec.md#scenario-w12-12-create-a-category) | Create a category, Category approvals | validate the category within the organization and show only matching requests. Creating a category neither changes the designated reviewer nor makes a batch decision. |

### Wallet W13 Permission reviews

**Design approved** · [16 previews](../../../requirements/mobile-design-catalog.md#w13-permission-reviews) · [Original destinations](coverage.md#w13) · [W13-01 through W13-10](specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews)

Open the review inbox, inspect the next deadline and decide each permission on its current evidence. Return to the assignment or escalation receipt and review history.

**Dependencies and limits.** W08 supplies review policy, W11 the live grant and W14 the audit trail. A reminder, escalation or review date cannot reset a grant’s expiry or usage budget.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Preview future review dates](specs/mobile-agent-oversight/spec.md#scenario-w13-05-preview-future-review-dates) | Review inbox, Scheduled reviews, Review settings, Upcoming dates | show the time zone, next opening and deadline, covered grants and original expiries. Apply approved dates only to future reviews and retain the old schedule on cancel. |
| [Explain unused access](specs/mobile-agent-oversight/spec.md#scenario-w13-06-explain-unused-access) | Review access, Permission history, Keep unused access | show the resource, original grant, observation window, evidence gaps and relevant history. Require a reason to retain unused access. Keep undecided permissions open. |
| [Confirm individual decisions](specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) | Confirm decisions, Decision receipt | recheck each grant and reviewer, reject stale entries and show each confirmed result and any outstanding action. A keep decision cannot extend, revive or broaden a grant. |
| [Handle a missed deadline](specs/mobile-agent-oversight/spec.md#scenario-w13-08-handle-a-missed-deadline) | Overdue reviews, Escalation timeline, Assigned to another reviewer | show reminder history, current accountable reviewer and escalation time. Prevent the former reviewer from deciding. Preserve current rights only within their independent existing limits. |
| [Escalate before the due date](specs/mobile-agent-oversight/spec.md#scenario-w13-09-escalate-before-the-due-date) | Escalate early, Escalation receipt | require an eligible alternate and a reason, then record a single reassignment with the original deadline and one notification per intended reviewer. A cancelled escalation leaves ownership unchanged. |
| [Read the review record](specs/mobile-agent-oversight/spec.md#scenario-w13-10-read-the-review-record) | Review history, Audit record | show permitted reviewer identity, original scope, disposition, reason and effective result, including outstanding provider actions. Keep the historical decision read-only and free of credential values. |

### Wallet W14 Agent activity and audit

**Design approved** · [16 previews](../../../requirements/mobile-design-catalog.md#w14-agent-activity-and-audit) · [Original destinations](coverage.md#w14) · [W14-01 through W14-09](specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit)

Open Activity, choose a task run and trace an event through its approvals. Return from a security response to the original event and a redacted summary.

**Dependencies and limits.** W06 supplies the delegation chain, W10 handles incident containment and W11 records bounded decisions. A summary is limited to evidence the reviewer can currently access.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Reconstruct one task run](specs/mobile-agent-oversight/spec.md#scenario-w14-04-reconstruct-one-task-run) | Agent activity, Delegated tasks, All task actions | group events by task and run, distinguish parent and delegated actions and retain ordered timestamps, actor and outcome. Do not merge different runs with the same name. |
| [Follow grant provenance](specs/mobile-agent-oversight/spec.md#scenario-w14-05-follow-grant-provenance) | Event details, Approval chain, Agent history | link the acting wallet, key reference, exact grant, approval and ancestor chain. Identify evidence gaps explicitly and return to the same event after inspecting agent history. |
| [Find a historic event](specs/mobile-agent-oversight/spec.md#scenario-w14-06-find-a-historic-event) | Audit history, Find an event | apply the indicated time zone and authorized scope, distinguish unavailable evidence from zero results and restore filters when leaving the read-only record. |
| [Account for returned data](specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) | Security alerts, Investigate an alert, Data returned | show the allowed aggregate count separately from refused row requests and distinguish unconfirmed delivery from zero data. Never display raw results, credentials or reusable sessions. |
| [Review the response scope](specs/mobile-agent-oversight/spec.md#scenario-w14-08-review-the-response-scope) | Choose a response, Revocation preview, Access revoked | preview dependent grants, preserve unrelated branches, require current authority and record confirmed and outstanding outcomes. Cancelling leaves both authority and original evidence unchanged. |
| [Record findings and close the review](specs/mobile-agent-oversight/spec.md#scenario-w14-09-record-findings-and-close-the-review) | Record findings, Audit summary | retain the original event, append reviewer, action, time and remaining exposure and show a redacted account of the run. Closing the alert does not certify an unresolved response. |

### Shared interaction rules

- Use the existing destination for a reused screen. Keep the calling workflow and back destination. Returning must not repeat a decision or count as consent.
- Keep controls and explanations readable with larger text and a screen reader. Give every icon a name and every color state a text equivalent. Restore focus after a sheet closes.
- Until submission, Back or Cancel leaves confirmed state unchanged. After a lost response, look up the decision before retrying. Show unresolved work separately from success.
- On lock or identity change, dismiss protected views, clear sensitive drafts and ignore late results for the retired context. Keep receipts and notifications free of secrets.

### W2-20 Delegation and live limits

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Recheck the complete grant chain when approving and using a task. Make the last remaining use available only once across descendants.

The assignment preview compares action, resource, audience, purpose, expiry, remaining uses, required distinct holders and depth at each hop. Keep onward delegation off unless expressly granted. Enforce the narrowest terms, charge the shared ancestor budget once and deny use if a link cannot be checked. Show which restriction stopped the task. A task description cannot convey a key or a parent session.

**Before qualification.** Require current chain, holder, custody, revocation and budget decisions from the consuming authority. An offline or cached tree can explain history but cannot authorize a new action.

[W11-10 Spend a shared limit once](specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-13 Prevent duplicate holder approval](specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval)

### W2-21 Approval rules and reviewer changes

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Read approval terms from the consuming system’s one current vocabulary. Require renewed review when the binding, policy or assigned reviewer changes.

Show the source, rule version and plain-language meaning alongside the requested action. Refuse posture-bearing grants when a binding is absent or a key is unknown. Do not copy terms into an independent wallet list or invent a permissive default. A request with no posture term still must meet its ordinary authority checks. Preserve the prior policy while editing. A reminder, category change or reassignment grants no access.

**Before qualification.** The consuming system must supply an unambiguous current binding, authorized reviewer assignment and live policy revision. Compare against the [agent authority rule](../../specs/openxwallet-agent-profile/spec.md#requirement-agent-authority-is-grant-scope-not-a-parallel-vocabulary) before enforcement.

[W12-14 Refuse an unknown approval meaning](specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [W13-11 Recheck who can decide](specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)

### W2-22 Containment and external confirmation

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Track wallet suspension, grant revocation, provider sign-out and old credential retirement independently. Keep incident recovery blocked on missing evidence.

Show one dated result per affected system. If the provider times out, say “Wallet access stopped. Provider sign-out unconfirmed.” Offer a targeted status check or escalation to the provider administrator. A routine key retirement blocks only that key if the wallet remains eligible. Compromise of the holder or confirmed composition change invalidates affected authority and descendants. Keep a private link between the original event, containment, credential change and restore review.

**Before qualification.** Each provider must report status for the correct subject, session and credential version. Require rejection of compromised keys and old grants before selective recovery. An outbound request, a new key or a closed ticket is insufficient evidence.

[W14-10 Retain independent outcomes](specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes)

### W2-24 Independent agent sign-in decisions

Coordinate with openPass X02-12 and X02-13. Check wallet authority at review and again before admission. A refusal before admission differs from an operation admitted before revocation. For the latter, close further use immediately and reconcile the admitted result without repeating the dispatch.

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Allow one enrolled broker operation only when the wallet grant and an independent openPass decision still match. Keep the sign-in unavailable otherwise.

The reviewer sees the verified workload, task, destination, login label, operation, time and use limit, output and current restrictions. The agent never receives a password, code, cookie, browser control or reusable session. Require a live issuer grant, fresh proof for this request, valid ancestry, an eligible enrolled item and a fixed supported connector. The example report is illustrative. A login in a human vault alone cannot authorize agent use. Close both review sheets on denial, expiry or scope change.

**Before qualification.** Confirm an explicitly admitted connector, bounded output and authoritative revocation for the exact operation. The existing narrow staging operation does not establish general website sign-in support. Absent support, show “Agent sign-in unavailable” and retain independent human vault access.

[W12-15 Show the result from both authorities](specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities)

## Risks / Trade-offs

A stale alert can prompt a duplicate decision. Resolve the current request and reviewer eligibility before confirming, then show the recorded outcome.

A separate screen for every entry route would duplicate policy and allow conflicting decisions. The [coverage table](coverage.md) instead keeps route-specific checks alongside the common destination. When only part of a path is available, hide unsupported actions or explain the required capability without implying completion.

## Review before adoption

[Approved Speckit handoff](../../../specs/029-mobile-agent-oversight/spec.md) · [Dependency order](../../../requirements/mobile-speckit-handoff.md#order) · [Handoff decision](tasks.md#speckit-handoff)

**openWallet · W11–W14 · 46 scenarios · Formally adopted by Brett on 2026-12-28 without exclusions**

Apply the [wallet grant chain](../../specs/openxwallet/spec.md) and the [agent profile](../../specs/openxwallet-agent-profile/spec.md) at decision and use. W06 supplies delegation limits, W08 the effective policy and W10 the containment decision. X02 remains independently authorized by openPass even after W12 approval.

Open [W11–W14 in the adoption record](../../../requirements/mobile-spec-adoption.md#w11-w14) for the approved scope and decision. Each row applies to the full linked range. The last column gives an example of evidence to collect later.

| Workflow | Adopted rule | Future check |
| --- | --- | --- |
| [W11 Agent access requests](coverage.md#w11) · [W11-01…W11-10](specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests) | An attributable grant bounds the task. Descendants share the remaining ancestor uses and must present current proof. | Race two children for the final use and lose the winning response. Check one admission, one charge and no repeated delivery. |
| [W12 Approval Center](coverage.md#w12) · [W12-01…W12-15](specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center) | One current reviewer decides the exact request under the current policy. A wallet approval alone cannot admit a broker action. | Use two keys for one holder, change an approval term and revoke a parent before admission. Verify denial and both products’ receipts. |
| [W13 Permission reviews](coverage.md#w13) · [W13-01…W13-11](specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews) | Review scheduling and reviewer assignment are distinct from grant validity. An overdue review never renews a grant. | Reassign an open review, attempt the former reviewer’s decision and cross expiry. Check the original deadline and single current owner. |
| [W14 Agent activity and audit](coverage.md#w14) · [W14-01…W14-10](specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit) | Audit attributes activity to the acting key, holder and chain. Admission, completion and later containment remain independently visible. | Complete an admitted operation after a hold. Compare time, bounded output, later denial and missing provider confirmation without raw data. |
<!-- deferred-beta:start -->

## Deferred Beta review

**openWallet · Beta 13 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Review requests without changing authority.** Make risk, reviewer authority and the independent broker result visible for one request at a time. Categories organize work and never grant access.

For a high-risk sign-in, show the verified caller, risk reason, destination, allowed result and time left. Authenticate before opening a private alert. A separate login picker belongs to openPass. Keep an unverified or superseded decision unavailable.

**Dependencies.** Require 026 holder evidence, 027 identity and permissions, and 028 current containment. Preserve W06-12 for child eligibility. W12.3 reuses W05.2 for directory review. W12.9 points forward to X02.3 and supplies no broker result.

**Before wider use.** Require current binding, reviewer eligibility, independent holder count, full ancestor status and a use receipt. Category changes, child delegation, new enrollment and broker dispatch remain outside delivery.

[Review all 25 combinations](../../../specs/029-mobile-agent-oversight/deferred-beta.md) · [Joint decisions](../../../requirements/mobile-deferred-beta.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-beta:end -->
<!-- deferred-future:start -->

## Deferred Future review

**openWallet · Future 13 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Independent decisions and accountable review.** Categories only arrange pending work. Review one request at a time. Count holders rather than devices. Reassignment changes who may decide, never the grant or its deadline.

Separate a child request from stopping the parent. Return pending and denied assignments to their original rows. For review scheduling compare future dates with current grant expiry. Trace each run to safe evidence, including blocked and late results.

**Dependencies.** Revalidate the 026 holder, 027 ancestry and 028 consumer vocabulary. W12.1, W12.14 and W13.1 receive scoped references only. The final 013 check requires a separate openPass decision for the same operation.

**Before wider use.** Block a stale reviewer or unknown term. Two attempts for a final shared use require a single authoritative admission. An uncertain result remains unresolved until reconciled. No automatic replay, credential disclosure or expiry extension.

[Review all 37 combinations](../../../specs/029-mobile-agent-oversight/deferred-future.md) · [Joint decisions](../../../requirements/mobile-deferred-future.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-future:end -->
