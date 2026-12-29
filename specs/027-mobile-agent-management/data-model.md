# Data model — Register agents and delegate work

**openWallet · 027-mobile-agent-management · W04–W06**

[Plan](plan.md) · [Research](research.md) · **Data model** · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Records and ownership

These are logical records for review. Field names describe meaning and scope. Storage formats, wire names and migrations remain outside this plan.

### Agent wallet

**Fields** · workload ID, holder ID, owner, custodian, composition version, registration reference.

Bind exact model, prompt contract, tools, policy, parameters and applicable retrieval corpus. Register once after verification. Changing stewardship does not renew a grant.

### Group membership

**Fields** · holder, group, category, policy revision, holds, effective restrictions.

Many groups can affect one holder. A category only organizes the directory. Preview effective restrictions per member. Lifting one hold preserves independent holds.

### Delegation

**Fields** · parent grant, child holder, resource, action, audience, purpose, expiry, remaining uses, depth.

Onward delegation starts off. Require a distinct eligible child and a narrower assignment within every ancestor. A pending request authorizes nothing. A confirmed revocation closes the dependent branch. The delegation check supplies current ancestor limits for the same operation. It cannot independently spend the shared budget.

### Composition review

**Fields** · declared version, observed component set, comparison time, evidence state, affected descendants.

Missing evidence permits a new comparison. Confirmed drift requires invalidation and human reissue. Do not let a later matching observation restore withdrawn authority.

## Consistency checks

- A missing comparison blocks use without claiming confirmed drift. A changed component invalidates affected grants and descendants immediately.
- A new key for the same holder cannot meet a distinct-holder condition. A new owner or resumed group cannot restore expired or revoked authority.

## Exposure and lifetime

Keep key material in wallet custody. Retain the minimum authorized record of holder, decision version, time and outcome. Resolve private context only for a current reviewer. Clear working selections and comparisons on lock or change of holder.

When a reply is missing, the decision remains unresolved. Match the original operation and subject before displaying a later result. Never infer that a retry is safe from the absence of a receipt. See the [interaction and return rules](contracts/interactions.md).
