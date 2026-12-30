# 028 · Risk, policy preview and credential safeguards

**openWallet · Future 12 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-future.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-agent-protection/design.md#deferred-future-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Count each wallet once at its highest current risk and show incomplete evidence separately. Require an independent branch decision before containment.

**Predecessors** · [027](../027-mobile-agent-management/delivery-baseline.md)

Use the 027 branch and grant identities. Reuse W10.2 for a scoped response, W09.1 for projected rotation and W13.1 at 029 for projected reviews. Navigation never creates work or authority.

**What stays separate.** Compare W07.14 separately with W10.2 and W08.11 with W09.1. Keep W08.10 in preview mode at W13.1. Draft, monitored, enforced and historical versions have different effects. The consuming system supplies a single vocabulary and current binding. A replacement is never evidence that the old credential was rejected.

## Screen index

57 deferred combinations · 19 scenarios · 24 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W07.2 · Category filter](#screen-w072) | Filter portfolio risk | 2 | W07.2 · openWallet |
| [W07.13 · Investigate](#screen-w0713) | Investigate the affected branch | 3 | W07.13 · openWallet |
| [W07.14 · Suspend a branch](#screen-w0714) | Review branch suspension | 3 | W10.2 · openWallet |
| [W08.1 · Security policies](#screen-w081) | Draft a security policy | 2 | W08.1 · openWallet |
| [W08.2 · Policy scope](#screen-w082) | Choose the policy scope | 2 | W08.2 · openWallet |
| [W08.3 · Risk thresholds](#screen-w083) | Define risk thresholds | 2 | W08.3 · openWallet |
| [W08.4 · Automatic suspension](#screen-w084) | Set suspension conditions | 2 | W08.4 · openWallet |
| [W08.5 · Permission reviews](#screen-w085) | Plan permission reviews | 2 | W08.5 · openWallet |
| [W08.6 · Credential rotation](#screen-w086) | Set rotation conditions | 2 | W08.6 · openWallet |
| [W08.7 · Preview impact](#screen-w087) | Preview policy impact | 2 | W08.7 · openWallet |
| [W08.8 · Affected branch](#screen-w088) | Inspect a projected branch | 2 | W08.8 · openWallet |
| [W08.9 · Risk changes](#screen-w089) | Compare risk changes | 2 | W08.9 · openWallet |
| [W08.10 · Review queue](#screen-w0810) | Preview review workload | 3 | W13.1 · openWallet |
| [W08.11 · Rotation queue](#screen-w0811) | Preview rotation workload | 2 | W09.1 · openWallet |
| [W08.12 · Agent impact](#screen-w0812) | Inspect one agent’s impact | 2 | W08.12 · openWallet |
| [W08.13 · Compare versions](#screen-w0813) | Compare exact versions | 3 | W08.13 · openWallet |
| [W08.14 · Activation options](#screen-w0814) | Choose observation or enforcement | 3 | W08.14 · openWallet |
| [W08.15 · Monitor only](#screen-w0815) | Observe without enforcing | 3 | W08.15 · openWallet |
| [W08.16 · Confirm enforcement](#screen-w0816) | Confirm policy enforcement | 3 | W08.16 · openWallet |
| [W08.17 · Policy receipt](#screen-w0817) | Check activation outcomes | 3 | W08.17 · openWallet |
| [W08.18 · Policy history](#screen-w0818) | Inspect policy history | 3 | W08.18 · openWallet |
| [W09.3 · Automatic rotation](#screen-w093) | Plan automatic rotation | 2 | W09.3 · openWallet |
| [W09.4 · Policy preview](#screen-w094) | Preview the rotation policy | 2 | W09.4 · openWallet |
| [W09.5 · Rotation eligibility](#screen-w095) | Check rotation eligibility | 2 | W09.5 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-future.csv) for exact source lines and return owners.

**When interrupted.** An unavailable or unknown consumer binding blocks affected decisions. Keep prior enforcement intact after a rejected change. Do not restore descendants automatically, infer external sign-out or mark an old key retired from a successful replacement. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W07.2

**Category filter** · Suggested label “Filter portfolio risk”

Incomplete evidence remains a separate state. A category filter changes the list only. Never equate missing evidence with low risk.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US1-W07-01-W07.2](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-01-prioritize-agents) · [View](../../requirements/mobile-previews/W07-02.png) | Show scoped agents, current reasons and freshness. Every finding for the same identity opens the same profile. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |
| [028-US1-W07-05-W07.2](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) · [View](../../requirements/mobile-previews/W07-02.png) | Count each visible agent at its highest current level once. Announce distinct agents and overlapping findings as separate totals. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |

[Screen index](#screen-index)

### Screen W07.13

**Investigate** · Suggested label “Investigate the affected branch”

Preserve the original event and time. Viewing a warning never suspends a wallet or rotates a credential.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US1-W07-03-W07.13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-03-route-to-response) · [View](../../requirements/mobile-previews/W07-13.png) | Route an expiry to its credential review and an incident to the implicated branch. Ask for a separate containment decision. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |
| [028-US1-W07-10-W07.13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-10-investigate-before-containment) · [View](../../requirements/mobile-previews/W07-13.png) | Show the original alert and affected descendants beside local hold and provider status. Unknown remote work stays open. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |
| [028-US1-W07-12-W07.13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) · [View](../../requirements/mobile-previews/W07-13.png) | If composition changed, block affected use and list unconfirmed descendant results. Identity change alone proves no revocation. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |

[Screen index](#screen-index)

### Screen W07.14

**Suspend a branch** · Suggested label “Review branch suspension”

Open W10.2 with the exact incident and affected tree. No action on navigation. An independent branch remains untouched.

**Return.** W07.14 → W10.2 · openWallet · 028/US1 · MVP. Recheck at step 12. The source remains deferred Future.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US1-W07-03-W07.14](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-03-route-to-response) · [View](../../requirements/mobile-previews/W07-14.png) | Require the authorized responder to confirm this branch separately before a hold. Preserve the original evidence. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |
| [028-US1-W07-10-W07.14](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-10-investigate-before-containment) · [View](../../requirements/mobile-previews/W07-14.png) | After confirmation show local blocking, descendant revocation, remote sign-out and old credential retirement as distinct dated outcomes. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |
| [028-US1-W07-12-W07.14](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) · [View](../../requirements/mobile-previews/W07-14.png) | Keep uncertain descendants contained and the finding open. Require positive confirmation and individual restoration, never a blanket resume. | US1 · SC-001 · [FR-001](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-001) | T005 · T006 · T009 · T020 |

[Screen index](#screen-index)

### Screen W08.1

**Security policies** · Suggested label “Draft a security policy”

A draft and an active version have distinct names and states. Discard returns to unchanged enforcement.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-01-W08.1](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · [View](../../requirements/mobile-previews/W08-01.png) | Summarize scope, risk conditions, holds, reviews and rotation as editable sections. No draft creates work. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-05-W08.1](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-05-draft-measurable-triggers) · [View](../../requirements/mobile-previews/W08-01.png) | Name the active comparison version, affected population and exceptions. Show missing boundaries before preview. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.2

**Policy scope** · Suggested label “Choose the policy scope”

Do not silently include a new group after review. Recompute the population whenever a selection changes.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-01-W08.2](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · [View](../../requirements/mobile-previews/W08-02.png) | Identify direct targets, covered descendants and exclusions before defining triggers. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-05-W08.2](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-05-draft-measurable-triggers) · [View](../../requirements/mobile-previews/W08-02.png) | Show exact group and wallet boundaries beside the active revision. Cancel discards the proposed population. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.3

**Risk thresholds** · Suggested label “Define risk thresholds”

Block overlapping, contradictory or unmeasurable ranges. Never round a displayed boundary into another risk level.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-01-W08.3](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · [View](../../requirements/mobile-previews/W08-03.png) | Explain the trigger at the boundary and which exclusions apply. Show the prior rule alongside the draft. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-05-W08.3](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-05-draft-measurable-triggers) · [View](../../requirements/mobile-previews/W08-03.png) | Label units and inclusive or exclusive endpoints. Preview values below, at and above the threshold before continuing. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.4

**Automatic suspension** · Suggested label “Set suspension conditions”

An unapproved condition never suspends an agent. Keep manual response available as a separate decision.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-01-W08.4](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · [View](../../requirements/mobile-previews/W08-04.png) | Name the qualifying event, branch and exceptions. Distinguish direct targets from affected descendants. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-06-W08.4](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-06-separate-automatic-actions) · [View](../../requirements/mobile-previews/W08-04.png) | Show timing and approval conditions for the hold. Mark cases requiring a person and create no incident from the draft. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.5

**Permission reviews** · Suggested label “Plan permission reviews”

Review dates cannot renew, extend or authorize a grant. Leave existing reviews unchanged while editing.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-01-W08.5](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · [View](../../requirements/mobile-previews/W08-05.png) | Show eligible grants, proposed cadence and exclusions. Identify the current policy used as the comparison. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-06-W08.5](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-06-separate-automatic-actions) · [View](../../requirements/mobile-previews/W08-05.png) | Name the review trigger, recipient, timing and required decisions. Unresolved assignment remains manual and unqueued. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.6

**Credential rotation** · Suggested label “Set rotation conditions”

Never replace a credential from the editor. Keep the enforcing version in effect through cancellation.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-01-W08.6](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · [View](../../requirements/mobile-previews/W08-06.png) | Show targeted credential purpose, custodian, timing and exclusion rules before preview. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-06-W08.6](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-06-separate-automatic-actions) · [View](../../requirements/mobile-previews/W08-06.png) | Separate eligible automation from owner or provider approval. A proposed schedule creates no replacement or key retirement. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.7

**Preview impact** · Suggested label “Preview policy impact”

Invalidate the comparison after any new population or policy version. Preview is read-only.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-02-W08.7](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [View](../../requirements/mobile-previews/W08-07.png) | Show old and proposed risk, affected branches, projected reviews and rotations in separate totals. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-07-W08.7](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-07-preview-affected-branches) · [View](../../requirements/mobile-previews/W08-07.png) | Count distinct direct matches and inherited holds separately. Identify unaffected siblings and label all effects projected. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.8

**Affected branch** · Suggested label “Inspect a projected branch”

Keep navigation within the same comparison. A changed tree requires a fresh branch preview.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-02-W08.8](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [View](../../requirements/mobile-previews/W08-08.png) | Trace projected effects from the direct match through each named descendant without holding a wallet. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-07-W08.8](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-07-preview-affected-branches) · [View](../../requirements/mobile-previews/W08-08.png) | Show current and projected risk by agent. Label inherited holds and unaffected siblings in words. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.9

**Risk changes** · Suggested label “Compare risk changes”

An unavailable assessment stays unknown. Returning to the preview cannot update live risk or issue work.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-02-W08.9](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [View](../../requirements/mobile-previews/W08-09.png) | List previous and proposed levels with the specific changed trigger for each affected identity. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-07-W08.9](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-07-preview-affected-branches) · [View](../../requirements/mobile-previews/W08-09.png) | Separate a direct risk change from an inherited suspension. Invalidate a count when the policy or roster changes. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.10

**Review queue** · Suggested label “Preview review workload”

Open W13.1 in comparison mode only. A projected row is neither an existing review nor permission to create one.

**Return.** W08.10 → W13.1 · openWallet · 029/US2 · Beta. Recheck at step 13. The source remains deferred Future.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-02-W08.10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [View](../../requirements/mobile-previews/W08-10.png) | Show projected grant reviews beside current work. Preserve the compared policy version on return. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-08-W08.10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) · [View](../../requirements/mobile-previews/W08-10.png) | Label proposed dates, owners and deadlines separately. Back restores this comparison without scheduling or sending notices. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-12-W08.10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [View](../../requirements/mobile-previews/W08-10.png) | Show the consumer’s approval term, version and meaning. If removed, invalidate the projection and block activation until refreshed. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.11

**Rotation queue** · Suggested label “Preview rotation workload”

Reuse W09.1 as a read-only comparison. Keep current expiry and unresolved retirement work visible separately.

**Return.** W08.11 → W09.1 · openWallet · 028/US3 · Beta. Recheck at step 12. The source remains deferred Future.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-02-W08.11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [View](../../requirements/mobile-previews/W08-11.png) | Show the projected credential list with custodian and expiry. No key or replacement is created. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-08-W08.11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) · [View](../../requirements/mobile-previews/W08-11.png) | Separate existing rotation work from hypothetical actions. Return to the same draft and recheck its revision. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.12

**Agent impact** · Suggested label “Inspect one agent’s impact”

Never change a wallet from the preview. A stale profile requires a refreshed comparison.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-02-W08.12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [View](../../requirements/mobile-previews/W08-12.png) | For the named agent show risk before and after, derived holds, planned reviews and credential work. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-08-W08.12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) · [View](../../requirements/mobile-previews/W08-12.png) | Distinguish proposed actions from existing holds or approvals. Return to the original filtered comparison unchanged. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.13

**Compare versions** · Suggested label “Compare exact versions”

Bind this preview to population, live policy and the consuming system’s vocabulary. Any relevant change invalidates it.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-02-W08.13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-02-preview-impact) · [View](../../requirements/mobile-previews/W08-13.png) | List the active and proposed revisions with per-rule differences, affected agents and projected actions. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-09-W08.13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-09-observe-without-acting) · [View](../../requirements/mobile-previews/W08-13.png) | Identify the rule that would remain enforced alongside a monitored draft. Observation cannot apply the proposal. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-12-W08.13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [View](../../requirements/mobile-previews/W08-13.png) | Show authoritative source, version and plain meaning. A missing or unknown approval term blocks the draft without a wallet substitute. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.14

**Activation options** · Suggested label “Choose observation or enforcement”

No change until a valid mode is explicitly confirmed. Preserve the previous policy when canceled.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-03-W08.14](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) · [View](../../requirements/mobile-previews/W08-14.png) | Offer Monitor only first. Explain that observing a match leaves wallets, grants and credentials unchanged. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-09-W08.14](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-09-observe-without-acting) · [View](../../requirements/mobile-previews/W08-14.png) | Compare a hypothetical observation against an explicit enforcement decision. Never enqueue work from selecting a mode. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-12-W08.14](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [View](../../requirements/mobile-previews/W08-14.png) | If consumer terms changed since comparison, disable enforcement and link back to the changed binding. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.15

**Monitor only** · Suggested label “Observe without enforcing”

Keep the existing enforcement version active. Monitoring cannot issue authority, a hold, a review request or a replacement.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-03-W08.15](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) · [View](../../requirements/mobile-previews/W08-15.png) | Label results “Would match” and show predicted actions separately from actual operations. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-09-W08.15](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-09-observe-without-acting) · [View](../../requirements/mobile-previews/W08-15.png) | Attribute hypothetical matches to the monitored version. Keep the active policy’s results in a distinct list. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T011 · T012 · T014 · T020 |
| [028-US2-W08-12-W08.15](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [View](../../requirements/mobile-previews/W08-15.png) | Mark obsolete consumer terms unavailable. Observation never creates a permissive interpretation or approves a grant. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.16

**Confirm enforcement** · Suggested label “Confirm policy enforcement”

Require the authorized owner, current comparison and effective time. Cancel or stale proof leaves the previous version active.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-04-W08.16](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-04-enable-enforcement) · [View](../../requirements/mobile-previews/W08-16.png) | Name the exact version, scope and start time. Only the reviewed rules may become effective on confirmation. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |
| [028-US2-W08-10-W08.16](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-10-confirm-the-exact-version) · [View](../../requirements/mobile-previews/W08-16.png) | Distinguish current matches from future events. Recheck authority, population and policy version immediately before accepting. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |
| [028-US2-W08-12-W08.16](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [View](../../requirements/mobile-previews/W08-16.png) | Recheck live consumer bindings. A removed or unrecognized term blocks activation and unsupported new decisions pending another preview. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.17

**Policy receipt** · Suggested label “Check activation outcomes”

Activation and triggered work have independent results. Reconcile the original activation before any follow-up.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-04-W08.17](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-04-enable-enforcement) · [View](../../requirements/mobile-previews/W08-17.png) | Show the confirmed version, effective scope and time. Keep earlier versions accessible to authorized reviewers. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |
| [028-US2-W08-11-W08.17](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-11-reconcile-activation) · [View](../../requirements/mobile-previews/W08-17.png) | Name actor and affected agents. Show each trigger as completed, pending or failed and route only unresolved work. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |
| [028-US2-W08-12-W08.17](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [View](../../requirements/mobile-previews/W08-17.png) | If a binding changed before activation, report the rejected attempt and prior active version. Claims based on unsupported terms remain blocked. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W08.18

**Policy history** · Suggested label “Inspect policy history”

History is read-only. Reopening an old version cannot restore its authority or repeat a triggered action.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US2-W08-04-W08.18](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-04-enable-enforcement) · [View](../../requirements/mobile-previews/W08-18.png) | Link each confirmed policy change and its failures to the exact approved version and effective time. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |
| [028-US2-W08-11-W08.18](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-11-reconcile-activation) · [View](../../requirements/mobile-previews/W08-18.png) | Show previous and current versions with actor, population and dated individual results. Preserve outstanding failures separately. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |
| [028-US2-W08-12-W08.18](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [View](../../requirements/mobile-previews/W08-18.png) | Keep a refused draft distinct from an activation. Record the binding revision at comparison and require a new live check. | US2 · SC-002 · [FR-002](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-002) | T013 · T012 · T014 · T020 |

[Screen index](#screen-index)

### Screen W09.3

**Automatic rotation** · Suggested label “Plan automatic rotation”

Scheduling is a proposal. Preserve existing credentials and authority until a separately qualified and approved operation.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US3-W09-01-W09.3](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-01-plan-rotation) · [View](../../requirements/mobile-previews/W09-03.png) | Identify agent, purpose, custodian, current expiry and supported timing. Show manual approval where unattended rotation is forbidden. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |
| [028-US3-W09-06-W09.3](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-06-determine-rotation-eligibility) · [View](../../requirements/mobile-previews/W09-03.png) | Exclude unsupported credentials from automation. Offer a manual review path without starting a switch. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |

[Screen index](#screen-index)

### Screen W09.4

**Policy preview** · Suggested label “Preview the rotation policy”

Do not treat a scheduled replacement as proof the old key stopped working. Refresh changed eligibility before any decision.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US3-W09-01-W09.4](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-01-plan-rotation) · [View](../../requirements/mobile-previews/W09-04.png) | List impacted agents and versions with their expiry and planned timing. Keep unresolved retirements separate. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |
| [028-US3-W09-06-W09.4](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-06-determine-rotation-eligibility) · [View](../../requirements/mobile-previews/W09-04.png) | Compare eligible changes, policy exclusions and required approvals per custodian. No draft creates an active replacement. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |

[Screen index](#screen-index)

### Screen W09.5

**Rotation eligibility** · Suggested label “Check rotation eligibility”

A missing capability or proof routes to review. Never rotate a linked service secret through wallet authority alone.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US3-W09-01-W09.5](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-01-plan-rotation) · [View](../../requirements/mobile-previews/W09-05.png) | Show current role, purpose, expiry and custody with the exact reason automation is allowed or withheld. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |
| [028-US3-W09-06-W09.5](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-06-determine-rotation-eligibility) · [View](../../requirements/mobile-previews/W09-05.png) | Name the required manual approver for restricted changes. A link to openPass carries no approval and starts no operation. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |

[Screen index](#screen-index)
