# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Brett approved the written criteria · 2026-12-28 · Design and specification only · Implementation on hold**

[Combined approval](../../requirements/mobile-delivery-readiness.md#approved-decisions) · [Feature order](../../requirements/mobile-delivery-readiness.md#feature-order) · [Reviewer checklist](checklists/delivery-readiness.md) · [Delivery plan](delivery-plan.md) · [Approved scope](spec.md) · [OpenSpec](../../openspec/changes/define-mobile-wallet-workflows/design.md)

**Independent entry for design review.** The approved plan covers 3 stories, 21 open tasks and 38 primary cases. It leaves the exact delivery revision, responsible owner, client selection and execution decision open.

## First story

**Recognize the wallet and prepare a second device** · T001–T011 including setup and foundation · 12 primary cases

Resolve returning custody before creation. Count independently enrolled endpoints for each credential. An openPass phone registration does not establish wallet recovery.

**Scope to settle** · Name the supported enrollment evidence, credential eligibility and purpose of the integration. Keep the reference service distinct from a supported mobile package or passkey provider.

| MVP only | Beta only | Future only | Multiple tiers |
| --- | --- | --- | --- |
| 12 | 0 | 0 | 0 |

These are first-story case counts by original preview tier. All first-story cases map to MVP previews. Client support still requires separate evidence. Use the [case evidence map](../../requirements/mobile-delivery-readiness/case-evidence.csv) for the exact routes and the [approved acceptance map](acceptance.md) for the full conditions.

| Criterion | Story | Primary task | Route tiers |
| --- | --- | --- | --- |
| [W01-05 · Resolve the wallet before creation](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) | US1 | T007 | MVP |
| [W01-11 · Compare distinct recovery devices](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) | US1 | T009 | MVP |
| [W03-13 · Reconcile a partial transfer](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) | US3 | T017 | MVP, Beta |

## Open decisions

| Open item | When it matters | Evidence still needed |
| --- | --- | --- |
| 3.1 | Scope review | Review of trade-offs, current authority and tiers, accessible names, cancellation, interrupted results and loss of access. |
| 3.2 | Before implementation | Named owner, revision, clients, tiers, dependencies, selected cases, evidence mapping and explicit exclusions. |
| 3.3 | Before implementation | Separate recorded product and security decisions for the selected scope. Build, device and release results remain independent. |

[OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-wallet-workflows/tasks.md#3-prepare-a-separate-implementation-handoff) · [Proposed reviewer roles](../../requirements/mobile-delivery-readiness/open-reviews.csv). No person has been assigned by this review. These items remain open after design approval.

## Dependency evidence

026 has no earlier mobile feature. A fictional holder and two independently enrolled endpoints are sufficient for the written exercise. A trusted openPass phone cannot stand in for either. Linking an account does not attest to a completed passkey ceremony.

### Later returns

| Entry | Feature order | Condition still to prove |
| --- | --- | --- |
| W01.13 → X01.1 | 026 → 013 | Account confirmation cannot link a credential or sign in. |

## Evidence limits

| Story | Cases | Primary tasks | View | Flow | Cases spanning tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | 12 | T007, T009, T010 | T008 | T011 | 0 |
| US2 | 11 | T013, T015 | T014 | T016 | 7 |
| US3 | 15 | T017, T019 | T018 | T020 | 5 |

The approved coverage table gives 7 tasks primary cases. The other 14 support setup, records, views, flows or the final check. Keep the view and flow observations separate from the rule result. Retain [T021](tasks.md#phase-6--polish-and-cross-cutting-concerns) after the last story.

All 14 planned Python files fall under this feature’s final directory selector. Keep source-tree discovery, installation and native provider support separate. The pinned package list does not include the proposed mobile namespace.

## Stop and resume

Retain working originals through partial transfer. Verified use at the destination and a separate removal decision are both required before retirement. A device-bound credential needs an eligible site route.

**Minimum record** · Record wallet and endpoint aliases, coverage by credential, exact disclosure purpose, expiry and transfer disposition. Never retain private keys, full claims or recovery material. Preserve the original where destination evidence is missing.

[Planned task coverage](tasks.md#acceptance-coverage) · [Later qualification](quickstart.md#later-qualification) · [Approved baseline](delivery-baseline.md) · [Evidence rules](../../requirements/mobile-delivery-readiness.md#e05)
