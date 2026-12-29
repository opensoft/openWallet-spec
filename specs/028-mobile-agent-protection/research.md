# Research — Protect and contain agents

**openWallet · 028-mobile-agent-protection · W07–W10**

[Plan](plan.md) · **Research** · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Decisions

### 1. Revalidate the exact policy preview

**Rationale** · The consumer can change a required approval meaning between preview and activation. Confirming the same version and binding protects the reviewed intent.

**Alternative considered** · A wallet-maintained vocabulary would silently diverge from the consuming system.

### 2. Use separate cutover and containment records

**Rationale** · Routine retirement affects a key. Compromise or confirmed drift can affect a holder and descendants. Recovery needs evidence for each affected system.

**Alternative considered** · A single resolved flag could hide a live external session or trigger a second switch after a timeout.

## Evidence and dependencies

[Adopted design](../../openspec/changes/define-mobile-agent-protection/design.md) · [Decision rules](spec.md#decision-rules) · [W2-19](../../openspec/changes/define-mobile-agent-protection/design.md#w2-19-agent-identity-changes) · [W2-21](../../openspec/changes/define-mobile-agent-protection/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../../openspec/changes/define-mobile-agent-protection/design.md#w2-22-containment-and-external-confirmation)

The [wallet core](../../openspec/specs/openxwallet/spec.md) and [agent profile](../../openspec/specs/openxwallet-agent-profile/spec.md) govern holder and grant meaning. The [reference custody plan](../017-reference-custody/plan.md) supplies an offline design precedent. Its Python service does not establish availability of a mobile provider.

Use the [composition cascade design](../../openspec/changes/add-composition-drift-cascade/design.md) when comparing a missing observation with a confirmed change. No consumer may create its own replacement authority by resuming a group.

| Predecessor | Evidence to consume and behavior if it is missing |
| --- | --- |
| [027-mobile-agent-management](../027-mobile-agent-management/plan.md) | Read current composition, stewardship, group holds and descendant grants. Missing evidence keeps the affected action blocked and the scope visibly incomplete. |

## Limits of this decision

W08.10 can request a W13 review. It cannot record a decision for that reviewer. W14 later displays individual results without conflating suspension with provider sign-out.

Client capability, service availability and performance still need direct evidence. Preserve every original destination tier and keep unavailable actions explicit.
