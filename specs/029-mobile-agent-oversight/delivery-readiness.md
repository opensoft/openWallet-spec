# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Brett approved the written criteria · 2026-12-28 · Design and specification only · Implementation on hold**

[Combined approval](../../requirements/mobile-delivery-readiness.md#approved-decisions) · [Feature order](../../requirements/mobile-delivery-readiness.md#feature-order) · [Reviewer checklist](checklists/delivery-readiness.md) · [Delivery plan](delivery-plan.md) · [Approved scope](spec.md) · [OpenSpec](../../openspec/changes/define-mobile-agent-oversight/design.md)

**Dependent on 026, 027, 028.** The approved plan covers 3 stories, 20 open tasks and 46 primary cases. It leaves the exact delivery revision, responsible owner, client selection and execution decision open.

## First story

**Decide one bounded request** · T001–T010 including setup and foundation · 25 primary cases

Distinguish a holder from a key and a reviewer assignment from authority. Two approvals by the same holder cannot fill two required holder positions.

**Scope to settle** · Identify the live source of remaining use, current reviewer eligibility, policy terms and independent broker receipts. A historic audit record cannot replace current authorization.

| MVP only | Beta only | Future only | Multiple tiers |
| --- | --- | --- | --- |
| 10 | 2 | 1 | 12 |

These are first-story case counts by original preview tier. A single tier cannot cover every original route in this first story. Use the [case evidence map](../../requirements/mobile-delivery-readiness/case-evidence.csv) for the exact routes and the [approved acceptance map](acceptance.md) for the full conditions.

| Criterion | Story | Primary task | Route tiers |
| --- | --- | --- | --- |
| [W11-10 · Spend a shared limit once](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) | US1 | T006 | MVP |
| [W12-13 · Prevent duplicate holder approval](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) | US1 | T009 | MVP, Future |
| [W14-10 · Retain independent outcomes](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) | US3 | T016 | MVP, Beta, Future |

## Open decisions

| Open item | When it matters | Evidence still needed |
| --- | --- | --- |
| 3.1 | Scope review | Review of trade-offs, current authority and tiers, accessible names, cancellation, interrupted results and loss of access. |
| 3.2 | Before implementation | Named owner, revision, clients, tiers, dependencies, selected cases, evidence mapping and explicit exclusions. |
| 3.3 | Before implementation | Separate recorded product and security decisions for the selected scope. Build, device and release results remain independent. |

[OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-oversight/tasks.md#3-prepare-a-separate-implementation-handoff) · [Proposed reviewer roles](../../requirements/mobile-delivery-readiness/open-reviews.csv). No person has been assigned by this review. These items remain open after design approval.

## Dependency evidence

| Prior example | US1 reference | Boundary at entry | Approved receiving example |
| --- | --- | --- | --- |
| 026 · [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) | [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · T009 | Present two keys belonging to one person. Count one holder and leave the second approval outstanding. | [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · US1 |
| 027 · [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) | [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · T006 | Lose the ancestor during a race for the last use. Recheck the chain and allow no new debit from a stale approval. | [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · US1 |
| 028 · [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) | [W11-02](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-02-exercise-a-grant) · T006 | Require a current chain and no applicable hold before use. Keep provider reconciliation distinct from the admission. | [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) · US3 |

The first-story references explain the earliest scope. Keep each later example at its assigned story. An early check cannot discharge it. [Handoffs with task references](../../requirements/mobile-delivery-readiness/handoffs.csv).

### Later returns

| Entry | Feature order | Condition still to prove |
| --- | --- | --- |
| W06.7 → W12.1 | 027 → 029 | A pending request grants no child authority. |
| W06.9 → W12.14 | 027 → 029 | Only the matching reviewer decision can deny the request. |
| W08.10 → W13.1 | 028 → 029 | Scheduling a review does not change grant validity. |
| W12.9 → X02.3 | 029 → 013 | A private selection gives no broker authority. |

## Evidence limits

| Story | Cases | Primary tasks | View | Flow | Cases spanning tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | 25 | T006, T008, T009 | T007 | T010 | 12 |
| US2 | 11 | T012, T014 | T013 | T015 | 3 |
| US3 | 10 | T016, T018 | T017 | T019 | 8 |

The approved coverage table gives 7 tasks primary cases. The other 13 support setup, records, views, flows or the final check. Keep the view and flow observations separate from the rule result. Retain [T020](tasks.md#phase-6--polish-and-cross-cutting-concerns) after the last story.

All 14 planned Python files fall under this feature’s final directory selector. Keep source-tree discovery, installation and native provider support separate. The pinned package list does not include the proposed mobile namespace.

## Stop and resume

Preserve a single consumption outcome for the exact operation. Reconcile a lost reply before allowing another use. Keep external termination and admission distinct in history.

**Minimum record** · Record the distinct holder count, policy version, operation alias, authoritative consumption result, broker receipt and any later hold. Preserve unknown delivery separately from denial. Never include raw records or reusable secrets.

[Planned task coverage](tasks.md#acceptance-coverage) · [Later qualification](quickstart.md#later-qualification) · [Approved baseline](delivery-baseline.md) · [Evidence rules](../../requirements/mobile-delivery-readiness.md#e05)
