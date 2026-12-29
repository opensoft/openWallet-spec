# openWallet mobile Spec Kit tasks

**All 14 task lists approved · 2026-12-28 · Design and specification only**

[Order](#dependency-order) · [Story checkpoints](#story-checkpoints) · [Shared decisions](#shared-decisions) · [Decision](#decision) · [Approved plans](mobile-speckit-planning.md) · [Design catalog](mobile-design-catalog.md) · [11 approved clarifications](mobile-speckit-convergence.md)

**302 future tasks across 45 stories. All 302 remain unchecked.** The 10 openPass lists contain 220 tasks and the 4 openWallet lists contain 82. Approval covers the descriptions of future work only. Implementation, product testing and release remain deferred.

This spec worktree uses `define-mobile-wallet-workflows`. Its 4 task lists cover 170 planned cases. The companion index is `opensoft/openPass-spec/requirements/mobile-speckit-tasks.md`. Both indexes use the same order and fingerprint. Only local files are linked.

## Dependency order

The three shared tasks per feature cover setup, prerequisites and the final cross-cutting check. The story columns count the remaining tasks. IDs restart at T001 for each feature. Use the feature number and task ID together. The approved order puts 013 last because it consumes both products.

| Order | Feature | Needs | Shared | US1 | US2 | US3 | US4 | Total | Cases |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 004 · Sign in and open Personal | Independent | 3 | 12 | 4 | 3 | – | 22 | 79 |
| 2 | 005 · Save and use private items | 004 | 3 | 9 | 4 | 5 | – | 21 | 83 |
| 3 | 006 · Find, organize and recover items | 004, 005 | 3 | 7 | 6 | 5 | – | 21 | 67 |
| 4 | 007 · Share a login or a vault | 004, 005 | 3 | 6 | 5 | 7 | – | 21 | 47 |
| 5 | 008 · Move and back up Personal | 004, 005, 006 | 3 | 8 | 6 | 4 | – | 21 | 31 |
| 6 | 009 · Manage an account and its sessions | 004, 007, 008 | 3 | 8 | 5 | 5 | – | 21 | 62 |
| 7 | 010 · Recover access and limit device exposure | 004, 005, 008, 009 | 3 | 8 | 4 | 7 | – | 22 | 64 |
| 8 | 011 · Manage membership, succession and recovery | 007, 009, 010 | 3 | 7 | 5 | 5 | 5 | 25 | 49 |
| 9 | 012 · Review and fix security findings | 005, 006, 009, 010 | 3 | 4 | 7 | 5 | 5 | 24 | 99 |
| 10 | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/tasks.md) | Independent | 3 | 9 | 5 | 4 | – | 21 | 38 |
| 11 | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/tasks.md) | 026 | 3 | 7 | 5 | 6 | – | 21 | 38 |
| 12 | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/tasks.md) | 027 | 3 | 7 | 5 | 5 | – | 20 | 48 |
| 13 | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/tasks.md) | 026, 027, 028 | 3 | 8 | 5 | 4 | – | 20 | 46 |
| 14 | 013 · Connect passkey and agent sign-ins | 004, 005, 009, 026, 027, 028, 029 | 3 | 6 | 4 | 6 | 3 | 22 | 27 |

## Story checkpoints

The first proposed increment for openPass is 004 US1, reaching Personal without optional services. For openWallet it is 026 US1, recognizing the wallet and comparing independent endpoints. Include setup and foundation first. The original MVP, Beta and Future tiers remain unchanged.

For each story the primary behavior task and isolated view may proceed together after the named predecessor. They have disjoint file scopes and communicate through the approved interaction contract. The integration task waits for both. Keep shared service, routing and fixture changes serial.

### 026 · Set up and recover a wallet

[Tasks](../specs/026-mobile-wallet-workflows/tasks.md) · [Plan](../specs/026-mobile-wallet-workflows/plan.md) · [Interactions](../specs/026-mobile-wallet-workflows/contracts/interactions.md) · [Acceptance](../specs/026-mobile-wallet-workflows/acceptance.md) · [Quickstart](../specs/026-mobile-wallet-workflows/quickstart.md)

| Story | Tasks | Parallel pair | Independent result |
| --- | --- | --- | --- |
| [US1 · P1 · Recognize the wallet and prepare a second device](../specs/026-mobile-wallet-workflows/tasks.md#phase-3--user-story-1--recognize-the-wallet-and-prepare-a-second-device-p1) | T003–T011 | T007 + T008 | One resumed creation resolves to one wallet. A single device cannot count as two independent endpoints. |
| [US2 · P2 · Choose what an app can learn or do](../specs/026-mobile-wallet-workflows/tasks.md#phase-4--user-story-2--choose-what-an-app-can-learn-or-do-p2) | T012–T016 | T013 + T014 | A one-time disclosure creates zero continuing grants. The holder can identify every included claim before approval. |
| [US3 · P3 · Move eligible passkeys without losing a working login](../specs/026-mobile-wallet-workflows/tasks.md#phase-5--user-story-3--move-eligible-passkeys-without-losing-a-working-login-p3) | T017–T020 | T017 + T018 | Every selected credential has a separate outcome. Zero originals retire before verified destination use and an explicit removal choice. |

### 027 · Register agents and delegate work

[Tasks](../specs/027-mobile-agent-management/tasks.md) · [Plan](../specs/027-mobile-agent-management/plan.md) · [Interactions](../specs/027-mobile-agent-management/contracts/interactions.md) · [Acceptance](../specs/027-mobile-agent-management/acceptance.md) · [Quickstart](../specs/027-mobile-agent-management/quickstart.md)

| Story | Tasks | Parallel pair | Independent result |
| --- | --- | --- | --- |
| [US1 · P1 · Register a verified agent once](../specs/027-mobile-agent-management/tasks.md#phase-3--user-story-1--register-a-verified-agent-once-p1) | T003–T009 | T005 + T006 | One registration produces one wallet and zero implicit permissions. No affected descendant can continue after confirmed drift. |
| [US2 · P2 · See the actual effect of a group change](../specs/027-mobile-agent-management/tasks.md#phase-4--user-story-2--see-the-actual-effect-of-a-group-change-p2) | T010–T014 | T011 + T012 | Group resumption restores zero grants for a changed composition. Unaffected members retain their own results. |
| [US3 · P3 · Delegate a narrower task](../specs/027-mobile-agent-management/tasks.md#phase-5--user-story-3--delegate-a-narrower-task-p3) | T015–T020 | T016 + T017 | No child exceeds any ancestor’s limit. One remaining level permits at most one additional level of delegation. |

### 028 · Protect and contain agents

[Tasks](../specs/028-mobile-agent-protection/tasks.md) · [Plan](../specs/028-mobile-agent-protection/plan.md) · [Interactions](../specs/028-mobile-agent-protection/contracts/interactions.md) · [Acceptance](../specs/028-mobile-agent-protection/acceptance.md) · [Quickstart](../specs/028-mobile-agent-protection/quickstart.md)

| Story | Tasks | Parallel pair | Independent result |
| --- | --- | --- | --- |
| [US1 · P1 · Contain the affected branch](../specs/028-mobile-agent-protection/tasks.md#phase-3--user-story-1--contain-the-affected-branch-p1) | T003–T009 | T005 + T006 | There is one risk count per visible agent. No descendant resumes automatically after a parent is cleared. |
| [US2 · P2 · Preview a policy before enforcing it](../specs/028-mobile-agent-protection/tasks.md#phase-4--user-story-2--preview-a-policy-before-enforcing-it-p2) | T010–T014 | T011 + T012 | Monitoring performs zero enforcement actions. Only a still-current reviewed version can be activated. |
| [US3 · P3 · Replace a credential without switching twice](../specs/028-mobile-agent-protection/tasks.md#phase-5--user-story-3--replace-a-credential-without-switching-twice-p3) | T015–T019 | T016 + T017 | An interrupted retirement causes zero repeat switches. A replacement is never counted as proof of old-key rejection. |

### 029 · Decide and audit agent requests

[Tasks](../specs/029-mobile-agent-oversight/tasks.md) · [Plan](../specs/029-mobile-agent-oversight/plan.md) · [Interactions](../specs/029-mobile-agent-oversight/contracts/interactions.md) · [Acceptance](../specs/029-mobile-agent-oversight/acceptance.md) · [Quickstart](../specs/029-mobile-agent-oversight/quickstart.md)

| Story | Tasks | Parallel pair | Independent result |
| --- | --- | --- | --- |
| [US1 · P1 · Decide one bounded request](../specs/029-mobile-agent-oversight/tasks.md#phase-3--user-story-1--decide-one-bounded-request-p1) | T003–T010 | T006 + T007 | A final shared use can be spent once. Two keys held by one holder count as one holder. |
| [US2 · P2 · Review grants without extending them](../specs/029-mobile-agent-oversight/tasks.md#phase-4--user-story-2--review-grants-without-extending-them-p2) | T011–T015 | T012 + T013 | Every reviewed grant has an identifiable disposition or outstanding status. Reassignment extends zero grants. |
| [US3 · P3 · Reconstruct a task after an incident](../specs/029-mobile-agent-oversight/tasks.md#phase-5--user-story-3--reconstruct-a-task-after-an-incident-p3) | T016–T019 | T016 + T017 | Each permitted action traces to its acting key and grant chain. The bounded result contains zero reusable credentials or raw records. |

## Shared decisions

A screen can open a later feature before that feature is available. Simulate the return for an isolated exercise. In a future client, require the owning system’s confirmed result. A missing route cannot authorize the action. The [shared planning decisions](mobile-speckit-planning.md#joint-review) still apply.

**026 → 013** · Keep key custody in openWallet. Keep independent password access and cancellation in openPass. A lookup cannot authorize a ceremony.

[026 T010 · W01-12](../specs/026-mobile-wallet-workflows/tasks.md#acceptance-coverage) · [026 T019 · W03-15](../specs/026-mobile-wallet-workflows/tasks.md#acceptance-coverage) · 013 T005 · X01-13 · 013 T010 · X01-14

**027 → 028 → 029** · Confirm live composition and approval terms. Check shared ancestor limits again at use.

[027 T007 · W04-13](../specs/027-mobile-agent-management/tasks.md#acceptance-coverage) · [028 T013 · W08-12](../specs/028-mobile-agent-protection/tasks.md#acceptance-coverage) · [029 T006 · W11-10](../specs/029-mobile-agent-oversight/tasks.md#acceptance-coverage) · [029 T009 · W12-14](../specs/029-mobile-agent-oversight/tasks.md#acceptance-coverage)

**027–029 → 013** · Recheck both authorities before one admitted operation. Separate its original result from any later revocation and unresolved provider session.

[027 T008 · W04-14](../specs/027-mobile-agent-management/tasks.md#acceptance-coverage) · [028 T007 · W10-11](../specs/028-mobile-agent-protection/tasks.md#acceptance-coverage) · [029 T009 · W12-15](../specs/029-mobile-agent-oversight/tasks.md#acceptance-coverage) · [029 T016 · W14-10](../specs/029-mobile-agent-oversight/tasks.md#acceptance-coverage) · 013 T017 · X02-12 · 013 T019 · X02-13

## Scope of verification

The 14 lists use the assembly task template and the repository’s build-tier and file-scope format. Both assemblies offer optional Git commit hooks before and after task generation. Neither hook ran. Temporary selections preserved the current feature settings.

The paths after `files:` identify future code-leg changes, including the proposed checks that belong with each behavior. The commands after `verify:` describe future verification from the relevant code root. New modules and check files are proposed paths. Reconcile them with the selected code revision before authorizing execution. No native wallet framework has been selected. Wallet tasks cover the approved reference service and client-independent interaction states.

## Document validation

On 2026-12-28 the local review verified the following across both projects.

- All 302 tasks have an unchecked box, a sequential feature-local ID, a build tier, scoped paths and a syntactically valid verification command. All use the O tier because these changes involve protected records, interfaces or multiple modules.
- The 45 story phases have independent checkpoints and 45 pairs of tasks with disjoint file scopes. The 34 predecessor relationships follow the approved order.
- Each of the 778 planned OpenSpec scenarios has one primary task. Coverage includes 64 requirements, all 76 wave-two cases and 47 reused routes. The 58 record definitions supply 343 field references. All 14,995 local links and anchors resolved.
- Strict OpenSpec validation passed for all 14 mobile changes, all 16 openPass items and all 13 openWallet items. The pinned openWallet validator ran offline against the worktree using temporary copies of the committed validator inputs after checking that only line endings differed. Five informational length notices concern existing requirements.
- The 70 planning documents, 42 handoff documents and 16 adopted OpenSpec files match their approved fingerprints. All 43 outstanding OpenSpec tasks remain open.

The shell checks parsed the proposed verification commands without executing them. These results cover documents only. They provide no product, client or release evidence.

## Decision

**Brett approved all 14 task lists without exclusions on 2026-12-28.** “Approved all. Keep it design and spec only.”

The decision covers all 302 task descriptions, file boundaries, dependency order, independent checkpoints, parallel opportunities and planned verification commands. All checkboxes remain open. Earlier approvals for the designs, OpenSpec changes, handoffs and plans remain in effect. Executing these tasks requires separate authorization.

### Reviewed files

Both indexes identify the same set. Concatenate the contents of each feature’s `tasks.md` in the dependency order above as UTF-8 with LF endings, preserving final newlines. Compute SHA-256 over the resulting bytes. These indexes and the separate OpenSpec governance checklists are excluded.

**As reviewed** · `ff3d6286c0503df9a9511794679ac4855df61050ab0b7e1f048b061bce0fa108`

**With approval recorded** · `60f3fc88e471c1ca2ab62e3979dfcc6ecfcb624b699749864425ac24bbb1ca18`

The same calculation applies to both fingerprints. Only the status line in each of the 14 task lists changed. All task descriptions, checkboxes and verification commands are unchanged.

### Approved clarification revision

The fingerprints above identify the original approval. Brett approved [A01–A11](mobile-speckit-convergence.md#decisions) on 2026-12-28 for design and specification only. The current tasks set uses the same file order.

**After A01–A11** · `9735e1fed12229dd4db49ca328f2051cac14c8b9c44115f43db0015f96a50ca3`

All 302 task IDs, file lists, verification commands and unchecked states are preserved. The updated logical models now supply 347 field references across 58 records.

### Readiness decision

[Approved readiness revision](mobile-speckit-readiness.md#approved-revision) · Brett approved R01–R07 for design and specification only on 2026-12-28. The 302 tasks remain open. The two T022 verification commands now include the vault Android build. Wallet test references now use 58 unique basenames. R04 distinguishes pending outcomes from completed imports. R05 and R06 govern route returns and shared file ownership.

**After R01–R07** · `540993e2d055316f11cc0f95ac1f50454697b49fb415720a2ad39a031b76ae51`
