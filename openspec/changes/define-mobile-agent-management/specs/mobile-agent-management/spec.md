## Purpose

Define how openWallet handles agent identities, groups and delegation on mobile. An owner managing hundreds of agents must be able to tell which identity acts and why it has permission.

## ADDED Requirements

### Requirement: W04 Agent registration

openWallet SHALL register a distinct agent wallet only for a verified composition and an accountable owner.

#### Scenario: W04-01 Verify agent identity

- **WHEN** an administrator starts registration
- **THEN** openWallet SHALL compare attested identity and declared composition including the covered components, show mismatches and prevent registration on missing or conflicting evidence.

#### Scenario: W04-02 Establish custody

- **WHEN** the registering owner accepts responsibility or a named successor accepts an invitation
- **THEN** openWallet SHALL show owner and key custody, create one agent identity, expose only safe identifiers in its view and issue no implicit grants or human signing credentials.

#### Scenario: W04-03 Grant limited use

- **WHEN** the owner reviews proposed permissions
- **THEN** openWallet SHALL show action, resource, time and use limits, reject approval terms outside the declared vocabulary, require an explicit in-scope grant and route a linked sign-in through independent openPass authorization. Record the result.

#### Scenario: W04-04 Change stewardship

- **WHEN** an owner transfers responsibility, revokes permission or suspends the agent
- **THEN** openWallet SHALL keep the current owner until acceptance, reassess affected grants and deny suspended use. Any composition change immediately invalidates existing grants and their descendants.

#### Scenario: W04-05 Identify a registered workload

- **WHEN** the operator names Weekly Brief and chooses an organization and environment
- **THEN** openWallet SHALL show only eligible workloads, their distinct source identifiers and existing registrations. Route a duplicate to its existing record. Back leaves the directory unchanged.

#### Scenario: W04-06 Compare the full declared composition

- **WHEN** a workload presents fresh proof of key control
- **THEN** openWallet SHALL check the issuer, workload and attested hash against the declared model, prompt contract, tools, policy, parameters and applicable retrieval corpus. Reject a missing component set, stale proof or mismatch and show what needs reverification.
- **AND** The review SHALL name the missing or changed component in accessible text without disclosing private prompts.

#### Scenario: W04-07 Establish accountability

- **WHEN** an operator chooses another eligible owner
- **THEN** openWallet SHALL keep setup pending until the intended person accepts the named workload and custody arrangement. A decline, cancellation or expiry returns to selection with no usable wallet.

#### Scenario: W04-08 Create exactly one wallet

- **WHEN** the verified owner confirms the proposed identity and signer
- **THEN** openWallet SHALL recheck eligibility, resolve retries against the existing result and display the wallet identifier, key custodian and zero permissions. Keep private credentials inside their custody boundary.

#### Scenario: W04-09 Review a limited grant

- **WHEN** the owner proposes access to a named resource
- **THEN** openWallet SHALL show action, resource, duration, use count and onward delegation limits together. Validate any approval posture against the consuming layer’s one live binding. Refuse missing bindings for posture terms, unknown keys or stale scope.

#### Scenario: W04-10 Trace a linked request

- **WHEN** an agent asks to sign in through openPass
- **THEN** openWallet SHALL show the agent, service and grant reference, require the independent broker decision and distinguish denial, pending and verified completion in activity. Never give the agent a human credential.

#### Scenario: W04-11 Change the accountable owner

- **WHEN** a verified replacement accepts a still-current handoff
- **THEN** openWallet SHALL preserve the wallet identity, managed key and history, end existing permissions including descendants and require fresh grants. A pending or cancelled request leaves the original owner responsible.

#### Scenario: W04-12 Explain loss of authority

- **WHEN** a permission is revoked, a wallet is suspended or its composition changes
- **THEN** openWallet SHALL deny affected use immediately, invalidate derived grants and expose only safe status and references to the agent. A composition change revokes all grants immediately and requires new verification and issuance.

#### Scenario: W04-13 Distinguish missing proof from drift

- **WHEN** a signed composition lacks its component set or a single component changes
- **THEN** openWallet SHALL block registration and use when the comparison cannot be established. On confirmed drift invalidate outstanding grants and every derived grant immediately and identify the triggering composition event. Never apply a tolerance threshold.
- **AND** A confirmed change SHALL be recorded as composition drift and revoke derived authority without a grace period. Restoring use requires explicit new issuance by a named human after verification of the new composition. A missing comparison alone SHALL block use without claiming drift.

#### Scenario: W04-14 Request the independent broker decision

- **WHEN** a verified agent requests a login from an eligible grant
- **THEN** openWallet SHALL send a narrowly scoped request reference for separate openPass review. Refuse a returned approval that differs in holder, workload composition, audience, task, destination, operation or limits.

### Requirement: W05 Agent directory and groups

openWallet SHALL organize agents with searchable categories and policy groups while exposing effective authority per agent.

#### Scenario: W05-01 Navigate a large directory

- **WHEN** an owner filters 200 agents across ten categories
- **THEN** openWallet SHALL show distinct matching totals, group membership, state and a stable path to one agent and back. Category changes alone cannot grant access.

#### Scenario: W05-02 Change membership

- **WHEN** an owner creates a group or edits its membership
- **THEN** openWallet SHALL show additions, removals and effective differences before confirmation. Cancel preserves membership and a changed roster requires a new preview.

#### Scenario: W05-03 Explain an action

- **WHEN** a reviewer inspects a shared policy or blocked export
- **THEN** openWallet SHALL show policy version, effective grants and blocking rule with the related activity. Broad group defaults cannot expand a narrower grant.

#### Scenario: W05-04 Suspend selectively

- **WHEN** a manager confirms a selection or a group suspension
- **THEN** openWallet SHALL name affected agents and derived access, report successes and failures individually and require fresh verification before lifting each hold. Never restore revoked grants automatically.

#### Scenario: W05-05 Find a specific agent

- **WHEN** the operator combines a category and a status filter
- **THEN** openWallet SHALL count each matching wallet once, retain filters on return and distinguish no matches from an unavailable directory. Show owner and wallet identifier before any action.

#### Scenario: W05-06 Inspect overlapping groups

- **WHEN** an agent belongs to several policy groups
- **THEN** openWallet SHALL show named memberships and their policy sources separately from labels. Renaming a category or removing a label leaves the effective permissions unchanged.

#### Scenario: W05-07 Preview roster changes

- **WHEN** an operator saves a proposed membership list
- **THEN** openWallet SHALL show named additions, removals and per-agent changes, including restrictions that survive through other groups. Recheck the roster version at confirmation and return to preview if it changed.
- **AND** The preview SHALL distinguish added, removed and unaffected agents without relying on color and restore focus to the roster on cancellation.

#### Scenario: W05-08 Compare a policy revision

- **WHEN** an authorized editor shortens a time limit or adds an approval condition
- **THEN** openWallet SHALL show the old and proposed terms, distinct affected groups and wallets and each grant that would end. Apply only the reviewed version. Relaxing a rule issues no new grants.

#### Scenario: W05-09 Explain a refused export

- **WHEN** an operator follows a blocked activity entry
- **THEN** openWallet SHALL identify the exact resource, grant, restricting policy version and decision time without exposing the payload. Return to the same event after inspecting effective permissions.

#### Scenario: W05-10 Contain a selected set

- **WHEN** an operator confirms suspension of selected agents in a group
- **THEN** openWallet SHALL name affected wallets and derived access before confirmation. Report confirmed, pending and failed holds separately and reconcile unknown results before retrying. Leave unselected wallets intact.

#### Scenario: W05-11 Lift a hold safely

- **WHEN** the operator chooses to resume a suspended agent
- **THEN** openWallet SHALL verify the current workload and key again, retain other applicable holds and show the remaining restrictions. Failed verification leaves the hold in place. Revoked grants require new issuance.

#### Scenario: W05-12 Require human issuance after drift

- **WHEN** a group resumes after one member changes its declared composition
- **THEN** openWallet SHALL keep that member without grants until a named human explicitly issues fresh scoped authority for the newly verified identity. A group rule, previous approval or key replacement cannot restore the former scope.

### Requirement: W06 Subagent delegation

openWallet SHALL allow subagents only through independently identified holders with narrower, traceable grants.

#### Scenario: W06-01 Assign a child

- **WHEN** an owner selects a verified subagent
- **THEN** openWallet SHALL show the parent chain and remaining depth, require a delegation right, enforce every ancestor limit and reduce remaining depth at each hop, and default further delegation to off. Never transfer a parent key or session.

#### Scenario: W06-02 Reject an invalid branch

- **WHEN** a proposal creates a cycle, exceeds the depth or shared use budget, outlives the parent or adds a resource
- **THEN** openWallet SHALL deny creation, identify the violated constraint and leave the parent and sibling grants unchanged.

#### Scenario: W06-03 Decide a request

- **WHEN** an eligible reviewer opens a pending child assignment
- **THEN** openWallet SHALL show both identities and the precise task, enforce any distinct-holder rule and recheck the live parent at approval. Denial issues no grant and approval requires the child's own proof at use.

#### Scenario: W06-04 Withdraw delegated access

- **WHEN** an owner revokes a branch or all delegations
- **THEN** openWallet SHALL preview the affected descendants, invalidate every derived grant immediately and log the chain. Leave unrelated branches intact when only one branch was chosen.

#### Scenario: W06-05 Choose a distinct child

- **WHEN** the owner selects a parent and an eligible task
- **THEN** openWallet SHALL show the ordered ancestor chain, approved wallets and verification state. Reject reuse of an ancestor, self-assignment or an unverified identity without changing the tree.

#### Scenario: W06-06 Constrain the assignment

- **WHEN** the owner reviews a proposed subagent grant
- **THEN** openWallet SHALL compare actions, resources, expiry, use budget and delegation rights against every ancestor. Reject broader scope or missing delegation rights. Default onward delegation off and require a separate child proof.
- **AND** Each review and exercise SHALL check audience, purpose and any distinct-holder constraints across the complete chain. Different keys held by the same holder cannot satisfy separation. The narrowest applicable terms govern.

#### Scenario: W06-07 Count remaining handoffs

- **WHEN** a parent has one permitted level left
- **THEN** openWallet SHALL allow at most one further level with zero remaining depth for that child. Reject another hop and preview any dependent grants and requests before tightening the rule.

#### Scenario: W06-08 Decide the pending task

- **WHEN** a reviewer opens the assignment from Requests
- **THEN** openWallet SHALL show parent, child and task together, enforce distinct-holder policy and reread live scope. Denial closes the same request without a grant. A stale or previously handled request shows its current outcome.
- **AND** The assignment SHALL give parent and child distinct accessible names. Cancelling review SHALL leave a still-current pending request undecided and issue no authority.

#### Scenario: W06-09 Use a child grant

- **WHEN** an approved child attempts to perform the named action
- **THEN** openWallet SHALL require the child’s own fresh proof and current ancestor authority, enforce the shared remaining limits and show the source chain. Never copy the parent’s session or key.

#### Scenario: W06-10 Limit revocation to the chosen scope

- **WHEN** an owner chooses one branch or all delegations
- **THEN** openWallet SHALL preview descendants and pending requests, then invalidate every affected derived grant immediately and prevent pending approvals from restoring access. Preserve the parent’s own grant and unrelated branches outside the selection.

#### Scenario: W06-11 Trace a blocked descendant

- **WHEN** an ancestor is revoked or changes composition before the child acts
- **THEN** openWallet SHALL refuse use, identify the invalidating ancestor and record a safe linked result. Returning to the tree shows the affected branch inactive and requires fresh eligible grants.

#### Scenario: W06-12 Reject an unavailable ancestor

- **WHEN** a child has local approval but its parent has expired, changed composition or cannot be checked
- **THEN** openWallet SHALL deny execution, invalidate authority derived from a confirmed revocation and distinguish verification unavailable from permanent revocation. Retry requires a new live check. Preserve unrelated branches.
