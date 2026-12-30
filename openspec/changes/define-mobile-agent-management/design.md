## Context

An owner managing hundreds of agents must be able to tell which identity acts and why it has permission. This proposal covers 3 workflows and 54 source previews. The [index](coverage.md) preserves the original labels and destinations. [Wallet core](../../specs/openxwallet/spec.md) and [agent profile](../../specs/openxwallet-agent-profile/spec.md) supply the existing constraints.

## Goals / Non-Goals

Give each mobile decision an entry, a visible result and a safe way back. Preserve the release boundaries in the catalog. This proposal does not activate a platform feature, issue a credential, expand a role or change a stored record.

## Decisions

Assign each holder its own identity and composition. Treat categories as navigation, groups as policy scope and grants as the source of authority. Preview the affected branch before acting. Keep every delegated action attributable to its own holder. A new composition invalidates the prior grants.

### Approved design paths

| Start | Decisions and outcomes in the [acceptance scenarios](specs/mobile-agent-management/spec.md) | Original release guidance |
| --- | --- | --- |
| [W04 Agent registration](coverage.md#w04) | Verify agent identity · Establish custody · Grant limited use · Change stewardship | Require an identified owner on creation. Start with the registering owner. Add invitations, transfers and linked sign-in later. |
| [W05 Agent directory and groups](coverage.md#w05) | Navigate a large directory · Change membership · Explain an action · Suspend selectively | Make individual agents and their effective grants visible first. Add categories before policy inheritance and bulk operations. |
| [W06 Subagent delegation](coverage.md#w06) | Assign a child · Reject an invalid branch · Decide a request · Withdraw delegated access | Wait for reliable branch revocation, depth checks and separate identities. Never share a parent credential. |

### Navigation and return

Choose an agent from the directory or register a new one. Open its identity and owner before granting scope. Inspect membership changes in the group preview. Follow a delegation edge to review the narrower child scope and return to the same branch after a decision.

On return, recheck the account, authority and current record before displaying protected details. An interruption never advances a decision.

- Related paths include [W02 Identity and authorities](../define-mobile-wallet-workflows/coverage.md#w02), [W07 Agent security](../define-mobile-agent-protection/coverage.md#w07), [W08 Security policies](../define-mobile-agent-protection/coverage.md#w08), [W11 Agent access requests](../define-mobile-agent-oversight/coverage.md#w11), [W12 Approval Center](../define-mobile-agent-oversight/coverage.md#w12), [W14 Agent activity and audit](../define-mobile-agent-oversight/coverage.md#w14).
- In the companion openPass catalog, see X02.

### Wallet W04 Agent registration

**Design approved** · [19 previews](../../../requirements/mobile-design-catalog.md#w04-agent-registration) · [Original destinations](coverage.md#w04) · [W04-01 through W04-12](specs/mobile-agent-management/spec.md#requirement-w04-agent-registration)

Start in Agents and choose Register an agent for a named organization. Return to the directory with the wallet status, named owner and next permitted step.

**Dependencies and limits.** Use the existing agent profile and its runtime vocabulary binding. Issuer evidence, workload key control and accountable owner acceptance are prerequisites. W06 covers descendants and X02 covers a separate sign-in decision.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Identify a registered workload](specs/mobile-agent-management/spec.md#scenario-w04-05-identify-a-registered-workload) | Agent wallets, Register an agent | show only eligible workloads, their distinct source identifiers and existing registrations. Route a duplicate to its existing record. Back leaves the directory unchanged. |
| [Compare the full declared composition](specs/mobile-agent-management/spec.md#scenario-w04-06-compare-the-full-declared-composition) | Verify identity, Identity verified, Identity mismatch | check the issuer, workload and attested hash against the declared model, prompt contract, tools, policy, parameters and applicable retrieval corpus. Reject a missing component set, stale proof or mismatch and show what needs reverification. |
| [Establish accountability](specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) | Assign an owner, Owner invitation | keep setup pending until the intended person accepts the named workload and custody arrangement. A decline, cancellation or expiry returns to selection with no usable wallet. |
| [Create exactly one wallet](specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) | Create wallet, New wallet, Wallet credentials | recheck eligibility, resolve retries against the existing result and display the wallet identifier, key custodian and zero permissions. Keep private credentials inside their custody boundary. |
| [Review a limited grant](specs/mobile-agent-management/spec.md#scenario-w04-09-review-a-limited-grant) | Manage permissions, Set limits, Review a grant | show action, resource, duration, use count and onward delegation limits together. Validate any approval posture against the consuming layer’s one live binding. Refuse missing bindings for posture terms, unknown keys or stale scope. |
| [Trace a linked request](specs/mobile-agent-management/spec.md#scenario-w04-10-trace-a-linked-request) | openPass sign-in, Activity | show the agent, service and grant reference, require the independent broker decision and distinguish denial, pending and verified completion in activity. Never give the agent a human credential. |
| [Change the accountable owner](specs/mobile-agent-management/spec.md#scenario-w04-11-change-the-accountable-owner) | Transfer ownership | preserve the wallet identity, managed key and history, end existing permissions including descendants and require fresh grants. A pending or cancelled request leaves the original owner responsible. |
| [Explain loss of authority](specs/mobile-agent-management/spec.md#scenario-w04-12-explain-loss-of-authority) | Revoke permission, Suspended wallet, Agent’s view | deny affected use immediately, invalidate derived grants and expose only safe status and references to the agent. A composition change revokes all grants immediately and requires new verification and issuance. |

### Wallet W05 Agent directory and groups

**Design approved** · [19 previews](../../../requirements/mobile-design-catalog.md#w05-agent-directory-and-groups) · [Original destinations](coverage.md#w05) · [W05-01 through W05-11](specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups)

Browse Agents by organization, category, status or group and return from a detail view to the same filtered list. Follow a policy change through impact review, action history and recovery.

**Dependencies and limits.** Group policies constrain current grants. The live wallet and assignment records decide eligibility. W04 owns identity checks and W06 owns revocation through a delegation chain.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Find a specific agent](specs/mobile-agent-management/spec.md#scenario-w05-05-find-a-specific-agent) | Agent overview, All agents, Agent details | count each matching wallet once, retain filters on return and distinguish no matches from an unavailable directory. Show owner and wallet identifier before any action. |
| [Inspect overlapping groups](specs/mobile-agent-management/spec.md#scenario-w05-06-inspect-overlapping-groups) | Agent groups, Group details | show named memberships and their policy sources separately from labels. Renaming a category or removing a label leaves the effective permissions unchanged. |
| [Preview roster changes](specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) | New group, Choose members, Membership impact | show named additions, removals and per-agent changes, including restrictions that survive through other groups. Recheck the roster version at confirmation and return to preview if it changed. |
| [Compare a policy revision](specs/mobile-agent-management/spec.md#scenario-w05-08-compare-a-policy-revision) | Shared policies, Edit a policy, Policy impact | show the old and proposed terms, distinct affected groups and wallets and each grant that would end. Apply only the reviewed version. Relaxing a rule issues no new grants. |
| [Explain a refused export](specs/mobile-agent-management/spec.md#scenario-w05-09-explain-a-refused-export) | Effective permissions, Activity feed, Blocked export | identify the exact resource, grant, restricting policy version and decision time without exposing the payload. Return to the same event after inspecting effective permissions. |
| [Contain a selected set](specs/mobile-agent-management/spec.md#scenario-w05-10-contain-a-selected-set) | Select agents, Suspend a group, Suspension receipt | name affected wallets and derived access before confirmation. Report confirmed, pending and failed holds separately and reconcile unknown results before retrying. Leave unselected wallets intact. |
| [Lift a hold safely](specs/mobile-agent-management/spec.md#scenario-w05-11-lift-a-hold-safely) | Lift a suspension, Reverify an agent | verify the current workload and key again, retain other applicable holds and show the remaining restrictions. Failed verification leaves the hold in place. Revoked grants require new issuance. |

### Wallet W06 Subagent delegation

**Design approved** · [16 previews](../../../requirements/mobile-design-catalog.md#w06-subagent-delegation) · [Original destinations](coverage.md#w06) · [W06-01 through W06-11](specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation)

Open an agent’s delegation tree, select a parent and assign a narrower task to one verified child. Return from request review or revocation to the relevant branch and its activity.

**Dependencies and limits.** Use W04 identities and the W12 request queue. Live ancestor grants, depth and independent holder rules govern every assignment and exercise. A cached tree alone cannot authorize use.

| Decision | Views | Expected outcome |
| --- | --- | --- |
| [Choose a distinct child](specs/mobile-agent-management/spec.md#scenario-w06-05-choose-a-distinct-child) | Delegation tree, Assign a subagent | show the ordered ancestor chain, approved wallets and verification state. Reject reuse of an ancestor, self-assignment or an unverified identity without changing the tree. |
| [Constrain the assignment](specs/mobile-agent-management/spec.md#scenario-w06-06-constrain-the-assignment) | Permissions, Further delegation, Review assignment | compare actions, resources, expiry, use budget and delegation rights against every ancestor. Reject broader scope or missing delegation rights. Default onward delegation off and require a separate child proof. |
| [Count remaining handoffs](specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) | Delegation depth | allow at most one further level with zero remaining depth for that child. Reject another hop and preview any dependent grants and requests before tightening the rule. |
| [Decide the pending task](specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) | Pending requests, Review a request, Deny a request | show parent, child and task together, enforce distinct-holder policy and reread live scope. Denial closes the same request without a grant. A stale or previously handled request shows its current outcome. |
| [Use a child grant](specs/mobile-agent-management/spec.md#scenario-w06-09-use-a-child-grant) | Approved access, Manage a branch | require the child’s own fresh proof and current ancestor authority, enforce the shared remaining limits and show the source chain. Never copy the parent’s session or key. |
| [Limit revocation to the chosen scope](specs/mobile-agent-management/spec.md#scenario-w06-10-limit-revocation-to-the-chosen-scope) | Revoke a branch, Revoke all delegations, Access removed | preview descendants and pending requests, then invalidate every affected derived grant immediately and prevent pending approvals from restoring access. Preserve the parent’s own grant and unrelated branches outside the selection. |
| [Trace a blocked descendant](specs/mobile-agent-management/spec.md#scenario-w06-11-trace-a-blocked-descendant) | Activity history, Blocked request | refuse use, identify the invalidating ancestor and record a safe linked result. Returning to the tree shows the affected branch inactive and requires fresh eligible grants. |

### Shared interaction rules

- Use the existing destination for a reused screen. Keep the calling workflow and back destination. Returning must not repeat a decision or count as consent.
- Keep controls and explanations readable with larger text and a screen reader. Give every icon a name and every color state a text equivalent. Restore focus after a sheet closes.
- Until submission, Back or Cancel leaves confirmed state unchanged. After a lost response, look up the decision before retrying. Show unresolved work separately from success.
- On lock or identity change, dismiss protected views, clear sensitive drafts and ignore late results for the retired context. Keep receipts and notifications free of secrets.

### W2-19 Agent identity changes

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Suspend unverifiable use and immediately revoke grants and descendants on any confirmed composition change. Require a fresh human issuance decision.

In Agent details, identify the attested workload, accountable owner, issuer and covered components. Compare the declared model version, prompt contract, tools, policy version, parameters and applicable retrieval corpus. Distinguish missing evidence from confirmed change. On drift, show the changed component and affected chain without exposing private prompts. A new verification, batch resume or automatic key rotation cannot recreate authority.

**Before qualification.** Align with the [agent profile](../../specs/openxwallet-agent-profile/spec.md) and the separate [composition drift proposal](../add-composition-drift-cascade/proposal.md). Require current attestation and independent evidence that every former grant is unusable. Record any missing revocation confirmation as outstanding work.

[W04-13 Distinguish missing proof from drift](specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · [W05-12 Require human issuance after drift](specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift)

### W2-20 Delegation and live limits

Use [revocation through the chain](../../specs/openxwallet/spec.md#requirement-revocation-propagates-through-the-chain) together with the [distinct-holder constraint](../../specs/openxwallet/spec.md#requirement-distinct-holder-constraints-are-expressible). Account for uses across all affected descendants. A separate key is still the same holder.

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Recheck the complete grant chain when approving and using a task. Make the last remaining use available only once across descendants.

The assignment preview compares action, resource, audience, purpose, expiry, remaining uses, required distinct holders and depth at each hop. Keep onward delegation off unless expressly granted. Enforce the narrowest terms, charge the shared ancestor budget once and deny use if a link cannot be checked. Show which restriction stopped the task. A task description cannot convey a key or a parent session.

**Before qualification.** Require current chain, holder, custody, revocation and budget decisions from the consuming authority. An offline or cached tree can explain history but cannot authorize a new action.

[W06-12 Reject an unavailable ancestor](specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor)

### W2-24 Independent agent sign-in decisions

Coordinate with openPass X02-12 and X02-13. Check wallet authority at review and again before admission. A refusal before admission differs from an operation admitted before revocation. For the latter, close further use immediately and reconcile the admitted result without repeating the dispatch.

**Design approved in [wave two](../../../requirements/mobile-design-catalog.md#dependencies-for-wave-two).** Allow one enrolled broker operation only when the wallet grant and an independent openPass decision still match. Keep the sign-in unavailable otherwise.

The reviewer sees the verified workload, task, destination, login label, operation, time and use limit, output and current restrictions. The agent never receives a password, code, cookie, browser control or reusable session. Require a live issuer grant, fresh proof for this request, valid ancestry, an eligible enrolled item and a fixed supported connector. The example report is illustrative. A login in a human vault alone cannot authorize agent use. Close both review sheets on denial, expiry or scope change.

**Before qualification.** Confirm an explicitly admitted connector, bounded output and authoritative revocation for the exact operation. The existing narrow staging operation does not establish general website sign-in support. Absent support, show “Agent sign-in unavailable” and retain independent human vault access.

[W04-14 Request the independent broker decision](specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision)

## Risks / Trade-offs

Moving an agent between groups may silently broaden access. Show the effective differences, require explicit grants for any expansion and invalidate authority on composition change.

A separate screen for every entry route would duplicate policy and allow conflicting decisions. The [coverage table](coverage.md) instead keeps route-specific checks alongside the common destination. When only part of a path is available, hide unsupported actions or explain the required capability without implying completion.

## Review before adoption

[Approved Speckit handoff](../../../specs/027-mobile-agent-management/spec.md) · [Dependency order](../../../requirements/mobile-speckit-handoff.md#order) · [Handoff decision](tasks.md#speckit-handoff)

**openWallet · W04–W06 · 38 scenarios · Formally adopted by Brett on 2026-12-28 without exclusions**

Apply the [agent profile](../../specs/openxwallet-agent-profile/spec.md) and [core grant chain](../../specs/openxwallet/spec.md). [Drift propagation](../add-composition-drift-cascade/specs/openxwallet/spec.md) preserves the distinction between absent evidence and confirmed change. [Possession proof](../add-challenge-proof-runtime/specs/wallet-challenge-proof/spec.md) cannot create an agent grant or authorize X02.

Open [W04–W06 in the adoption record](../../../requirements/mobile-spec-adoption.md#w04-w06) for the approved scope and decision. Each row applies to the full linked range. The last column gives an example of evidence to collect later.

| Workflow | Adopted rule | Future check |
| --- | --- | --- |
| [W04 Agent registration](coverage.md#w04) · [W04-01…W04-14](specs/mobile-agent-management/spec.md#requirement-w04-agent-registration) | A verified workload and named owner establish an agent identity without granting use. Unverifiable composition blocks use. Confirmed drift revokes the entire derived chain. | Withhold a component and then change one. Verify the distinct reasons, descendant denials and requirement for fresh human issuance. |
| [W05 Agent directory and groups](coverage.md#w05) · [W05-01…W05-12](specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups) | Group organization and resumption cannot restore an invalid grant. Current limits and holds apply to each agent. | Overlap two groups, suspend one member and change its composition. Check the preview, effective limits and unchanged unrelated wallets. |
| [W06 Subagent delegation](coverage.md#w06) · [W06-01…W06-12](specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation) | Each child needs a distinct eligible holder and an attenuated grant. Every ancestor limits use, expiry and further delegation. | Exhaust the final hop, change a parent and make a chain check unavailable. Compare the affected branch and the live remaining budget. |
<!-- deferred-beta:start -->

## Deferred Beta review

**openWallet · Beta 11 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Review the agent, group and policy source.** Keep an agent’s directory labels separate from effective membership. A permission or directory entry in openWallet cannot approve an openPass sign-in.

Use a fictional reporting agent in overlapping groups. Preview additions, removals and unchanged restrictions by agent. For a blocked export, return to the exact event after inspecting the governing rule. A sign-in request can carry only a scoped reference.

**Dependencies.** Require 026 holder authority and a current agent declaration. Recheck the original composition before any handoff to 013. Access stays unavailable when composition is unknown. A confirmed change invalidates the affected chain.

**Before wider use.** Require an authoritative roster version and current effective policy. Keep category labels independent of group membership and issuer grants. No live broker request, group change or payload disclosure is selected.

[Review all 15 combinations](../../../specs/027-mobile-agent-management/deferred-beta.md) · [Joint decisions](../../../requirements/mobile-deferred-beta.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-beta:end -->
<!-- deferred-future:start -->

## Deferred Future review

**openWallet · Future 11 · Design approved by Brett · Delivery deferred · 2026-12-29**

**Group restrictions and narrower child authority.** Separate roster edits, shared policy, targeted suspension and individual delegation. Show the source and resulting limits per agent. Suspending or resuming a group never issues grants.

For a child, show the full ordered parent chain. Require the narrowest live actions, resources, purpose, audience, expiry and remaining shared uses at decision and use. A new hop spends depth. Default onward delegation to off.

**Dependencies.** Use the 026 holder and identity checks. Keep a distinct child proof. Route pending and denied decisions to the existing 029 queue without carrying an approval. Group policy does not authorize an openPass login.

**Before wider use.** On uncertain ancestry refuse use pending a live check. Confirmed drift or revocation invalidates derived authority. Reissue only for verified identities through a named human. Preserve other branches and never copy a session or key.

[Review all 60 combinations](../../../specs/027-mobile-agent-management/deferred-future.md) · [Joint decisions](../../../requirements/mobile-deferred-future.md#decisions) · [Source coverage](coverage.md)

The examples refine existing scenarios. They leave the selected clients, acceptance counts and implementation tasks unchanged.

<!-- deferred-future:end -->
