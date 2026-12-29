# Research — Register agents and delegate work

**openWallet · 027-mobile-agent-management · W04–W06**

[Plan](plan.md) · **Research** · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Decisions

### 1. Compare a versioned composition in full

**Rationale** · The same display name can conceal a different model, tool, policy or corpus. A complete comparison supports a specific reason without disclosing private prompts.

**Alternative considered** · Registering by label would make a changed workload indistinguishable from its predecessor.

### 2. Apply restrictions across the complete ancestry

**Rationale** · Several groups can constrain one holder and sibling grants can consume one shared limit.

**Alternative considered** · Giving each child a copied allowance would multiply a parent’s remaining uses.

## Evidence and dependencies

[Adopted design](../../openspec/changes/define-mobile-agent-management/design.md) · [Decision rules](spec.md#decision-rules) · [W2-19](../../openspec/changes/define-mobile-agent-management/design.md#w2-19-agent-identity-changes) · [W2-20](../../openspec/changes/define-mobile-agent-management/design.md#w2-20-delegation-and-live-limits) · [W2-24](../../openspec/changes/define-mobile-agent-management/design.md#w2-24-independent-agent-sign-in-decisions)

The [wallet core](../../openspec/specs/openxwallet/spec.md) and [agent profile](../../openspec/specs/openxwallet-agent-profile/spec.md) govern holder and grant meaning. The [reference custody plan](../017-reference-custody/plan.md) supplies an offline design precedent. Its Python service does not establish availability of a mobile provider.

Use the [composition cascade design](../../openspec/changes/add-composition-drift-cascade/design.md) when comparing a missing observation with a confirmed change. No consumer may create its own replacement authority by resuming a group.

| Predecessor | Evidence to consume and behavior if it is missing |
| --- | --- |
| [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/plan.md) | Verify the accountable holder and custody separately. A second key for one holder supplies no independent approval. |

## Limits of this decision

W06.7 and W06.9 return through W12 for review. A pending request confers no authority. W04-14 contributes a request reference to X02 without giving an agent an openPass credential.

Client capability, service availability and performance still need direct evidence. Preserve every original destination tier and keep unavailable actions explicit.
