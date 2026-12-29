# 027 · Review the agent, group and policy source

**openWallet · Beta 11 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-beta.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-agent-management/design.md#deferred-beta-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Keep an agent’s directory labels separate from effective membership. A permission or directory entry in openWallet cannot approve an openPass sign-in.

**Predecessors** · [026](../026-mobile-wallet-workflows/delivery-baseline.md)

Require 026 holder authority and a current agent declaration. Recheck the original composition before any handoff to 013. Access stays unavailable when composition is unknown. A confirmed change invalidates the affected chain.

**What stays separate.** W04.14 opens a separate review only when eligible. It never initiates a broker operation by itself. W05 groups can affect restrictions. W12 category labels cannot. Preserve the original group and independent grants when a category moves.

## Screen index

15 deferred combinations · 9 scenarios · 7 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W04.14 · openPass sign-in](#screen-w0414) | Review sign-in in openPass | 3 | W04.14 · openWallet |
| [W05.4 · Agent groups](#screen-w054) | Browse policy groups | 2 | W05.4 · openWallet |
| [W05.5 · Group details](#screen-w055) | See where restrictions come from | 2 | W05.5 · openWallet |
| [W05.6 · New group](#screen-w056) | Preview a new group | 2 | W05.6 · openWallet |
| [W05.7 · Choose members](#screen-w057) | Review membership changes | 2 | W05.7 · openWallet |
| [W05.13 · Activity feed](#screen-w0513) | Inspect activity | 2 | W05.13 · openWallet |
| [W05.14 · Blocked export](#screen-w0514) | Why the export was blocked | 2 | W05.14 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-beta.csv) for exact source lines and return owners.

**When interrupted.** Require an authoritative roster version and current effective policy. Keep category labels independent of group membership and issuer grants. No live broker request, group change or payload disclosure is selected. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W04.14

**openPass sign-in** · Suggested label “Review sign-in in openPass”

Leave the request pending or refused without an independent matching broker result. Never expose a human credential.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US1-W04-10-W04.14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-10-trace-a-linked-request) · [View](../../requirements/mobile-previews/W04-14.png) | Label agent, service and grant reference. Show denial, pending review and verified completion as separate activity states. | US1 · SC-001 · [FR-001](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-001) | T008 · T006 · T009 · T021 |
| [027-US1-W04-14-W04.14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision) · [View](../../requirements/mobile-previews/W04-14.png) | Compare holder, workload composition, audience, task, destination, operation and limits on return. A changed field invalidates the response. | US1 · SC-001 · [FR-001](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-001) | T008 · T006 · T009 · T021 |
| [027-US1-W04-03-W04.14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-03-grant-limited-use) · [View](../../requirements/mobile-previews/W04-14.png) | Show action, resource, time and use limits. Reject unknown approval terms. The owner’s grant still requires an independent decision in openPass. | US1 · SC-001 · [FR-001](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-001) | T008 · T006 · T009 · T021 |

[Screen index](#screen-index)

### Screen W05.4

**Agent groups** · Suggested label “Browse policy groups”

A directory filter changes visibility only. Restore the same selection after returning from details.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-01-W05.4](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-01-navigate-a-large-directory) · [View](../../requirements/mobile-previews/W05-04.png) | Count distinct eligible agents across the sample ten categories and 200 agents. Retain current state and group membership. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-06-W05.4](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-06-inspect-overlapping-groups) · [View](../../requirements/mobile-previews/W05-04.png) | List both policy groups for a member with overlapping restrictions. A renamed category cannot remove either source. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.5

**Group details** · Suggested label “See where restrictions come from”

Show effective permissions only for the authorized roster. Never infer a combined grant from overlapping labels.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-01-W05.5](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-01-navigate-a-large-directory) · [View](../../requirements/mobile-previews/W05-05.png) | Let the reviewer open an identified agent and return to the same filtered group with current distinct counts. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-06-W05.5](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-06-inspect-overlapping-groups) · [View](../../requirements/mobile-previews/W05-05.png) | Name each policy source and which restrictions survive withdrawal from one group. Keep labels visually separate. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.6

**New group** · Suggested label “Preview a new group”

A draft or cancelled group creates no membership. Require another preview after a roster change.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-02-W05.6](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-02-change-membership) · [View](../../requirements/mobile-previews/W05-06.png) | Show the proposed members and effective access differences before confirmation, including any inherited limits. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-07-W05.6](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) · [View](../../requirements/mobile-previews/W05-06.png) | Identify added and unaffected agents in text. Check the roster version again before a decision can be recorded. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.7

**Choose members** · Suggested label “Review membership changes”

Cancel restores focus to the roster and preserves the prior list.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-02-W05.7](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-02-change-membership) · [View](../../requirements/mobile-previews/W05-07.png) | Compare deliberate additions and removals by agent. Keep Save unavailable while the effective impact is unknown. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-07-W05.7](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) · [View](../../requirements/mobile-previews/W05-07.png) | Show removed, added and unchanged members, including restrictions inherited elsewhere. A changed roster returns to preview. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.13

**Activity feed** · Suggested label “Inspect activity”

Return to the original event after inspecting permissions. A historical result supplies no current grant.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-03-W05.13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-03-explain-an-action) · [View](../../requirements/mobile-previews/W05-13.png) | Name the policy version, live grant boundary and blocking rule. Explain why a broad default cannot expand a narrow grant. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-09-W05.13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-09-explain-a-refused-export) · [View](../../requirements/mobile-previews/W05-13.png) | Show the refused resource, grant reference and decision time without revealing an export payload. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.14

**Blocked export** · Suggested label “Why the export was blocked”

Keep the export blocked during review. Do not show file contents or offer automatic retry.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-03-W05.14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-03-explain-an-action) · [View](../../requirements/mobile-previews/W05-14.png) | Compare the applicable group rule and individual grant at the decision. Highlight the narrower restriction. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-09-W05.14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-09-explain-a-refused-export) · [View](../../requirements/mobile-previews/W05-14.png) | Trace the exact policy version and resource to the same activity entry. Return without losing the event or reopening the export. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)
