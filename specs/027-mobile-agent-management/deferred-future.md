# 027 · Group restrictions and narrower child authority

**openWallet · Future 11 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-future.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-agent-management/design.md#deferred-future-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Separate roster edits, shared policy, targeted suspension and individual delegation. Show the source and resulting limits per agent. Suspending or resuming a group never issues grants.

**Predecessors** · [026](../026-mobile-wallet-workflows/delivery-baseline.md)

Use the 026 holder and identity checks. Keep a distinct child proof. Route pending and denied decisions to the existing 029 queue without carrying an approval. Group policy does not authorize an openPass login.

**What stays separate.** Recheck the two W06.7 rows at W12.1 and the two W06.9 rows at W12.14. Those existing First decisions cannot enable child delegation. Keep administrative groups separate from W12 categories, and identity verification separate from the authority to issue a grant.

## Screen index

60 deferred combinations · 20 scenarios · 23 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W05.8 · Membership impact](#screen-w058) | Compare group membership | 2 | W05.8 · openWallet |
| [W05.9 · Shared policies](#screen-w059) | Inspect shared policy | 2 | W05.9 · openWallet |
| [W05.10 · Edit a policy](#screen-w0510) | Compare policy versions | 2 | W05.10 · openWallet |
| [W05.15 · Select agents](#screen-w0515) | Select agents to suspend | 3 | W05.15 · openWallet |
| [W05.16 · Suspend a group](#screen-w0516) | Confirm suspension | 3 | W05.16 · openWallet |
| [W05.17 · Suspension receipt](#screen-w0517) | Check each suspension | 3 | W05.17 · openWallet |
| [W05.18 · Lift a suspension](#screen-w0518) | Verify before resuming | 3 | W05.18 · openWallet |
| [W06.1 · Delegation tree](#screen-w061) | Inspect the delegation chain | 2 | W06.1 · openWallet |
| [W06.2 · Assign a subagent](#screen-w062) | Choose a verified child | 3 | W06.2 · openWallet |
| [W06.3 · Permissions](#screen-w063) | Narrow child permissions | 3 | W06.3 · openWallet |
| [W06.4 · Further delegation](#screen-w064) | Allow another handoff | 3 | W06.4 · openWallet |
| [W06.5 · Review assignment](#screen-w065) | Review the child assignment | 3 | W06.5 · openWallet |
| [W06.6 · Delegation depth](#screen-w066) | Check remaining depth | 4 | W06.6 · openWallet |
| [W06.16 · Blocked request](#screen-w0616) | Why the branch is blocked | 3 | W06.16 · openWallet |
| [W06.7 · Pending requests](#screen-w067) | Open pending assignments | 2 | W12.1 · openWallet |
| [W06.8 · Review a request](#screen-w068) | Review the live parent | 2 | W06.8 · openWallet |
| [W06.9 · Deny a request](#screen-w069) | Deny this assignment | 2 | W12.14 · openWallet |
| [W06.10 · Approved access](#screen-w0610) | Inspect approved child access | 3 | W06.10 · openWallet |
| [W06.11 · Manage a branch](#screen-w0611) | Inspect one branch | 3 | W06.11 · openWallet |
| [W06.12 · Revoke a branch](#screen-w0612) | Revoke this branch | 3 | W06.12 · openWallet |
| [W06.13 · Revoke all delegations](#screen-w0613) | Revoke all delegations | 2 | W06.13 · openWallet |
| [W06.14 · Access removed](#screen-w0614) | Check removed access | 2 | W06.14 · openWallet |
| [W06.15 · Activity history](#screen-w0615) | Review delegation activity | 2 | W06.15 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-future.csv) for exact source lines and return owners.

**When interrupted.** On uncertain ancestry refuse use pending a live check. Confirmed drift or revocation invalidates derived authority. Reissue only for verified identities through a named human. Preserve other branches and never copy a session or key. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W05.8

**Membership impact** · Suggested label “Compare group membership”

Cancel returns focus to the roster. If membership or policy changed, discard the old comparison and ask for another review.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-02-W05.8](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-02-change-membership) · [View](../../requirements/mobile-previews/W05-08.png) | Name the agents to add and remove and show each effective permission difference before confirmation. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-07-W05.8](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) · [View](../../requirements/mobile-previews/W05-08.png) | Label added, removed and unaffected agents in text. Show restrictions surviving through another group and recheck roster revision. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.9

**Shared policies** · Suggested label “Inspect shared policy”

A group default cannot enlarge an individual grant. Keep policy review separate from changing a category in Requests.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-03-W05.9](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-03-explain-an-action) · [View](../../requirements/mobile-previews/W05-09.png) | Trace the refused export to the applicable version, grant and blocking rule. Link its redacted activity. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-08-W05.9](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-08-compare-a-policy-revision) · [View](../../requirements/mobile-previews/W05-09.png) | List affected groups and distinct wallets once, including grants that would end under a proposed revision. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.10

**Edit a policy** · Suggested label “Compare policy versions”

Confirm only the reviewed version. A concurrent revision requires a new comparison. Relaxing limits never issues authority.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-03-W05.10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-03-explain-an-action) · [View](../../requirements/mobile-previews/W05-10.png) | Show the active grant beside current and proposed restrictions. Identify the rule still blocking export. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |
| [027-US2-W05-08-W05.10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-08-compare-a-policy-revision) · [View](../../requirements/mobile-previews/W05-10.png) | Compare the shorter window or new approval requirement per wallet. Name each grant that would terminate before confirmation. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.15

**Select agents** · Suggested label “Select agents to suspend”

Start unselected. Recheck the named set on confirmation. A newly joined agent never enters an old selection automatically.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-04-W05.15](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-04-suspend-selectively) · [View](../../requirements/mobile-previews/W05-15.png) | Distinguish individual selection from the entire group and preview derived access for each marked agent. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-10-W05.15](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-10-contain-a-selected-set) · [View](../../requirements/mobile-previews/W05-15.png) | List affected wallets and dependent grants. Keep unmarked wallets outside the effect even within the same group. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-12-W05.15](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) · [View](../../requirements/mobile-previews/W05-15.png) | Flag a changed workload separately. Selecting it for a hold cannot legitimize the previous identity. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.16

**Suspend a group** · Suggested label “Confirm suspension”

Preserve the original target list. Block an outdated preview and keep unrelated grants outside this operation.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-04-W05.16](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-04-suspend-selectively) · [View](../../requirements/mobile-previews/W05-16.png) | Name the selected agents, the affected descendants and the separate proof needed to resume each one. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-10-W05.16](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-10-contain-a-selected-set) · [View](../../requirements/mobile-previews/W05-16.png) | Submit only the reviewed set. Track each hold independently and withhold an overall success if any result is missing. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-12-W05.16](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) · [View](../../requirements/mobile-previews/W05-16.png) | Explain that even after the hold ends a changed composition needs new human issuance. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.17

**Suspension receipt** · Suggested label “Check each suspension”

Do not repeat successful holds. Look up uncertain results before retrying a failed wallet. Protect unselected members.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-04-W05.17](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-04-suspend-selectively) · [View](../../requirements/mobile-previews/W05-17.png) | List each agent with its own result and affected access. Keep outstanding failures visible. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-10-W05.17](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-10-contain-a-selected-set) · [View](../../requirements/mobile-previews/W05-17.png) | Separate confirmed, pending and failed holds. Offer targeted follow-up against the original operation. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-12-W05.17](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) · [View](../../requirements/mobile-previews/W05-17.png) | A changed member remains without usable prior grants even if other members resume. Link to identity review. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W05.18

**Lift a suspension** · Suggested label “Verify before resuming”

Remove only the named hold. Failed or unavailable verification leaves it active. No resume operation reissues revoked rights.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US2-W05-04-W05.18](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-04-suspend-selectively) · [View](../../requirements/mobile-previews/W05-18.png) | Verify each chosen agent separately. Report the members still suspended instead of declaring the group restored. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-11-W05.18](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-11-lift-a-hold-safely) · [View](../../requirements/mobile-previews/W05-18.png) | Compare current workload and key, then show surviving holds and restrictions on the affected wallet. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |
| [027-US2-W05-12-W05.18](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) · [View](../../requirements/mobile-previews/W05-18.png) | After confirmed drift require a named human to issue a new scoped grant to the verified identity. A key change or group rule cannot suffice. | US2 · SC-002 · [FR-002](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T021 |

[Screen index](#screen-index)

### Screen W06.1

**Delegation tree** · Suggested label “Inspect the delegation chain”

Show the active branch only to eligible reviewers. Unverified node details cannot authorize a handoff.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-01-W06.1](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · [View](../../requirements/mobile-previews/W06-01.png) | Show each parent, the current delegation right and remaining depth. Display onward delegation off initially. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-05-W06.1](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-05-choose-a-distinct-child) · [View](../../requirements/mobile-previews/W06-01.png) | Trace ordered ancestors, approved wallets and verification state before offering a child. Exclude self and ancestors. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.2

**Assign a subagent** · Suggested label “Choose a verified child”

Reject an unverified or repeated identity before editing permissions. Keep the original tree intact.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-01-W06.2](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · [View](../../requirements/mobile-previews/W06-02.png) | Name the parent and available depth beside the eligible task. The child must use its own identity. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-05-W06.2](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-05-choose-a-distinct-child) · [View](../../requirements/mobile-previews/W06-02.png) | Disable the parent, any ancestor and unverified wallets. Explain the reason beside each option. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.2](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-02.png) | If the parent cannot be checked, stop selection and offer a new live check. Show a confirmed invalid parent as inactive. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.3

**Permissions** · Suggested label “Narrow child permissions”

Never prefill broader rights from group defaults. Proposed terms cannot exceed the smallest ancestor allowance.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-01-W06.3](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · [View](../../requirements/mobile-previews/W06-03.png) | Enable only actions the verified parent may delegate and display the remaining handoffs. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-06-W06.3](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-06-constrain-the-assignment) · [View](../../requirements/mobile-previews/W06-03.png) | Compare resources, actions, expiry, shared uses, audience and purpose with every ancestor. Reject excess instead of silently widening access. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.3](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-03.png) | A lost ancestor check prevents continuing even if the draft was valid earlier. Preserve unrelated branches. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.4

**Further delegation** · Suggested label “Allow another handoff”

Default off. Enabling this setting cannot extend the parent’s remaining depth or transfer its proof.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-01-W06.4](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · [View](../../requirements/mobile-previews/W06-04.png) | Identify the delegation right and show one fewer available level for the new child. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-06-W06.4](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-06-constrain-the-assignment) · [View](../../requirements/mobile-previews/W06-04.png) | Require permission throughout the chain. Explain that a distinct-holder condition is not satisfied by two keys belonging to one person. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.4](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-04.png) | Disable onward access when an ancestor expires or changes. An unknown ancestor requires verification before retry. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.5

**Review assignment** · Suggested label “Review the child assignment”

Confirm the reviewed chain and precise task only. A changed ancestor returns to comparison. Cancel issues no grant.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-01-W06.5](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · [View](../../requirements/mobile-previews/W06-05.png) | Summarize parent, child, task, own proof and remaining depth. Show the onward choice explicitly. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-06-W06.5](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-06-constrain-the-assignment) · [View](../../requirements/mobile-previews/W06-05.png) | Recheck audience, purpose, independent holders, limits and current parent rights together before requesting approval. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.5](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-05.png) | A local approval cannot override missing ancestor evidence. Distinguish a temporary check failure from an ended branch. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.6

**Delegation depth** · Suggested label “Check remaining depth”

Show dependent requests before tightening a limit. A reduced depth cannot reset the shared use budget.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-01-W06.6](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · [View](../../requirements/mobile-previews/W06-06.png) | Preview the remaining count after the new hop. A parent without delegation rights cannot create even one child. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-02-W06.6](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-02-reject-an-invalid-branch) · [View](../../requirements/mobile-previews/W06-06.png) | Reject cycles, new resources, excess uses, later expiry and excessive depth with the specific failed limit. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-07-W06.6](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) · [View](../../requirements/mobile-previews/W06-06.png) | With one level left show zero on the proposed child. Block another hop and list affected descendants before a limit change. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.6](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-06.png) | On a missing depth check keep assignment unavailable. After confirmed parent loss show derived authority inactive. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.16

**Blocked request** · Suggested label “Why the branch is blocked”

Never revive a denied proposal by returning to the tree. Preserve the parent’s independent grant and unaffected siblings.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-02-W06.16](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-02-reject-an-invalid-branch) · [View](../../requirements/mobile-previews/W06-16.png) | Name the exact constraint such as a cycle or exhausted shared allowance. Show that no child was created. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T016 · T017 · T020 · T021 |
| [027-US3-W06-11-W06.16](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-11-trace-a-blocked-descendant) · [View](../../requirements/mobile-previews/W06-16.png) | Identify the invalidating ancestor in a safe linked result and return to the inactive branch for fresh eligible issuance. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.16](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-16.png) | Offer Check again only for unavailable evidence. Confirmed revocation removes derived authority even after local approval. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.7

**Pending requests** · Suggested label “Open pending assignments”

Return only a scoped request reference to W12.1. Refresh eligibility there. A queue entry confers no permission.

**Return.** W06.7 → W12.1 · openWallet · 029/US1 · MVP. Recheck at step 13. The source remains deferred Future.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-03-W06.7](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-03-decide-a-request) · [View](../../requirements/mobile-previews/W06-07.png) | List the parent, child and precise task together for an eligible reviewer. Keep any independent-holder requirement visible. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |
| [027-US3-W06-08-W06.7](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) · [View](../../requirements/mobile-previews/W06-07.png) | Give both agents distinct accessible labels. Returning from an abandoned review refreshes the current pending state once. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.8

**Review a request** · Suggested label “Review the live parent”

Cancel leaves an eligible pending request undecided. If state changed, show the authoritative outcome without applying this decision.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-03-W06.8](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-03-decide-a-request) · [View](../../requirements/mobile-previews/W06-08.png) | Verify reviewer separation and live parent authority for this child and task. Approval still requires the child’s proof at use. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |
| [027-US3-W06-08-W06.8](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) · [View](../../requirements/mobile-previews/W06-08.png) | Repeat named identities and read current scope. A stale or already decided request has no active approval control. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.9

**Deny a request** · Suggested label “Deny this assignment”

W12.14 must resolve the original request identity. Do not attach the denial to another pending task or disclose sensitive text.

**Return.** W06.9 → W12.14 · openWallet · 029/US1 · MVP. Recheck at step 13. The source remains deferred Future.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-03-W06.9](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-03-decide-a-request) · [View](../../requirements/mobile-previews/W06-09.png) | Confirm the named child task and close it without issuing authority. Keep the parent’s grant intact. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |
| [027-US3-W06-08-W06.9](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) · [View](../../requirements/mobile-previews/W06-09.png) | Distinguish leaving the denial sheet from confirming it. A repeat visit shows the existing decision without another write. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.10

**Approved access** · Suggested label “Inspect approved child access”

An approval cannot bypass fresh proof, narrower terms or a changed parent. Do not expose a parent key or session.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-03-W06.10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-03-decide-a-request) · [View](../../requirements/mobile-previews/W06-10.png) | Show the exact approved assignment and outstanding child proof requirement. No task starts when this receipt opens. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |
| [027-US3-W06-09-W06.10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-09-use-a-child-grant) · [View](../../requirements/mobile-previews/W06-10.png) | Require the child’s own live proof and current ancestors at use. Charge the shared remaining allowance once. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-10.png) | Refuse action if parent status is unknown. Mark a confirmed revoked chain inactive and leave other branches alone. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.11

**Manage a branch** · Suggested label “Inspect one branch”

Resolve live ancestry before any use. Changed scope requires a new comparison rather than a wider withdrawal.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-04-W06.11](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-04-withdraw-delegated-access) · [View](../../requirements/mobile-previews/W06-11.png) | List descendants and pending requests under the chosen branch, with a separate option to review all delegations. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |
| [027-US3-W06-09-W06.11](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-09-use-a-child-grant) · [View](../../requirements/mobile-previews/W06-11.png) | Show the source of each grant and the current shared limits. A child cannot inherit a parent’s session. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.11](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-11.png) | Flag unknown checks separately from expired or changed ancestors. Block the affected branch while preserving siblings. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.12

**Revoke a branch** · Suggested label “Revoke this branch”

Require explicit confirmation of current descendants. A stale preview cannot expand to another branch.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-04-W06.12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-04-withdraw-delegated-access) · [View](../../requirements/mobile-previews/W06-12.png) | Identify the root of the selected branch and invalidate all its derived rights immediately upon confirmation. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |
| [027-US3-W06-10-W06.12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-10-limit-revocation-to-the-chosen-scope) · [View](../../requirements/mobile-previews/W06-12.png) | Close affected pending requests so late approvals cannot restore rights. Preserve the parent’s own grant and unrelated branches. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |
| [027-US3-W06-12-W06.12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [View](../../requirements/mobile-previews/W06-12.png) | On verified revocation show every dependent grant inactive. An uncertain result requires checking the original scope before retry. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T018 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.13

**Revoke all delegations** · Suggested label “Revoke all delegations”

Distinguish all delegations under this parent from the parent’s own authority. Cancel preserves the full tree.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-04-W06.13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-04-withdraw-delegated-access) · [View](../../requirements/mobile-previews/W06-13.png) | Count all affected branches, descendants and pending decisions. Require separate confirmation of this wider selection. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |
| [027-US3-W06-10-W06.13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-10-limit-revocation-to-the-chosen-scope) · [View](../../requirements/mobile-previews/W06-13.png) | End every derived grant under the reviewed parent at once and invalidate pending approvals without affecting another parent. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.14

**Access removed** · Suggested label “Check removed access”

Never claim completion from a submitted withdrawal. Reconcile unknown outcomes and keep affected use blocked.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-04-W06.14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-04-withdraw-delegated-access) · [View](../../requirements/mobile-previews/W06-14.png) | Show the confirmed chain and affected descendants in the receipt. Link to the corresponding activity entry. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |
| [027-US3-W06-10-W06.14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-10-limit-revocation-to-the-chosen-scope) · [View](../../requirements/mobile-previews/W06-14.png) | Distinguish a single-branch receipt from all delegations. Show surviving independent grants and closed requests. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |

[Screen index](#screen-index)

### Screen W06.15

**Activity history** · Suggested label “Review delegation activity”

Limit history to authorized viewers and safe identifiers. Opening a result never replays the operation.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [027-US3-W06-04-W06.15](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-04-withdraw-delegated-access) · [View](../../requirements/mobile-previews/W06-15.png) | Link the confirmed withdrawal to its original scope and descendant outcomes. Keep unrelated branches separate. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |
| [027-US3-W06-11-W06.15](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-11-trace-a-blocked-descendant) · [View](../../requirements/mobile-previews/W06-15.png) | Show the blocking ancestor and the refusal together. Returning to the tree shows inactive rights and the need for fresh issuance. | US3 · SC-003 · [FR-003](../../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) | T019 · T017 · T020 · T021 |

[Screen index](#screen-index)
