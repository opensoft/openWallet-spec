# Interaction contracts — Protect and contain agents

**openWallet · W07–W10** · [Plan](../plan.md) · [Records](../data-model.md) · [Validation](../quickstart.md) · [Original routes](../../../openspec/changes/define-mobile-agent-protection/coverage.md)

## Shared boundary

These are proposed user and service interactions. Existing governed names, versions and authority checks still apply. Do not treat these descriptions as transport schemas.

A local hold does not prove provider sign-out or retirement. Keep the affected branch held until required evidence exists and review each eligible restoration separately.

Bind an action to the current actor, scope, selected object, applicable version and originating view. Before a protected effect, check permission and freshness again. A changed context invalidates the review. A lost reply offers a status check against the same operation. Retire a dismissed view before accepting any return.

## FR-001

[W07 Agent security](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w07-agent-security) · [12 planned cases](../acceptance.md#fr-001)

**Request** · Open risk details in the authorized portfolio.

**Permitted result** · Count each agent once and link evidence to investigation or narrower review.

**Refusal or interruption** · Preserve incomplete coverage. Never infer inactivity from missing records.

**Dependency cases** · [W07-12](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence)

## FR-002

[W08 Security policies](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w08-security-policies) · [12 planned cases](../acceptance.md#fr-002)

**Request** · Preview a rule and select monitoring or enforcement.

**Permitted result** · Show current consumer vocabulary, version, affected branches and proposed effects. Require an exact current comparison for activation.

**Refusal or interruption** · Refuse unknown required terms and rebuild stale comparisons. A review request is not a reviewer decision.

**Dependency cases** · [W08-12](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing)

## FR-003

[W09 Credential rotation](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation) · [13 planned cases](../acceptance.md#fr-003)

**Request** · Review a specific expiring credential and proposed replacement signer.

**Permitted result** · Require any separate custody approval. Verify, switch once and confirm old-key rejection independently.

**Refusal or interruption** · Preserve the safe pre-switch state on failure. Escalate unknown retirement without another cutover.

**Dependency cases** · [W09-13](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice)

## FR-004

[W10 Compromised agent](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent) · [11 planned cases](../acceptance.md#fr-004)

**Request** · Contain a named compromised branch.

**Permitted result** · Show wallet hold, grant revocation, provider sign-out and retirement individually. Review one restoration at a time.

**Refusal or interruption** · If provider confirmation is missing keep the incident open and offer a targeted check or administrator escalation.

**Dependency cases** · [W10-11](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)

[A10](../../../requirements/mobile-speckit-convergence.md#a10) · Preserve the original operation and its admission time when a later hold arrives. Keep an unknown provider result unresolved.

## Return routes

Keep the caller and its selected record separate from the destination. Verify the result on return. Cancelling creates no new authority.

| From | Existing destination | Review before accepting a result |
| --- | --- | --- |
| [W07.5 Agent profile](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | [W05.3 Agent details](../../../openspec/changes/define-mobile-agent-management/coverage.md#w05) | [W07-01](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-01-prioritize-agents) · [W07-06](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-06-inspect-the-right-wallet) · [W07-12](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) |
| [W07.10 Expiring credentials](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | [W09.2 Expiring credentials](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w09) | [W07-03](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-03-route-to-response) · [W07-09](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-09-follow-an-expiry-warning) |
| [W07.11 Renew a credential](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | [W09.6 Credential details](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w09) | [W07-03](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-03-route-to-response) · [W07-09](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-09-follow-an-expiry-warning) |
| [W07.14 Suspend a branch](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | [W10.2 Suspend a branch](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w10) | [W07-03](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-03-route-to-response) · [W07-10](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-10-investigate-before-containment) · [W07-12](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) |
| [W08.10 Review queue](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w08) | [W13.1 Review inbox](../../../openspec/changes/define-mobile-agent-oversight/coverage.md#w13) | [W08-02](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [W08-08](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) · [W08-12](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) |
| [W08.11 Rotation queue](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w08) | [W09.1 Rotation queue](../../../openspec/changes/define-mobile-agent-protection/coverage.md#w09) | [W08-02](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [W08-08](../../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) |
