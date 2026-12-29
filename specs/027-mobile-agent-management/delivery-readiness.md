# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Brett approved the written criteria · 2026-12-28 · Design and specification only · Implementation on hold**

[Combined approval](../../requirements/mobile-delivery-readiness.md#approved-decisions) · [Feature order](../../requirements/mobile-delivery-readiness.md#feature-order) · [Reviewer checklist](checklists/delivery-readiness.md) · [Delivery plan](delivery-plan.md) · [Approved scope](spec.md) · [OpenSpec](../../openspec/changes/define-mobile-agent-management/design.md)

**Dependent on 026.** The approved plan covers 3 stories, 21 open tasks and 38 primary cases. It leaves the exact delivery revision, responsible owner, client selection and execution decision open.

## First story

**Register a verified agent once** · T001–T009 including setup and foundation · 14 primary cases

Require accountable ownership and exact composition before use. Missing declarations block the decision. Confirmed drift invalidates affected authority, including derived grants.

**Scope to settle** · Identify the declaration source and version, accountable holder and policy limits for the entire ancestry. Distinguish group membership from a newly issued grant.

| MVP only | Beta only | Future only | Multiple tiers |
| --- | --- | --- | --- |
| 7 | 1 | 0 | 6 |

These are first-story case counts by original preview tier. A single tier cannot cover every original route in this first story. Use the [case evidence map](../../requirements/mobile-delivery-readiness/case-evidence.csv) for the exact routes and the [approved acceptance map](acceptance.md) for the full conditions.

| Criterion | Story | Primary task | Route tiers |
| --- | --- | --- | --- |
| [W04-07 · Establish accountability](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) | US1 | T005 | MVP, Beta |
| [W04-13 · Distinguish missing proof from drift](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) | US1 | T007 | MVP |
| [W06-12 · Reject an unavailable ancestor](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) | US3 | T018 | Future |

## Open decisions

| Open item | When it matters | Evidence still needed |
| --- | --- | --- |
| 3.1 | Scope review | Review of trade-offs, current authority and tiers, accessible names, cancellation, interrupted results and loss of access. |
| 3.2 | Before implementation | Named owner, revision, clients, tiers, dependencies, selected cases, evidence mapping and explicit exclusions. |
| 3.3 | Before implementation | Separate recorded product and security decisions for the selected scope. Build, device and release results remain independent. |

[OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-agent-management/tasks.md#3-prepare-a-separate-implementation-handoff) · [Proposed reviewer roles](../../requirements/mobile-delivery-readiness/open-reviews.csv). No person has been assigned by this review. These items remain open after design approval.

## Dependency evidence

| Prior example | US1 reference | Boundary at entry | Approved receiving example |
| --- | --- | --- | --- |
| 026 · [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) | [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) · T005 | Offer custody evidence for the wrong purpose. Refuse the assignment and show the missing accountable holder. | [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) · US1 |

The receiving examples already fall within US1. Each still needs evidence from both sides at the selected revisions. [Handoffs with task references](../../requirements/mobile-delivery-readiness/handoffs.csv).

### Later returns

| Entry | Feature order | Condition still to prove |
| --- | --- | --- |
| W06.7 → W12.1 | 027 → 029 | A pending request grants no child authority. |
| W06.9 → W12.14 | 027 → 029 | Only the matching reviewer decision can deny the request. |

## Evidence limits

| Story | Cases | Primary tasks | View | Flow | Cases spanning tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | 14 | T005, T007, T008 | T006 | T009 | 6 |
| US2 | 12 | T011, T013 | T012 | T014 | 9 |
| US3 | 12 | T016, T018, T019 | T017 | T020 | 0 |

The approved coverage table gives 8 tasks primary cases. The other 13 support setup, records, views, flows or the final check. Keep the view and flow observations separate from the rule result. Retain [T021](tasks.md#phase-6--polish-and-cross-cutting-concerns) after the last story.

All 15 planned Python files fall under this feature’s final directory selector. Keep source-tree discovery, installation and native provider support separate. The pinned package list does not include the proposed mobile namespace.

## Stop and resume

Keep the affected branch blocked when proof is missing. Confirmed revocation survives group resumption. A pending W12 review cannot issue a grant or consume the last use.

**Minimum record** · Record composition version, proof verdict, accountable holder alias, grant lineage and shared remaining use. Keep raw prompts, keys and live workload credentials outside evidence.

[Planned task coverage](tasks.md#acceptance-coverage) · [Later qualification](quickstart.md#later-qualification) · [Approved baseline](delivery-baseline.md) · [Evidence rules](../../requirements/mobile-delivery-readiness.md#e05)
