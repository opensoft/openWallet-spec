# Feature Specification — Register agents and delegate work

**openWallet · W04–W06 · 3 requirements · 38 scenarios**

**Handoff approved by Brett** · 2026-12-28 · Provisional feature `027-mobile-agent-management` · Design and specification only

**Input** · Adopted `define-mobile-agent-management` requirements. Every agent needs an accountable holder and independently verifiable authority before delegation.

[Adoption](../../requirements/mobile-spec-adoption.md#w04-w06) · [OpenSpec](../../openspec/changes/define-mobile-agent-management/proposal.md) · [Design](../../openspec/changes/define-mobile-agent-management/design.md#review-before-adoption) · [Original routes](../../openspec/changes/define-mobile-agent-management/coverage.md) · [Dependency order](../../requirements/mobile-speckit-handoff.md#order) · [Planned checks](acceptance.md) · [Quality checklist](checklists/requirements.md)

## User Scenarios & Testing

Story priorities describe the order of review within this feature. The original release suggestions and all adopted scenarios still apply.

### User Story 1 - Register a verified agent once (Priority P1)

An accountable owner wants to know exactly which agent is being registered and whose key it uses.

**Why this priority** · The workload must be identifiable before it can receive a permission.

**Independent test** · Use a fictional agent with a complete declaration. Repeat confirmation and compare missing proof with a changed tool.

**Acceptance scenarios** · [FR-001](acceptance.md#fr-001)

1. **Given** a confirmed registration, **when** the owner retries after interruption, **then** the original wallet result is returned. [W04-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet)
2. **Given** a previously verified composition, **when** one component changes, **then** affected grants and every derived grant are revoked immediately. [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift)

### User Story 2 - See the actual effect of a group change (Priority P2)

An operator wants to know which restrictions survive a roster change.

**Why this priority** · Overlapping memberships can make a simple removal misleading.

**Independent test** · Place one agent in two groups, suspend it and change its composition before resuming the group.

**Acceptance scenarios** · [FR-002](acceptance.md#fr-002)

1. **Given** two applicable groups, **when** the operator previews removal from one, **then** remaining restrictions are shown for each affected agent. [W05-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes)
2. **Given** an agent changed during suspension, **when** the group resumes, **then** the changed agent still needs fresh issuance by a named human. [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift)

### User Story 3 - Delegate a narrower task (Priority P3)

A delegating owner wants to give a child agent only the work it can legitimately perform.

**Why this priority** · Delegation requires a verified agent and an eligible parent with remaining scope.

**Independent test** · Use the final permitted delegation level and then make the parent unavailable before the child acts.

**Acceptance scenarios** · [FR-003](acceptance.md#fr-003)

1. **Given** one remaining level, **when** a child receives the permitted delegation, **then** it has zero remaining levels. [W06-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs)
2. **Given** a local approval, **when** the parent cannot be checked, **then** the action is denied and the missing evidence is identified. [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor)

### Edge Cases

- A missing comparison blocks use without claiming confirmed drift. A changed component invalidates affected grants and descendants immediately.
- A new key for the same holder cannot meet a distinct-holder condition. A new owner or resumed group cannot restore expired or revoked authority.

## Requirements

### Functional Requirements

Each requirement includes every condition and exception in its linked OpenSpec scenarios. The examples above illustrate a subset.

**FR-001** · [W04 Agent registration](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w04-agent-registration) · [14 checks](acceptance.md#fr-001)

openWallet must register a distinct agent wallet only for a verified composition and an accountable owner.

**FR-002** · [W05 Agent directory and groups](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups) · [12 checks](acceptance.md#fr-002)

openWallet must organize agents with searchable categories and policy groups while exposing effective authority per agent.

**FR-003** · [W06 Subagent delegation](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation) · [12 checks](acceptance.md#fr-003)

openWallet must allow subagents only through independently identified holders with narrower, traceable grants.

### Decision rules

- Distinguish a missing component from a confirmed change and explain which component failed comparison without revealing private prompts. [W04-06](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-06-compare-the-full-declared-composition) · [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift)
- Start onward delegation off. At approval and use apply the tightest ancestor restrictions on resource, action, audience, purpose, expiry, remaining uses and separation of holders. [W06-06](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-06-constrain-the-assignment) · [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor)
- [A10](../../requirements/mobile-speckit-convergence.md#a10) · Delegation verifies the live ancestor chain for the reviewed operation. The consuming authority alone spends the shared use through the task-use decision.

### Key Entities

- **Agent wallet** · a verified workload, declared composition, accountable owner and key custodian.
- **Group membership** · one of several possible sources of policy limits and holds.
- **Delegation** · authority for a distinct child to carry out a narrower task under every ancestor’s limits.

## Success Criteria

### Measurable Outcomes

- **SC-001** · One registration produces one wallet and zero implicit permissions. No affected descendant can continue after confirmed drift.
- **SC-002** · Group resumption restores zero grants for a changed composition. Unaffected members retain their own results.
- **SC-003** · No child exceeds any ancestor’s limit. One remaining level permits at most one additional level of delegation.

## Assumptions

**Prior specifications** · [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/spec.md)

The wallet and agent profile define custody, composition and grant meaning. Check the full declared workload, including model, prompt contract, tools, policy, parameters and applicable retrieval corpus.

W06.7 and W06.9 return through W12 for review. A pending request confers no authority. W04-14 contributes a request reference to X02 without giving an agent an openPass credential.

**Scope** · These are target behaviors. Provider availability, platform qualification, implementation and release require separate evidence and authorization.

**Adopted decisions** · [W2-19](../../openspec/changes/define-mobile-agent-management/design.md#w2-19-agent-identity-changes) · [W2-20](../../openspec/changes/define-mobile-agent-management/design.md#w2-20-delegation-and-live-limits) · [W2-24](../../openspec/changes/define-mobile-agent-management/design.md#w2-24-independent-agent-sign-in-decisions)
