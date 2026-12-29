# 029 · Review requests without changing authority

**openWallet · Beta 13 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-beta.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-agent-oversight/design.md#deferred-beta-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Make risk, reviewer authority and the independent broker result visible for one request at a time. Categories organize work and never grant access.

**Predecessors** · [026](../026-mobile-wallet-workflows/delivery-baseline.md), [027](../027-mobile-agent-management/delivery-baseline.md), [028](../028-mobile-agent-protection/delivery-baseline.md)

Require 026 holder evidence, 027 identity and permissions, and 028 current containment. Preserve W06-12 for child eligibility. W12.3 reuses W05.2 for directory review. W12.9 points forward to X02.3 and supplies no broker result.

**What stays separate.** W12.3 returns to W05.2, an MVP destination. Keep the two source selections at Beta. Carry W12-02, W12-06 and W12-15 from W12.9 into X02.3 for step 14. Wallet review cannot establish which login was chosen or whether the broker admitted any use.

## Screen index

25 deferred combinations · 11 scenarios · 10 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W11.15 · Delegate to an agent](#screen-w1115) | Review a new task for this agent | 2 | W11.15 · openWallet |
| [W12.2 · 10 categories](#screen-w122) | Explore categories | 2 | W12.2 · openWallet |
| [W12.3 · All 200 agents](#screen-w123) | Inspect all agents | 2 | W05.2 · openWallet |
| [W12.4 · Reporting agents](#screen-w124) | Review reporting agents | 2 | W12.4 · openWallet |
| [W12.6 · Move to category](#screen-w126) | Move this agent to a category | 2 | W12.6 · openWallet |
| [W12.7 · High risk sign-in](#screen-w127) | Review a high-risk sign-in | 4 | W12.7 · openWallet |
| [W12.8 · Why this risk?](#screen-w128) | Why this request needs review | 4 | W12.8 · openWallet |
| [W12.9 · Choose a login](#screen-w129) | Choose a login in openPass | 3 | X02.3 · openPass |
| [W12.21 · Alert preferences](#screen-w1221) | Preview private alerts | 2 | W12.21 · openWallet |
| [W12.24 · Create a category](#screen-w1224) | Create a category | 2 | W12.24 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-beta.csv) for exact source lines and return owners.

**When interrupted.** Require current binding, reviewer eligibility, independent holder count, full ancestor status and a use receipt. Category changes, child delegation, new enrollment and broker dispatch remain outside delivery. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W11.15

**Delegate to an agent** · Suggested label “Review a new task for this agent”

Reject an unverifiable identity or wider request. An old notification cannot renew a grant.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W11-01-W11.15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-01-assess-a-request) · [View](../../requirements/mobile-previews/W11-15.png) | Show owner, agent, action, resource, purpose, expiry and use cap. Offer narrowing or denial within the holder’s current authority. | US1 · SC-001 · [FR-001](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-001) | T006 · T007 · T010 · T020 |
| [029-US1-W11-09-W11.15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-09-start-a-fresh-task) · [View](../../requirements/mobile-previews/W11-15.png) | Authenticate before displaying the ended result. Start a separate eligible request from the directory without carrying old consent. | US1 · SC-001 · [FR-001](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-001) | T006 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.2

**10 categories** · Suggested label “Explore categories”

Grouping changes the list only. Preserve outstanding decisions and reviewer assignments.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-01-W12.2](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [View](../../requirements/mobile-previews/W12-02.png) | Separate distinct agent counts from pending request counts across the ten sample categories. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-05-W12.2](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) · [View](../../requirements/mobile-previews/W12-02.png) | Keep the same selected profile after filtering. A category cannot supply review rights. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.3

**All 200 agents** · Suggested label “Inspect all agents”

Use the existing directory view without promoting these Beta triage cases to MVP.

**Return.** W12.3 → W05.2 · openWallet · 027/US2 · MVP. Recheck at step 13. The source remains deferred Beta.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-01-W12.3](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [View](../../requirements/mobile-previews/W12-03.png) | Reuse W05.2 to inspect the original profiles in the 200-agent example. Deduplicate agents even with multiple requests. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-05-W12.3](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) · [View](../../requirements/mobile-previews/W12-03.png) | Return to the same profile and pending selection. Restore the prior filter without changing permissions. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.4

**Reporting agents** · Suggested label “Review reporting agents”

A category with no matching requests can still contain agents. Keep both counts visible.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-01-W12.4](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [View](../../requirements/mobile-previews/W12-04.png) | Show just matching pending requests with stable links to their original profiles. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-05-W12.4](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) · [View](../../requirements/mobile-previews/W12-04.png) | Preserve the selected request while moving between the category and its agent list. Never batch-approve a filter. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.6

**Move to category** · Suggested label “Move this agent to a category”

Cancel changes nothing. Moving a label cannot change grants, group memberships or outstanding reviews.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-01-W12.6](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [View](../../requirements/mobile-previews/W12-06.png) | Preview the source and destination counts after moving the one identified agent. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-05-W12.6](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) · [View](../../requirements/mobile-previews/W12-06.png) | Retain the profile identity and current decision state. Return to the new list with the pending request still identifiable. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.7

**High risk sign-in** · Suggested label “Review a high-risk sign-in”

Disable approval after invalidation. Request a fresh check instead of using a cached decision.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-14-W12.7](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [View](../../requirements/mobile-previews/W12-07.png) | Unavailable or ambiguous approval meaning blocks action. A changed policy, binding or assigned reviewer invalidates the review. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |
| [029-US1-W12-15-W12.7](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · [View](../../requirements/mobile-previews/W12-07.png) | If wallet permission expires or the parent is revoked before admission, stop and show that broker use was never authorized. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |
| [029-US1-W12-02-W12.7](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-02-review-risk-and-chain) · [View](../../requirements/mobile-previews/W12-07.png) | Show the authority chain, risk reason, login selection requirement and verification step before any deliberate decision. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-06-W12.7](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-06-review-a-high-risk-sign-in) · [View](../../requirements/mobile-previews/W12-07.png) | Identify the verified agent, origin, output, lifetime and remaining review window. Wait for the independent openPass outcome. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.8

**Why this risk?** · Suggested label “Why this request needs review”

Explaining risk cannot approve a request. Keep refusal available without disclosing credentials.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-14-W12.8](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [View](../../requirements/mobile-previews/W12-08.png) | Explain the missing approval meaning. An absent posture still needs ordinary grant, chain and reviewer checks. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |
| [029-US1-W12-15-W12.8](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · [View](../../requirements/mobile-previews/W12-08.png) | Show which authority is missing. Distinguish an expired decision from an admitted action awaiting its original receipt. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |
| [029-US1-W12-02-W12.8](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-02-review-risk-and-chain) · [View](../../requirements/mobile-previews/W12-08.png) | Contrast this sign-in with a read request. Show the chain and extra checks rather than relying on a risk color. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-06-W12.8](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-06-review-a-high-risk-sign-in) · [View](../../requirements/mobile-previews/W12-08.png) | Explain the destination, allowed output and time limits. Identify why login choice must remain in openPass. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.9

**Choose a login** · Suggested label “Choose a login in openPass”

Keep login inventory private to openPass. Returning to openWallet supplies no permission by itself.

**Return.** W12.9 → X02.3 · openPass · 013/US3 · Beta. Recheck at step 14. The source remains deferred Beta.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-15-W12.9](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · [View](../../requirements/mobile-previews/W12-09.png) | If either authority lapses before admission, stop. Only the corresponding broker receipt can support a successful outcome. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |
| [029-US1-W12-02-W12.9](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-02-review-risk-and-chain) · [View](../../requirements/mobile-previews/W12-09.png) | Route a bounded selection request to X02.3. The holder chooses the eligible item privately without sharing a credential. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-06-W12.9](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-06-review-a-high-risk-sign-in) · [View](../../requirements/mobile-previews/W12-09.png) | Recheck the selected request’s origin, agent and remaining window on return. Await a matching independent decision. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T009 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.21

**Alert preferences** · Suggested label “Preview private alerts”

Keep identities and task details off the lock screen. Never offer lock-screen approval.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-10-W12.21](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-10-open-a-private-alert) · [View](../../requirements/mobile-previews/W12-21.png) | Apply the saved notification choice to generic text. Open the current authorized request only after identity verification. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-04-W12.21](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-04-respond-from-a-notification) · [View](../../requirements/mobile-previews/W12-21.png) | Authenticate on open and recheck the parent chain. A revoked parent blocks action. Stopping a parent requires its own impact review. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |

[Screen index](#screen-index)

### Screen W12.24

**Create a category** · Suggested label “Create a category”

Validation or cancellation leaves the directory unchanged. No label can reassign a reviewer.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [029-US1-W12-12-W12.24](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-12-create-a-category) · [View](../../requirements/mobile-previews/W12-24.png) | Validate within the organization and show only matching requests. Preserve existing reviewer assignments and require individual review. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |
| [029-US1-W12-01-W12.24](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-01-triage-at-scale) · [View](../../requirements/mobile-previews/W12-24.png) | Preview the new grouping independently of membership and permission counts. Leave all pending decisions untouched. | US1 · SC-001 · [FR-002](../../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) | T008 · T007 · T010 · T020 |

[Screen index](#screen-index)
