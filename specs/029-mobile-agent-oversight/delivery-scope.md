# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Scope approved by Brett · 2026-12-28 · Design and specification only**

[Scope guide](../../requirements/mobile-delivery-scope.md) · [Approved handoff](delivery-handoff.md) · [Open decisions](delivery-readiness.md#open-decisions) · [Contracts](contracts/interactions.md) · [Task list](tasks.md)

Use a direct, bounded request and redacted audit trail. Keep delegated children and an enrolled broker operation outside positive admission.

**Review boundary** · Require live grant eligibility, independent holder count and an authoritative use receipt. Preserve the W06-12 dependency for any future child claim. Receipt history cannot supply new permission.

**Interruption to preserve** · Race two fictional child attempts with an unavailable ancestor. Refuse unverified admission and never spend a second use to repair an unknown result.

<a id="proposed-scope"></a>

## Approved scope

Counts are preview and case combinations. Clients overlap. First and Next are separate sets of rows. A limit covers only a restraint, refusal or safe return. Defer keeps the original requirement outside both groups.

| Group | Behavior | Limit | Out | Clients and applicable rows |
| --- | --- | --- | --- | --- |
| First | 71 | 22 | 0 | Wallet reference 93 |
| Next | 32 | 4 | 0 | Wallet reference 36 |
| Defer | 0 | 0 | 62 | None |

[Rows](../../requirements/mobile-delivery-scope/selection.csv) · [Cases](../../requirements/mobile-delivery-scope/cases.csv) · [Task effects](../../requirements/mobile-delivery-scope/tasks.csv) · [Dependencies](../../requirements/mobile-delivery-scope/dependencies.csv) · [Returns](../../requirements/mobile-delivery-scope/returns.csv)

Filter the selection table by case feature `029-mobile-agent-oversight`. The lists below identify source previews. A preview can occur in several groups because different actions at the same surface have different scope. Use the row ID to identify the exact decision.

## Story decisions

### [US1 · Decide one bounded request](delivery-handoff.md#us1)

Select direct review, refusal, expiration, one bounded use and redacted receipts. Keep shared-child and broker checks as limits. No delegated creation or high-risk login selection.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 76 | W11.1–W11.14 · W12.1, W12.5, W12.11–W12.20, W12.22 |
| Next | 2 | W11.16 |
| Defer | 34 | W11.15 · W12.2–W12.4, W12.6–W12.10, W12.21, W12.23–W12.25 |

**Limits only on the indicated rows** · [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once), [W12-02](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-02-review-risk-and-chain), [W12-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-07-separate-assignment-from-authority), [W12-15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities)

**Example** · First · [W11-01 Assess a request](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-01-assess-a-request) · W11.1 MVP · rule T006, view T007, flow T010, close T020. Decide one direct bounded request and audit only supported results. Require current independent holders.

### [US2 · Review grants without extending them](delivery-handoff.md#us2)

Add manual grant review in Next. Keep the existing reviewer check without automatic scheduling, escalation or reassignment.

| Group | Rows | Source previews |
| --- | --- | --- |
| Next | 18 | W13.1, W13.5–W13.9, W13.15–W13.16 |
| Defer | 21 | W13.2–W13.4, W13.10–W13.14 |

**Limits only on the indicated rows** · [W13-01](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-01-plan-a-review), [W13-05](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-05-preview-future-review-dates), [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)

**Example** · Next · [W13-02 Confirm decisions](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-02-confirm-decisions) · W13.5 Beta · rule T014, view T013, flow T015, close T020. Add manual grant reviews, notification follow-up and incident detail without automatic renewal.

### [US3 · Reconstruct a task after an incident](delivery-handoff.md#us3)

Reconstruct direct results first. Add manual incident follow-up in Next. Keep unknown delivery separate from zero results. Do not return raw records.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 17 | W14.1, W14.4, W14.6–W14.8, W14.11–W14.12 |
| Next | 16 | W14.9–W14.10, W14.13–W14.16 |
| Defer | 7 | W14.2–W14.3, W14.5 |

**Limits only on the indicated rows** · [W14-01](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-01-trace-a-delegated-task), [W14-05](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-05-follow-grant-provenance)

**Example** · First · [W14-02 Investigate an alert](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-02-investigate-an-alert) · W14.7 MVP · rule T018, view T017, flow T019, close T020. Decide one direct bounded request and audit only supported results. Require current independent holders.

## Dependencies

The labels compare the original producer and receiving examples across all their routes. The second comparison includes First and Next. Even a paired example still requires evidence.

| From | Examples | First | Through Next | Consequence |
| --- | --- | --- | --- | --- |
| 026 | W02-11 → W12-13 | Partial | Partial | Use two keys for the same fictional holder to reject a duplicate. Keep the Future subagent return separate. |
| 027 | W06-12 → W11-10 | Absent | Absent | Permit no new child delegation. Retain a negative parent check with fictional inputs only. No live shared-budget claim. |
| 028 | W10-11 → W14-10 | Partial | Partial | Keep a held branch blocked. Separate the original bounded result from later provider follow-up. |

**Later consumers** · 013 via W12-15. Only a matching confirmed result can satisfy the receiving check.

**Joint checks** · Verify the original route and return on compatible revisions. An additional check can belong to a different case owner on the same surface.

| Source | Destination | Last feature | Required result |
| --- | --- | --- | --- |
| W06.7 | W12.1 | 029 | A pending request grants no child authority. |
| W06.9 | W12.14 | 029 | Only the matching reviewer decision can deny the request. |
| W08.10 | W13.1 | 029 | Scheduling a review does not change grant validity. |
| W12.9 | X02.3 | 013 | A private selection gives no broker authority. |

## Task impact

The selected rows touch the tasks below. A task can contain out-of-scope work. Include only the named branches and their safeguards. Preserve the approved task order and review any gap before implementation. A close task is a regression obligation.

| Group | Task references | Affected |
| --- | --- | --- |
| First | T001–T010, T016–T020 | 15 |
| Next additions and repeats | T001–T007, T010–T020 | 18 |
| Outside both | — | 0 |

**Reconcile before use** · The nearest local tasks are comparison points. They do not replace a required input. Confirm a narrower check for each gap or hold the affected result. A missing partner cannot run in parallel.

| Scope | At | Outside scope | Nearest local tasks | File to compare or action |
| --- | --- | --- | --- | --- |
| First | T016 | 029/T015 | 029/T010 | Check omitted input |
| First | T017 | 029/T015 | 029/T010 | Check omitted input |

## Decision status

Brett approved this scope on 2026-12-28 as part of [DS01–DS06](../../requirements/mobile-delivery-scope.md#approved-decisions) for design and specification only. No person, build or delivery revision is assigned. [3.1](../../openspec/changes/define-mobile-agent-oversight/tasks.md), [3.2](../../openspec/changes/define-mobile-agent-oversight/tasks.md), [3.3](../../openspec/changes/define-mobile-agent-oversight/tasks.md) remain open. Keep the [decision template](../../requirements/mobile-delivery-handoff/record.md) blank until a separate authorized review. Implementation, product testing and release remain on hold.
