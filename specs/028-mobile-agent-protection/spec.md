# Feature Specification — Protect and contain agents

**openWallet · W07–W10 · 4 requirements · 48 scenarios**

**Handoff approved by Brett** · 2026-12-28 · Provisional feature `028-mobile-agent-protection` · Design and specification only

**Input** · Adopted `define-mobile-agent-protection` requirements. A risk or containment decision needs the current holder, its composition and the affected grant chain.

[Adoption](../../requirements/mobile-spec-adoption.md#w07-w10) · [OpenSpec](../../openspec/changes/define-mobile-agent-protection/proposal.md) · [Design](../../openspec/changes/define-mobile-agent-protection/design.md#review-before-adoption) · [Original routes](../../openspec/changes/define-mobile-agent-protection/coverage.md) · [Dependency order](../../requirements/mobile-speckit-handoff.md#order) · [Planned checks](acceptance.md) · [Quality checklist](checklists/requirements.md)

## User Scenarios & Testing

Story priorities describe the order of review within this feature. The original release suggestions and all adopted scenarios still apply.

### User Story 1 - Contain the affected branch (Priority P1)

An incident responder wants to isolate a compromised agent and see what still needs attention.

**Why this priority** · A misleading all-clear can leave descendants or external sessions exposed.

**Independent test** · Use a branch with two children and incomplete provider evidence. Verify what the portfolio counts and which wallets can be restored.

**Acceptance scenarios** · [FR-001](acceptance.md#fr-001) · [FR-004](acceptance.md#fr-004)

1. **Given** overlapping findings, **when** the reviewer filters the portfolio, **then** each visible agent counts once at its highest current risk. [W07-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts)
2. **Given** a wallet hold, **when** the provider cannot confirm sign-out, **then** the branch stays contained and the external exposure remains visible. [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)

### User Story 2 - Preview a policy before enforcing it (Priority P2)

A policy owner wants to see which agents a rule would affect before changing their access.

**Why this priority** · Observation must support a safe decision even when a rule’s meaning changes.

**Independent test** · Run a monitor-only comparison and then remove one required approval term before activation.

**Acceptance scenarios** · [FR-002](acceptance.md#fr-002)

1. **Given** a rule in observation mode, **when** a trigger matches, **then** predicted actions are visible without changing grants or credentials. [W08-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first)
2. **Given** a reviewed draft, **when** the consuming system withdraws a referenced term, **then** the comparison expires and activation stops. [W08-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing)

### User Story 3 - Replace a credential without switching twice (Priority P3)

A custodian needs to distinguish a usable replacement from a retired original.

**Why this priority** · A new credential working does not establish that the old one has stopped working.

**Independent test** · Compare a failed verification before the switch with uncertain rejection of the old version afterward.

**Acceptance scenarios** · [FR-003](acceptance.md#fr-003)

1. **Given** a failed replacement check before switching, **when** the original is still valid and uncompromised, **then** its existing lifetime is preserved. [W09-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover)
2. **Given** a successful switch, **when** old-version rejection is unknown, **then** only retirement is checked again. [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice)

### Edge Cases

- A missing approval term prevents activation of a draft that uses it. Preserve the previous policy and explain the failed comparison.
- Routine retirement affects the selected key. Compromise of the holder or confirmed composition drift affects the dependent chain.
- A timeout from a provider leaves the remote session unresolved. An operator needs a targeted status check or escalation path.

## Requirements

### Functional Requirements

Each requirement includes every condition and exception in its linked OpenSpec scenarios. The examples above illustrate a subset.

**FR-001** · [W07 Agent security](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w07-agent-security) · [12 checks](acceptance.md#fr-001)

openWallet must present risk and remediation across the authorized agent portfolio.

**FR-002** · [W08 Security policies](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w08-security-policies) · [12 checks](acceptance.md#fr-002)

openWallet must version agent security policies and separate preview, monitoring and enforcement.

**FR-003** · [W09 Credential rotation](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation) · [13 checks](acceptance.md#fr-003)

openWallet must distinguish an expiring credential, a verified replacement and confirmed old-key retirement.

**FR-004** · [W10 Compromised agent](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent) · [11 checks](acceptance.md#fr-004)

openWallet must contain a compromised agent and its dependent grants before selective restoration.

### Decision rules

- A changed approval term requires a new preview. A pending retirement requires evidence about the old version, never a second switch. [W08-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice)
- Track the local hold, grant revocations, provider sessions and credential retirements separately. Require an individual decision before restoring any eligible agent. [W10-09](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-09-restore-only-the-selected-agent) · [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)
- [A10](../../requirements/mobile-speckit-convergence.md#a10) · Keep the current containment rule in force when a shared use is pending. The hold stops new admission. External sign-out requires its own evidence.

### Key Entities

- **Risk review** · the visible agent set, distinct affected count, current findings and evidence gaps.
- **Policy version** · the exact reviewed rule, its meaning in the consuming system and its activation state.
- **Credential change** · replacement verification, switch and retirement are independently confirmed.
- **Incident** · the affected branch, local hold, outstanding external actions and individually reviewed restoration.

## Success Criteria

### Measurable Outcomes

- **SC-001** · There is one risk count per visible agent. No descendant resumes automatically after a parent is cleared.
- **SC-002** · Monitoring performs zero enforcement actions. Only a still-current reviewed version can be activated.
- **SC-003** · An interrupted retirement causes zero repeat switches. A replacement is never counted as proof of old-key rejection.

## Assumptions

**Prior specifications** · [027-mobile-agent-management](../027-mobile-agent-management/spec.md)

The consuming system supplies the single current approval vocabulary. W04–W06 establish the holder, affected branches and limits. Refuse an action whose governing evidence is unavailable.

W08.10 can request a W13 review. It cannot record a decision for that reviewer. W14 later displays individual results without conflating suspension with provider sign-out.

**Scope** · These are target behaviors. Provider availability, platform qualification, implementation and release require separate evidence and authorization.

**Adopted decisions** · [W2-19](../../openspec/changes/define-mobile-agent-protection/design.md#w2-19-agent-identity-changes) · [W2-21](../../openspec/changes/define-mobile-agent-protection/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../../openspec/changes/define-mobile-agent-protection/design.md#w2-22-containment-and-external-confirmation)
