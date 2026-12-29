# Data model — Decide and audit agent requests

**openWallet · 029-mobile-agent-oversight · W11–W14**

[Plan](plan.md) · [Research](research.md) · **Data model** · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Records and ownership

These are logical records for review. Field names describe meaning and scope. Storage formats, wire names and migrations remain outside this plan.

### Task request

**Fields** · request version, acting holder and key, task, action, resource, audience, purpose, ancestry, expiry, shared budget.

Bind one bounded result to the exact operation. Concurrent eligible children share one use. Resolve uncertain outcomes without another delivery or charge. The consuming authority decides one atomic debit for the operation. Delegation and the broker use the same decision. Current issuer, tenant and the earliest effective expiry constrain any broker review.

### Reviewer decision

**Fields** · request version, assigned holder, eligibility, approval term and meaning, decision time, outcome.

One holder counts once. Reassignment or a changed rule invalidates open confirmation. A declined or expired request cannot be revived by a notification.

### Review cycle

**Fields** · scope, responsible reviewer, due date, grant IDs, individual dispositions, escalation status.

Review due time is independent of grant expiry. Recheck current permission on each disposition. An overdue or reassigned review extends nothing.

### Audit event

**Fields** · event ID, task and operation references, holder, key, grant chain, decision, observation time, outcome.

Append linked facts for admission, bounded result, refusal, hold and later recovery. Restrict historic access. Reports contain permitted summaries and no reusable credentials or raw records.

## Consistency checks

- A second credential controlled by one person cannot satisfy a two-holder rule. A reassignment invalidates the former reviewer’s open confirmation.
- An overdue review grants no extension. A hold that follows a permitted action cannot rewrite the original admission or turn an unknown delivery into zero data.

## Exposure and lifetime

Keep key material in wallet custody. Retain the minimum authorized record of holder, decision version, time and outcome. Resolve private context only for a current reviewer. Clear working selections and comparisons on lock or change of holder.

When a reply is missing, the decision remains unresolved. Match the original operation and subject before displaying a later result. Never infer that a retry is safe from the absence of a receipt. See the [interaction and return rules](contracts/interactions.md).
