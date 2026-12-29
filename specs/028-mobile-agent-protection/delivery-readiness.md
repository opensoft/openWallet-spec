# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Brett approved the written criteria · 2026-12-28 · Design and specification only · Implementation on hold**

[Combined approval](../../requirements/mobile-delivery-readiness.md#approved-decisions) · [Feature order](../../requirements/mobile-delivery-readiness.md#feature-order) · [Reviewer checklist](checklists/delivery-readiness.md) · [Delivery plan](delivery-plan.md) · [Approved scope](spec.md) · [OpenSpec](../../openspec/changes/define-mobile-agent-protection/design.md)

**Dependent on 027.** The approved plan covers 3 stories, 20 open tasks and 48 primary cases. It leaves the exact delivery revision, responsible owner, client selection and execution decision open.

## First story

**Contain the affected branch** · T001–T009 including setup and foundation · 23 primary cases

Identify the affected branch before reporting containment. A local hold can be effective while external sign-out and old-key rejection remain unknown.

**Scope to settle** · Name the authoritative policy vocabulary and version, consuming verifier and signer evidence required for cutover. Monitoring has no enforcement effect.

| MVP only | Beta only | Future only | Multiple tiers |
| --- | --- | --- | --- |
| 3 | 8 | 0 | 12 |

These are first-story case counts by original preview tier. A single tier cannot cover every original route in this first story. Use the [case evidence map](../../requirements/mobile-delivery-readiness/case-evidence.csv) for the exact routes and the [approved acceptance map](acceptance.md) for the full conditions.

| Criterion | Story | Primary task | Route tiers |
| --- | --- | --- | --- |
| [W07-12 · Show incomplete containment evidence](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) | US1 | T005 | Beta, Future |
| [W10-11 · Hold an unresolved branch](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | US1 | T007 | MVP, Beta |
| [W09-10 · Distinguish failures across cutover](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) | US3 | T018 | MVP |

## Open decisions

| Open item | When it matters | Evidence still needed |
| --- | --- | --- |
| 3.1 | Scope review | Review of trade-offs, current authority and tiers, accessible names, cancellation, interrupted results and loss of access. |
| 3.2 | Before implementation | Named owner, revision, clients, tiers, dependencies, selected cases, evidence mapping and explicit exclusions. |
| 3.3 | Before implementation | Separate recorded product and security decisions for the selected scope. Build, device and release results remain independent. |

[OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-protection/tasks.md#3-prepare-a-separate-implementation-handoff) · [Proposed reviewer roles](../../requirements/mobile-delivery-readiness/open-reviews.csv). No person has been assigned by this review. These items remain open after design approval.

## Dependency evidence

| Prior example | US1 reference | Boundary at entry | Approved receiving example |
| --- | --- | --- | --- |
| 027 · [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) | [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · T007 | Withhold proof for one descendant, then confirm drift. Keep the unresolved branch held and preserve revocation when evidence returns. | [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · US1 |

The receiving examples already fall within US1. Each still needs evidence from both sides at the selected revisions. [Handoffs with task references](../../requirements/mobile-delivery-readiness/handoffs.csv).

### Later returns

| Entry | Feature order | Condition still to prove |
| --- | --- | --- |
| W08.10 → W13.1 | 028 → 029 | Scheduling a review does not change grant validity. |

## Evidence limits

| Story | Cases | Primary tasks | View | Flow | Cases spanning tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | 23 | T005, T007, T008 | T006 | T009 | 12 |
| US2 | 12 | T011, T013 | T012 | T014 | 0 |
| US3 | 13 | T016, T018 | T017 | T019 | 5 |

The approved coverage table gives 7 tasks primary cases. The other 13 support setup, records, views, flows or the final check. Keep the view and flow observations separate from the rule result. Retain [T020](tasks.md#phase-6--polish-and-cross-cutting-concerns) after the last story.

All 15 planned Python files fall under this feature’s final directory selector. Keep source-tree discovery, installation and native provider support separate. The pinned package list does not include the proposed mobile namespace.

## Stop and resume

Preserve the local hold while a provider is unreachable. Resolve the active signer without a repeat switch or rollback to a compromised credential. Restore each eligible child separately.

**Minimum record** · Record policy revision, affected aliases, admission and hold order, cutover, retirement and external closure separately. Retain unknown outcomes. Exclude old and new key values and raw incident payloads.

[Planned task coverage](tasks.md#acceptance-coverage) · [Later qualification](quickstart.md#later-qualification) · [Approved baseline](delivery-baseline.md) · [Evidence rules](../../requirements/mobile-delivery-readiness.md#e05)
