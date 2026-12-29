# 029 · Independent decisions and accountable review

**openWallet · Future 13 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-future.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-agent-oversight/design.md#deferred-future-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Categories only arrange pending work. Review one request at a time. Count holders rather than devices. Reassignment changes who may decide, never the grant or its deadline.

**Predecessors** · [026](../026-mobile-wallet-workflows/delivery-baseline.md), [027](../027-mobile-agent-management/delivery-baseline.md), [028](../028-mobile-agent-protection/delivery-baseline.md)

Revalidate the 026 holder, 027 ancestry and 028 consumer vocabulary. W12.1, W12.14 and W13.1 receive scoped references only. The final 013 check requires a separate openPass decision for the same operation.

**What stays separate.** Recheck the seven earlier returns. W12.1 carries a pending assignment, W12.14 resolves a single denial and W13.1 compares proposed dates without creating work. Reject stale reviewers, aliased holders and unknown consumer terms. An admitted operation that finishes after a hold has one original admission. Access after that hold still requires fresh authority.

## Screen index

37 deferred combinations · 18 scenarios · 14 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W12.25 · Category approvals](#screen-w1225) | Review a category | 2 | W12.25 · openWallet |
| [W12.10 · Subagent request](#screen-w1210) | Review one child request | 4 | W12.10 · openWallet |
| [W12.23 · Stop parent access](#screen-w1223) | Review stopping the parent | 3 | W12.23 · openWallet |
| [W13.2 · Scheduled reviews](#screen-w132) | Review schedules | 2 | W13.2 · openWallet |
| [W13.3 · Review settings](#screen-w133) | Edit future review timing | 2 | W13.3 · openWallet |
| [W13.4 · Upcoming dates](#screen-w134) | Check upcoming dates | 2 | W13.4 · openWallet |
| [W13.10 · Overdue reviews](#screen-w1310) | Inspect overdue reviews | 3 | W13.10 · openWallet |
| [W13.11 · Escalation timeline](#screen-w1311) | Follow the escalation | 3 | W13.11 · openWallet |
| [W13.12 · Assigned to another reviewer](#screen-w1312) | Check the new reviewer | 3 | W13.12 · openWallet |
| [W13.13 · Escalate early](#screen-w1313) | Request early escalation | 3 | W13.13 · openWallet |
| [W13.14 · Escalation receipt](#screen-w1314) | Check reassignment | 3 | W13.14 · openWallet |
| [W14.2 · Delegated tasks](#screen-w142) | Find a delegated run | 2 | W14.2 · openWallet |
| [W14.3 · All task actions](#screen-w143) | Trace every action | 2 | W14.3 · openWallet |
| [W14.5 · Approval chain](#screen-w145) | Trace the grant and decision | 3 | W14.5 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-future.csv) for exact source lines and return owners.

**When interrupted.** Block a stale reviewer or unknown term. Two attempts for a final shared use require a single authoritative admission. An uncertain result remains unresolved until reconciled. No automatic replay, credential disclosure or expiry extension. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W12.25

**Category approvals** · Suggested label “Review a category”

Keep categories organizational. No category owner, move or label can change reviewer authority or decide multiple requests.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-01-W12.25](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [View](../../requirements/mobile-previews/W12-25.png) | Across ten categories and 200 agents, show distinct agents separately from requests. Filters preserve the same profile and pending work. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-12-W12.25](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-12-create-a-category) · [View](../../requirements/mobile-previews/W12-25.png) | Validate a new category within this organization. Show only matching pending requests and leave each assigned reviewer unchanged. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.10

**Subagent request** · Suggested label “Review one child request”

A task assignment is not authority. Recheck current issuer, complete ancestry, policy, binding and reviewer before accepting this one decision.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-02-W12.10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-02-review-risk-and-chain) · [View](../../requirements/mobile-previews/W12-10.png) | Show the risk reason, scope, parent chain, login selection and proof still required. Keep independent openPass authorization separate. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-07-W12.10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-07-separate-assignment-from-authority) · [View](../../requirements/mobile-previews/W12-10.png) | Name the parent and child holders, grantor and reviewer. Require the child’s scoped grant and own proof. Refuse credential or session sharing. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-13-W12.10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · [View](../../requirements/mobile-previews/W12-10.png) | Two keys for one holder count once. Show the missing independent approval and reread the parent before a replacement decision. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |
| [029-US1-W12-14-W12.10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [View](../../requirements/mobile-previews/W12-10.png) | Disable approval on ambiguous, missing or changed terms. Offer a fresh check with no cached fallback. Ordinary checks still apply without a posture. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.23

**Stop parent access** · Suggested label “Review stopping the parent”

An alert follows privacy preferences. Show no protected context before sign-in. Back to the child leaves the request undecided.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-04-W12.23](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-04-respond-from-a-notification) · [View](../../requirements/mobile-previews/W12-23.png) | Refresh the full chain after authentication. Block approval after parent loss. Opening the notification has no revocation effect. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-11-W12.23](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-11-stop-a-parent-separately) · [View](../../requirements/mobile-previews/W12-23.png) | Preview affected grants and pending descendants. Require authorized confirmation and bar later approvals under the terminated chain. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-13-W12.23](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · [View](../../requirements/mobile-previews/W12-23.png) | Never fill an independent approval slot with another key from the same holder. Recheck the parent before resuming the child review. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W13.2

**Scheduled reviews** · Suggested label “Review schedules”

Separate existing work from policy projections. A proposed W08.10 entry cannot create a schedule, notification or review.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-01-W13.2](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-01-plan-a-review) · [View](../../requirements/mobile-previews/W13-02.png) | List each covered grant with accountable reviewer, cadence, next due date and original expiry. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-05-W13.2](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-05-preview-future-review-dates) · [View](../../requirements/mobile-previews/W13-02.png) | Preview the next opening and deadline with time zone. Unconfirmed dates leave the existing schedule in place. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W13.3

**Review settings** · Suggested label “Edit future review timing”

Protect active review dates and underlying grant limits. Recheck reviewer eligibility before accepting a change.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-01-W13.3](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-01-plan-a-review) · [View](../../requirements/mobile-previews/W13-03.png) | Select a reviewer and cadence and compare covered grants. Cancel returns to the previous dates. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-05-W13.3](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-05-preview-future-review-dates) · [View](../../requirements/mobile-previews/W13-03.png) | Edit interval, decision window and reminder time together. Preview the resulting local dates before confirmation. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W13.4

**Upcoming dates** · Suggested label “Check upcoming dates”

A due date is never a grant extension. Do not apply an edited interval to an open review.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-01-W13.4](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-01-plan-a-review) · [View](../../requirements/mobile-previews/W13-04.png) | Show the named reviewer and each upcoming review alongside that grant’s independent expiry. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-05-W13.4](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-05-preview-future-review-dates) · [View](../../requirements/mobile-previews/W13-04.png) | Display time zone, next opening, reminder and deadline. Confirm changes for future reviews only. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W13.10

**Overdue reviews** · Suggested label “Inspect overdue reviews”

A missed review alone never renews, revokes or widens rights. Independent restrictions and expiries still apply.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-03-W13.10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-03-escalate-overdue-work) · [View](../../requirements/mobile-previews/W13-10.png) | Identify the responsible reviewer and overdue time. Distinguish waiting, reassigned and independently expired grants. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-08-W13.10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-08-handle-a-missed-deadline) · [View](../../requirements/mobile-previews/W13-10.png) | Show reminder history and actual escalation time. Disable prior reviewer actions after reassignment. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-11-W13.10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) · [View](../../requirements/mobile-previews/W13-10.png) | A late confirmation from a replaced reviewer returns the current owner and original deadline without recording a decision. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T014 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W13.11

**Escalation timeline** · Suggested label “Follow the escalation”

Preserve one history per review. A refresh cannot generate another notification or move the original deadline.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-03-W13.11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-03-escalate-overdue-work) · [View](../../requirements/mobile-previews/W13-11.png) | Show reminders, missed deadline, reassignment and notice as separate events in service order. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-08-W13.11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-08-handle-a-missed-deadline) · [View](../../requirements/mobile-previews/W13-11.png) | Identify which reviewer was accountable at each event. Preserve the remaining grant limits independently. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-11-W13.11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) · [View](../../requirements/mobile-previews/W13-11.png) | Record one transfer of responsibility and flag older open sheets as stale. Show the current reviewer directly. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T014 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W13.12

**Assigned to another reviewer** · Suggested label “Check the new reviewer”

A previous reviewer cannot decide through a saved link. Keep already expired grants expired after the handoff.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-03-W13.12](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-03-escalate-overdue-work) · [View](../../requirements/mobile-previews/W13-12.png) | Name the authorized replacement, reassignment time and notification result. Suppress duplicate sends. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-08-W13.12](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-08-handle-a-missed-deadline) · [View](../../requirements/mobile-previews/W13-12.png) | Show the original due time and preceding reminders. Only the current assigned reviewer may proceed. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-11-W13.12](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) · [View](../../requirements/mobile-previews/W13-12.png) | Reject a confirmation from a prior open sheet even when its original deadline has not passed. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T014 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W13.13

**Escalate early** · Suggested label “Request early escalation”

Cancel preserves the assigned reviewer. Verify the alternate before recording any change. Keep private reasons out of public notices.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-03-W13.13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-03-escalate-overdue-work) · [View](../../requirements/mobile-previews/W13-13.png) | Preview the responsible reviewer, proposed replacement and current deadline. No grant changes during escalation. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-09-W13.13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-09-escalate-before-the-due-date) · [View](../../requirements/mobile-previews/W13-13.png) | Require a reason and eligible alternate. Offer one reassignment with one notice per intended reviewer. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-11-W13.13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) · [View](../../requirements/mobile-previews/W13-13.png) | Recheck the assignment version at confirmation. If someone already took over, return the existing outcome. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T014 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W13.14

**Escalation receipt** · Suggested label “Check reassignment”

Reconcile an unknown response against the original review. Never extend an expiry or start a second assignment by retrying.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US2-W13-03-W13.14](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-03-escalate-overdue-work) · [View](../../requirements/mobile-previews/W13-14.png) | Show the confirmed responsible reviewer and dated notice separately from the unchanged access status. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-09-W13.14](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-09-escalate-before-the-due-date) · [View](../../requirements/mobile-previews/W13-14.png) | Retain the original deadline. Report the one reassignment and each intended notification without duplicate dispatch. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T012 · T013 · T015 · T020 |
| [029-US2-W13-11-W13.14](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) · [View](../../requirements/mobile-previews/W13-14.png) | Mark the former sheet invalid and the new accountable reviewer current. Previously ended grants remain unavailable. | US2 · SC-002 · [FR-003](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-003) | T014 · T013 · T015 · T020 |

[Screen index](#screen-index)

### Screen W14.2

**Delegated tasks** · Suggested label “Find a delegated run”

Scope history to the authorized investigation. Missing entries stay unknown. Reopening history cannot grant or replay access.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US3-W14-01-W14.2](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-01-trace-a-delegated-task) · [View](../../requirements/mobile-previews/W14-02.png) | List each task with its run identity, parent and child events, actor and recorded outcome. Flag missing evidence. | US3 · SC-003 · [FR-004](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-004) | T016 · T017 · T019 · T020 |
| [029-US3-W14-04-W14.2](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-04-reconstruct-one-task-run) · [View](../../requirements/mobile-previews/W14-02.png) | Keep identically named runs separate. Present parent and delegated actions in a labeled reading order. | US3 · SC-003 · [FR-004](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-004) | T016 · T017 · T019 · T020 |

[Screen index](#screen-index)

### Screen W14.3

**All task actions** · Suggested label “Trace every action”

Preserve chronology through filtering. Do not expose raw records, reusable tokens or credentials in the event summary.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US3-W14-01-W14.3](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-01-trace-a-delegated-task) · [View](../../requirements/mobile-previews/W14-03.png) | Order actions within the selected run by time. Link the acting identity, key reference and outcome to its approval details. | US3 · SC-003 · [FR-004](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-004) | T016 · T017 · T019 · T020 |
| [029-US3-W14-04-W14.3](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-04-reconstruct-one-task-run) · [View](../../requirements/mobile-previews/W14-03.png) | Label parent versus delegated action, holder and outcome in text for every row, including absent results. | US3 · SC-003 · [FR-004](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-004) | T016 · T017 · T019 · T020 |

[Screen index](#screen-index)

### Screen W14.5

**Approval chain** · Suggested label “Trace the grant and decision”

Return to the same run and event after history inspection. An absent provider receipt keeps the incident unresolved.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US3-W14-01-W14.5](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-01-trace-a-delegated-task) · [View](../../requirements/mobile-previews/W14-05.png) | Show the actor, safe key reference, approval path and ordered ancestors for this action. Mark gaps in the path. | US3 · SC-003 · [FR-004](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-004) | T016 · T017 · T019 · T020 |
| [029-US3-W14-05-W14.5](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-05-follow-grant-provenance) · [View](../../requirements/mobile-previews/W14-05.png) | For a blocked event connect the acting wallet and exact grant to its decision and invalidating ancestor. Never infer approval from a missing link. | US3 · SC-003 · [FR-004](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-004) | T016 · T017 · T019 · T020 |
| [029-US3-W14-10-W14.5](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) · [View](../../requirements/mobile-previews/W14-05.png) | Separate original admission, bounded completion, later hold, credential change, provider status and individual restoration by timestamp. Late completion is no new authorization. | US3 · SC-003 · [FR-004](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-004) | T016 · T017 · T019 · T020 |

[Screen index](#screen-index)
