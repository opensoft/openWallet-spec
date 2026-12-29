# Research — Decide and audit agent requests

**openWallet · 029-mobile-agent-oversight · W11–W14**

[Plan](plan.md) · **Research** · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Decisions

### 1. Make assignment and authority separate checks

**Rationale** · An assignment can move while a confirmation sheet is open. The replacement must still be eligible under the current rule.

**Alternative considered** · Treating queue ownership as permission would allow stale decisions and duplicate holder approvals.

### 2. Preserve admission and delivery separately

**Rationale** · A hold can follow an admitted read while the result or provider closure is unknown. A later review needs the original causal order.

**Alternative considered** · Overwriting the event with the latest status would erase evidence or report unknown delivery as zero.

## Evidence and dependencies

[Adopted design](../../openspec/changes/define-mobile-agent-oversight/design.md) · [Decision rules](spec.md#decision-rules) · [W2-20](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-20-delegation-and-live-limits) · [W2-21](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-22-containment-and-external-confirmation) · [W2-24](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-24-independent-agent-sign-in-decisions)

The [wallet core](../../openspec/specs/openxwallet/spec.md) and [agent profile](../../openspec/specs/openxwallet-agent-profile/spec.md) govern holder and grant meaning. The [reference custody plan](../017-reference-custody/plan.md) supplies an offline design precedent. Its Python service does not establish availability of a mobile provider.

Use the [composition cascade design](../../openspec/changes/add-composition-drift-cascade/design.md) when comparing a missing observation with a confirmed change. No consumer may create its own replacement authority by resuming a group.

| Predecessor | Evidence to consume and behavior if it is missing |
| --- | --- |
| [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/plan.md) | Resolve distinct holders, acting keys and current custody. A second key cannot supply the second person. |
| [027-mobile-agent-management](../027-mobile-agent-management/plan.md) | Check the active grant chain, composition and shared budget. Stop if an ancestor cannot be validated or the last use was already spent. |
| [028-mobile-agent-protection](../028-mobile-agent-protection/plan.md) | Read the current policy version, consumer terms and holds. Invalidate a stale review without extending its deadline. |

## Limits of this decision

W12.9 opens X02.3. The wallet asks for a decision from openPass and requires its matching receipt before reporting broker success. The wallet cannot choose a stored password for the agent.

Client capability, service availability and performance still need direct evidence. Preserve every original destination tier and keep unavailable actions explicit.
