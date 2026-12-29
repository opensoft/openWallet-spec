# Interaction contracts — Register agents and delegate work

**openWallet · W04–W06** · [Plan](../plan.md) · [Records](../data-model.md) · [Validation](../quickstart.md) · [Original routes](../../../openspec/changes/define-mobile-agent-management/coverage.md)

## Shared boundary

These are proposed user and service interactions. Existing governed names, versions and authority checks still apply. Do not treat these descriptions as transport schemas.

A missing comparison blocks use without asserting drift. A confirmed change invalidates affected authority and descendants. Require explicit human issuance before resuming under a changed composition.

Bind an action to the current actor, scope, selected object, applicable version and originating view. Before a protected effect, check permission and freshness again. A changed context invalidates the review. A lost reply offers a status check against the same operation. Retire a dismissed view before accepting any return.

## FR-001

[W04 Agent registration](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w04-agent-registration) · [14 planned cases](../acceptance.md#fr-001)

**Request** · Compare the declared workload, owner and key custodian.

**Permitted result** · Create or resolve one agent wallet with no initial permissions. A later eligible request can carry a narrow reference to independent review.

**Refusal or interruption** · Block incomplete proof. A broker request never returns a credential to the workload.

**Dependency cases** · [W04-13](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · [W04-14](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision)

## FR-002

[W05 Agent directory and groups](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups) · [12 planned cases](../acceptance.md#fr-002)

**Request** · Search the directory and preview a roster or group change.

**Permitted result** · Show the effective result and any remaining hold for every affected member.

**Refusal or interruption** · Recompute on policy change. Group resumption cannot restore invalidated grants.

**Dependency cases** · [W05-12](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift)

## FR-003

[W06 Subagent delegation](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation) · [12 planned cases](../acceptance.md#fr-003)

**Request** · Choose a distinct child and review all limits.

**Permitted result** · Send the bounded request for W12 review and enforce ancestry again at exercise.

**Refusal or interruption** · Deny an unavailable ancestor or exhausted depth. Preserve unrelated branches.

**Dependency cases** · [W06-12](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor)

[A10](../../../requirements/mobile-speckit-convergence.md#a10) · Pass the same operation identity to task use. An unavailable ancestor, hold or uncertain result never permits a second charge.

## Return routes

Keep the caller and its selected record separate from the destination. Verify the result on return. Cancelling creates no new authority.

| From | Existing destination | Review before accepting a result |
| --- | --- | --- |
| [W06.7 Pending requests](../../../openspec/changes/define-mobile-agent-management/coverage.md#w06) | [W12.1 Pending requests](../../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | [W06-03](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-03-decide-a-request) · [W06-08](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) |
| [W06.9 Deny a request](../../../openspec/changes/define-mobile-agent-management/coverage.md#w06) | [W12.14 Deny a request](../../../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | [W06-03](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-03-decide-a-request) · [W06-08](../../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) |
