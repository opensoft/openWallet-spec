# Data model — Protect and contain agents

**openWallet · 028-mobile-agent-protection · W07–W10**

[Plan](plan.md) · [Research](research.md) · **Data model** · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Records and ownership

These are logical records for review. Field names describe meaning and scope. Storage formats, wire names and migrations remain outside this plan.

### Risk review

**Fields** · scope, holder set, distinct count, finding reasons, last activity evidence, gaps.

Many findings can refer to one agent. Recount after a confirmed change. Missing activity is insufficient evidence of inactivity.

### Policy version

**Fields** · policy ID, draft revision, consumer binding, term meaning, preview set, mode.

Preview precedes monitoring or enforcement. Monitoring observes only. Invalidate on term or scope change. Reject unsupported activation and retain the previous policy.

### Credential change

**Fields** · agent, old key reference, new signer, custody approval, proof, switch receipt, retirement result.

Verify before switching. Pre-switch failure preserves the eligible original. A missing retirement receipt after switching requires a targeted status check against the old version.

### Incident

**Fields** · branch root, affected grants, local hold, external sessions, retirements, restoration decisions.

Record timestamps and evidence per system. Revoke affected descendants. Keep unresolved providers visible. An eligible parent’s restoration never restores its children automatically.

## Consistency checks

- A missing approval term prevents activation of a draft that uses it. Preserve the previous policy and explain the failed comparison.
- Routine retirement affects the selected key. Compromise of the holder or confirmed composition drift affects the dependent chain.
- A timeout from a provider leaves the remote session unresolved. An operator needs a targeted status check or escalation path.

## Exposure and lifetime

Keep key material in wallet custody. Retain the minimum authorized record of holder, decision version, time and outcome. Resolve private context only for a current reviewer. Clear working selections and comparisons on lock or change of holder.

When a reply is missing, the decision remains unresolved. Match the original operation and subject before displaying a later result. Never infer that a retry is safe from the absence of a receipt. See the [interaction and return rules](contracts/interactions.md).
