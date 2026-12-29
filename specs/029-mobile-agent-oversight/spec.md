# Feature Specification — Decide and audit agent requests

**openWallet · W11–W14 · 4 requirements · 46 scenarios**

**Handoff approved by Brett** · 2026-12-28 · Provisional feature `029-mobile-agent-oversight` · Design and specification only

**Input** · Adopted `define-mobile-agent-oversight` requirements. Reviewers need the live grant chain, current policy, remaining limits and independent containment outcomes.

[Adoption](../../requirements/mobile-spec-adoption.md#w11-w14) · [OpenSpec](../../openspec/changes/define-mobile-agent-oversight/proposal.md) · [Design](../../openspec/changes/define-mobile-agent-oversight/design.md#review-before-adoption) · [Original routes](../../openspec/changes/define-mobile-agent-oversight/coverage.md) · [Dependency order](../../requirements/mobile-speckit-handoff.md#order) · [Planned checks](acceptance.md) · [Quality checklist](checklists/requirements.md)

## User Scenarios & Testing

Story priorities describe the order of review within this feature. The original release suggestions and all adopted scenarios still apply.

### User Story 1 - Decide one bounded request (Priority P1)

A reviewer wants to know who is asking for what, whose authority applies and how many uses remain.

**Why this priority** · The review is the last opportunity to prevent an invalid or over-budget action.

**Independent test** · Use two children sharing the last parent use. Present a second key for one holder where two people are required.

**Acceptance scenarios** · [FR-001](acceptance.md#fr-001) · [FR-002](acceptance.md#fr-002)

1. **Given** one parent use remaining, **when** both children attempt the operation, **then** at most one use is admitted and charged. [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once)
2. **Given** two keys for the same holder, **when** a second independent decision is required, **then** the duplicate cannot satisfy it. [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval)

### User Story 2 - Review grants without extending them (Priority P2)

A reviewer wants to keep, narrow or revoke individual grants and see what remains outstanding.

**Why this priority** · A missed review deadline cannot silently prolong access.

**Independent test** · Reassign an open review and submit a mix of current and stale decisions. Compare deadlines and per-grant results.

**Acceptance scenarios** · [FR-003](acceptance.md#fr-003)

1. **Given** a mixed review, **when** the current reviewer confirms, **then** stale entries are rejected and individual results remain visible. [W13-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions)
2. **Given** a reassigned request, **when** the original reviewer tries to confirm, **then** the decision is refused and the original deadline remains. [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)

### User Story 3 - Reconstruct a task after an incident (Priority P3)

An auditor needs to distinguish what was allowed, what was denied and what is still unknown.

**Why this priority** · The record must remain useful when a hold races an earlier authorized action.

**Independent test** · Follow one permitted read and two refused exports. Introduce a hold after admission but before the original response.

**Acceptance scenarios** · [FR-004](acceptance.md#fr-004)

1. **Given** one read and two refused exports, **when** the auditor reviews the event, **then** allowed counts are distinct from refused requests and unknown deliveries. [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data)
2. **Given** an admitted operation, **when** the result returns after a hold, **then** admission, completion and the hold remain separate events. [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes)

### Edge Cases

- A second credential controlled by one person cannot satisfy a two-holder rule. A reassignment invalidates the former reviewer’s open confirmation.
- An overdue review grants no extension. A hold that follows a permitted action cannot rewrite the original admission or turn an unknown delivery into zero data.

## Requirements

### Functional Requirements

Each requirement includes every condition and exception in its linked OpenSpec scenarios. The examples above illustrate a subset.

**FR-001** · [W11 Agent access requests](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests) · [10 checks](acceptance.md#fr-001)

openWallet must require an explicit, attributable decision for a bounded agent task.

**FR-002** · [W12 Approval Center](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center) · [15 checks](acceptance.md#fr-002)

openWallet must keep approvals bound to a current request, authorized reviewer and exact action.

**FR-003** · [W13 Permission reviews](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews) · [11 checks](acceptance.md#fr-003)

openWallet must schedule reviews of current grants and distinguish overdue work from grant expiry.

**FR-004** · [W14 Agent activity and audit](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit) · [10 checks](acceptance.md#fr-004)

openWallet must connect each exercised action to its task, acting holder, key, grant and approval chain.

### Decision rules

- A change of policy, approval meaning or reviewer invalidates the old decision sheet. Do not substitute cached terms or reset the original deadline. [W12-14](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)
- Distinguish the acting holder and key at each step. Report allowed aggregate delivery separately from blocked exports and unconfirmed delivery. [W14-04](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-04-reconstruct-one-task-run) · [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data)
- [A10](../../requirements/mobile-speckit-convergence.md#a10) · Coordinate one atomic debit by the consuming authority for one operation. Reuse that decision across delegation, task use and broker review.
- [A11](../../requirements/mobile-speckit-convergence.md#a11) · For broker use, the live decision must identify the applicable issuer and tenant and honor the earliest effective expiry.

### Key Entities

- **Task request** · the acting holder, proposed operation, audience, purpose, grant chain, expiry and available uses.
- **Reviewer decision** · the current assignment, rule meaning and result for that request version.
- **Review cycle** · a due date and individual dispositions, independent of grant expiry.
- **Audit event** · the acting key, holder, task, grant, decision and permitted outcome at a particular time.

## Success Criteria

### Measurable Outcomes

- **SC-001** · A final shared use can be spent once. Two keys held by one holder count as one holder.
- **SC-002** · Every reviewed grant has an identifiable disposition or outstanding status. Reassignment extends zero grants.
- **SC-003** · Each permitted action traces to its acting key and grant chain. The bounded result contains zero reusable credentials or raw records.

## Assumptions

**Prior specifications** · [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/spec.md) · [027-mobile-agent-management](../027-mobile-agent-management/spec.md) · [028-mobile-agent-protection](../028-mobile-agent-protection/spec.md)

Effective policy and live ancestry must be available at approval and use. Absent or ambiguous required approval terms block the decision. W06 supplies the delegation limits.

W12.9 opens X02.3. The wallet asks for a decision from openPass and requires its matching receipt before reporting broker success. The wallet cannot choose a stored password for the agent.

**Scope** · These are target behaviors. Provider availability, platform qualification, implementation and release require separate evidence and authorization.

**Adopted decisions** · [W2-20](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-20-delegation-and-live-limits) · [W2-21](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-22-containment-and-external-confirmation) · [W2-24](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-24-independent-agent-sign-in-decisions)
