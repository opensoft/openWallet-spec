# openWallet mobile implementation readiness

**Brett approved R01–R07 · 2026-12-28 · Design and specification only**

[Order](#feature-order) · [Decisions](#approved-decisions) · [Current revision](#approved-revision) · [Reference revisions](#reference-revisions) · [Routes](#forward-routes) · [File ownership](#file-ownership) · [Validation](#review-basis) · [Approved clarifications](mobile-speckit-convergence.md) · [Catalog](mobile-design-catalog.md)

**Brett approved all seven recommendations for all 14 features on 2026-12-28.** “Approved all. Keep it design and spec only.” This decision covers requirements, planned verification and future integration boundaries. Delivery selection, code changes and product qualification remain deferred.

The first bounded scope is 004 US1, reaching Personal without optional services. The wallet starts independently at 026 US1 in step 10. The other 12 features consume earlier results. Keep 013 last and qualify its two paths independently. A first story does not authorize all tiers in a feature.

Both indexes cover all 14 features. This repository links its own assessments. The companion index is `opensoft/openPass-spec/requirements/mobile-speckit-readiness.md`. Every linked feature has a reviewer checklist in `specs/<feature>/checklists/readiness.md`.

## Feature order

| Step | Product | Feature review | Predecessors | Tasks | Cases | Checklist |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | openPass | 004 · Sign in and open Personal | Independent | 22 | 79 | 7 questions |
| 2 | openPass | 005 · Save and use private items | 004 | 21 | 83 | 7 questions |
| 3 | openPass | 006 · Find, organize and recover items | 004, 005 | 21 | 67 | 7 questions |
| 4 | openPass | 007 · Share a login or a vault | 004, 005 | 21 | 47 | 7 questions |
| 5 | openPass | 008 · Move and back up Personal | 004, 005, 006 | 21 | 31 | 7 questions |
| 6 | openPass | 009 · Manage an account and its sessions | 004, 007, 008 | 21 | 62 | 7 questions |
| 7 | openPass | 010 · Recover access and limit device exposure | 004, 005, 008, 009 | 22 | 64 | 7 questions |
| 8 | openPass | 011 · Manage membership, succession and recovery | 007, 009, 010 | 25 | 49 | 8 questions |
| 9 | openPass | 012 · Review and fix security findings | 005, 006, 009, 010 | 24 | 99 | 8 questions |
| 10 | openWallet | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/readiness.md) | Independent | 21 | 38 | [7 questions](../specs/026-mobile-wallet-workflows/checklists/readiness.md) |
| 11 | openWallet | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/readiness.md) | 026 | 21 | 38 | [7 questions](../specs/027-mobile-agent-management/checklists/readiness.md) |
| 12 | openWallet | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/readiness.md) | 027 | 20 | 48 | [7 questions](../specs/028-mobile-agent-protection/checklists/readiness.md) |
| 13 | openWallet | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/readiness.md) | 026, 027, 028 | 20 | 46 | [7 questions](../specs/029-mobile-agent-oversight/checklists/readiness.md) |
| 14 | openPass | 013 · Connect passkey and agent sign-ins | 004, 005, 009, 026, 027, 028, 029 | 22 | 27 | 8 questions |

Each assessment names the first scope, predecessor evidence, failure outcome, story examples, proposed file owners and evidence limits. All 101 readiness checklist marks record reviewer approval of the written requirements. They add no implementation tasks or test evidence.

## Approved decisions

The findings and recommendations below retain the reviewed wording. Each decision now includes its disposition in this specification revision. Evidence to close describes future delivery evidence.

| Decision | When it matters |
| --- | --- |
| [R01 · Reconcile the delivery baselines](#r01) | Before selecting a delivery checkout |
| [R02 · Close two Android build coverage gaps](#r02) | Before accepting the native changes in 004 or 010 |
| [R03 · Make wallet test discovery unambiguous](#r03) | Before the 026 reference package is prepared |
| [R04 · Distinguish unresolved imports from completed imports](#r04) | Before 008 US1 is accepted or 004 resumes an import |
| [R05 · Keep forward routes separate from execution prerequisites](#r05) | Before connecting a route whose owner comes later |
| [R06 · Assign shared paths and preserve per-case evidence](#r06) | Before combining work across features |
| [R07 · Qualify wallet integrations independently](#r07) | Before any integrated 013 acceptance |

### R01

**Reconcile the delivery baselines** · Before selecting a delivery checkout

**Finding at review** · The committed openPass spec base is 15 commits behind the cached assembly’s spec pin. Three locally changed files in `expand-openpass-password-manager` overlap the newer design, human vault requirements and task list. Both sides use task 3.14, for A06 self-service registration and the W2-01 device clock respectively. The openWallet spec branch is eight commits ahead of its cached spec pin, including the separate provider and lookup proposals.

**Approved recommendation** · Keep both 3.14 decisions distinguishable by subject. In a future reconciliation retain the registration entry and move the clock approval to the next free identifier, keeping its link to W2-01 and the open 3.15 qualification. Preserve browser sign-in recovery, the non-renewing 15-second check, 180-second deadline and final 36-second warning. Retain the wallet provider and lookup proposals separately. Recheck exact assembly pins, feature numbers and uncommitted design inputs before any delivery selection.

**Evidence to close** · A reviewed comparison accounts for both 3.14 entries, the interpretation of the countdown and the independent provider requirements. The delivery record identifies one assembly and both matching legs. No merge, branch switch or pin change is part of this decision.

**Specification revision** · The local clock approval is now 3.16. Qualification 3.15 still requires separate evidence and refers to 3.16. The registration identifier 3.14 is reserved for the A06 entry in the assembly reference. The 004 sign-in design retains browser recovery without unlocking Personal. Selecting or reconciling a delivery checkout remains deferred.

### R02

**Close two Android build coverage gaps** · Before accepting the native changes in 004 or 010

**Finding at review** · 004 T022 and 010 T022 both name `VaultActivity.java`. Their proposed commands cover TypeScript, Node and browser checks only. Earlier Android builds do not cover later edits. 005 targets the autofill application, which has a different build root.

**Approved recommendation** · In the next authorized task revision, add `gradle --offline -p clients/android-vault assembleDebug` to the existing final verification for both T022 entries. Retain the five existing Gradle checks. Preserve the separate `clients/android` build for autofill.

**Evidence to close** · Each of the seven tasks naming Java files has a build check for the correct project at the resulting revision. Device proof, platform association, accessibility and physical acceptance remain separate.

**Specification revision** · The 004 and 010 T022 commands now include the vault debug build before the existing checks. All seven Java-related tasks name the matching project. No build ran.

### R03

**Make wallet test discovery unambiguous** · Before the 026 reference package is prepared

**Finding at review** · The 58 proposed wallet test paths use just 15 basenames. Per-feature runs can miss collection conflicts across the full suite. The reference package finder includes `openwallet_runtime*` only. The plans propose `src/mobile_wallet/` with no installation decision.

**Approved recommendation** · Keep the planned modules source-only for the offline reference exercise. Resolve them from the repository root using the `src.mobile_wallet` namespace and document that convention in the future setup. Prefix each test basename with its feature number after `test_`, for example `test_026_setup.py`. Update path references and verification selectors together. Leave distribution metadata, custody and the Q7 contract files unchanged.

**Evidence to close** · The future review can account for 58 uniquely named test modules across all four feature directories under individual and full-suite collection. A packaged client or service would need an explicit packaging decision. No import or suite was run for this review.

**Specification revision** · All 58 planned wallet test paths and their individual selectors now use distinct feature-prefixed basenames. Directory selectors remain valid. The four plans specify the source-only namespace. Package discovery and actual collection remain untested.

Each local assessment lists the revised test paths and their task owners. See [026](../specs/026-mobile-wallet-workflows/readiness.md#planned-test-ownership) for the first group.

### R04

**Distinguish unresolved imports from completed imports** · Before 008 US1 is accepted or 004 resumes an import

**Finding at review** · 008 SC-001, its quickstart and the checkpoint after T010 list only saved, skipped or failed rows. P36-08 and T007 also require a pending outcome for uncertain replies. The missing distinction could give a partially reconciled import a misleading total.

**Approved recommendation** · Use this interpretation for the next wording revision. Every reviewed row is added, updated, skipped, failed or unresolved. Saved equals added plus updated. The five counts sum to the reviewed total. Completion requires zero unresolved rows. An unsupported file writes nothing. Setup and Settings reconcile the same operation and reviewed rows before retry.

**Evidence to close** · With four reviewed rows, one added, one updated, one skipped and one unresolved give two saved and one pending. If the pending write is later confirmed, the total remains four and saved becomes three. Retrying the lookup creates no fifth row.

**Specification revision** · The 008 success criterion, model, contract, quickstart, T007 and story checkpoint now account for all five outcomes. Setup uses the same reviewed total. An uncertain write changes status in place when resolved.

### R05

**Keep forward routes separate from execution prerequisites** · Before connecting a route whose owner comes later

**Finding at review** · Eleven of the 47 reused routes point to a later feature. Treating those routes as mandatory implementation predecessors would create circular dependencies. A visible destination also cannot prove that the owning service has acted.

**Approved recommendation** · Keep the approved order. Allow clearly simulated results for isolated design exercises. For real integration require the owning feature’s current result and recheck the original context. If it is missing, preserve allowed alternatives and withhold the dependent effect. Do not bypass a mandatory requirement.

**Evidence to close** · Each forward route has a named owner and return boundary in the route table. The original 34 predecessor relationships remain unchanged. A missing, late or mismatched return never counts as proof.

**Specification revision** · The five source features now reference the eleven forward routes in their task guidance. The dependency order and all 34 predecessor relationships are unchanged.

### R06

**Assign shared paths and preserve per-case evidence** · Before combining work across features

**Finding at review** · Thirty source paths recur across the openPass features. Two of those paths are absent from the reference snapshot. Across both products, 53 planned test files are named by more than one task. A single file-level result cannot establish coverage for every scenario.

**Approved recommendation** · Let the earliest feature in dependency order establish a shared module, then serialize later changes against the accepted revision. In particular, 009 introduces `private-inbox.mjs` for 012 and 010 introduces `recovery-steps.mjs` for 011. Preserve only the declared within-story parallel pairs after their prerequisites. Associate each future result with feature, task, exact scenario, relevant branches, revision and disposition.

**Evidence to close** · No simultaneous change to a shared path is assumed. Each of the 778 scenarios has its own attributable disposition, including skipped, blocked and unknown outcomes. A shared file result cannot fill a missing case. Preserve redaction and use disposable fixtures.

**Specification revision** · The 14 task lists now point to the shared file order and require separate scenario dispositions. The approved within-story pairs remain limited to their own scopes.

### R07

**Qualify wallet integrations independently** · Before any integrated 013 acceptance

**Finding at review** · The wallet reference service establishes no native provider. The lookup proposal still calls for immutable fixtures, the openPass consumer still calls for the released contract, and the provider proposal has separate work outstanding. An approval receipt is also distinct from agent admission.

**Approved recommendation** · Keep credential storage in openWallet and standalone vault use in openPass. Require a versioned lookup contract, matched consumer and provider fixtures, and separate platform evidence before enabling the relevant X01 path. For X02 require a fixed enrolled operation, current holder and chain, one authoritative use decision, an independent broker decision, durable admission and a matched result. Keep unsupported routes unavailable.

**Evidence to close** · For X01 distinguish verified absence, unavailability, expiry, caller changes and separate linking consent. For X02 preserve issuer, tenant and earliest expiry checks, the order of holds and admission, one debit at most and no repeat dispatch. Neither route can substitute for the other.

**Specification revision** · The 026, 029 and 013 interaction contracts now document the independent handoffs. The 013 qualification guide separates X01 and X02. Provider, platform and broker results remain open.

[Wallet lookup fixtures](../openspec/changes/add-openwallet-passkey-lookup/tasks.md) · [Provider qualification](../openspec/changes/add-openwallet-passkey-provider/tasks.md) · [Wallet authority](../openspec/specs/openxwallet-agent-profile/spec.md)

## Reference revisions

This is a local comparison against the cached `origin/main` revisions in the two assembly repositories. The working spec branches contain local, uncommitted material beyond their recorded commits. The approval fingerprints below identify the documents. No remote refresh, branch switch or checkout took place.

For each cached assembly, both gitlinks matched the corresponding pin commit and the recomputed `sorted-ls-tree-r-v1` digest. No direct leg references of the form `owner/leg/path@commit` appeared in the scanned workflows. The review found no feature-number collision in either pinned spec tree. Numbers remain provisional until an authorized checkout is selected.

### openPass

| Local evidence | Revision |
| --- | --- |
| Active assembly | `fe43e8f0510dd2ab4c03e2b55460cb1e8a31c0e2` |
| Active code and spec pointers | `c4501e8c326f` · `a05ffae99da3` |
| Cached assembly reference | `dcdc63b7db1ee6bb749f7f1302cacb55c256b195` |
| Code used for path comparison | `c3ac81fc74636b75d7a1d8fee90a23eded0c23ab` |
| Spec comparison point | `448bee7ec0acd9d8b8b05ff6ea9c0b2a5a6af4cb` |
| Design branch base | `define-mobile-onboarding` · `9f33d88a51b58e83e6a8543eaf88a845ced52a59` |

The cached assembly matches the openPass 004 research reference.

The active code pointer is an early seed revision. None of the 201 named openPass source paths occur there. The cached reference contains 65 of them. The remaining 136 are proposed. The three overlapping spec files are `design.md`, `tasks.md` and `specs/human-password-vault/spec.md` under `expand-openpass-password-manager`. Preserve the later registration and browser recovery work alongside the approved clock rules.

The reference manifest calls for Node 24.21 through 24.x, npm 11.19 through 11.x, TypeScript 7.0.2 and Playwright 1.65.2. Both Android projects target SDK 36 with Java 17 and Android Gradle Plugin 8.13.0. No toolchain or installed device was qualified.

### openWallet

| Local evidence | Revision |
| --- | --- |
| Active assembly | `c3a4afd897380f9335767c97a298b6acc172bda0` |
| Active code and spec pointers | `72313daab1f2` · `c059714e36dc` |
| Cached assembly reference | `8be8a2a6af125058ffe956cafbf1e62858d82dd9` |
| Code used for path comparison | `6fb72ed4c820d927775ccb698c5cfbd8adff71d7` |
| Spec comparison point | `878293fb3ed84073dd7e285f56f4fee62413297e` |
| Design branch base | `define-mobile-wallet-workflows` · `f32c695d6cbd05c54b4e0de20deb9b58b832483b` |

The plans cite 017 as a design precedent. The cached assembly points to a descendant of its reference code. The active code pointer predates it. Neither snapshot supplies the 86 planned mobile source paths. The two proposal folders on the design branch remain outside this assembly reference.

The offline service design uses Python 3.12 and SQLite. The reference package metadata includes `openwallet_runtime*` and its test workflow selects `tests/`. Keep the native transport, device provider and packaging decisions separate. No schema, corpus, validator or runtime pin changes follow from this review.

## Forward routes

A reused destination may belong to a later feature. The following eleven routes are among the original 47 reused routes. Their source and destination numbers remain unchanged.

| From | Owner | Required return boundary |
| --- | --- | --- |
| 004 · P01.12 | 010 · P31.1 | Keep kit setup unconfirmed until the owner returns its receipt. |
| 004 · P02.10 | 005 · P04.1 | Recheck the unlocked item and revision before opening details. |
| 004 · P02.13 | 010 · P31.1 | Keep kit setup unconfirmed until the owner returns its receipt. |
| 004 · P02.14 | 010 · P31.9 | Recovery still requires the owner proofs for the original vault. |
| 004 · P02.15 | 009 · P28.1 | Read current registrations without inferring session closure. |
| 004 · P02.16 | 010 · P34.1 | No local access before separate offline enrollment. |
| [026](../specs/026-mobile-wallet-workflows/readiness.md) · W01.13 | 013 · X01.1 | Account confirmation cannot link a credential or sign in. |
| [027](../specs/027-mobile-agent-management/readiness.md) · W06.7 | [029](../specs/029-mobile-agent-oversight/readiness.md) · W12.1 | A pending request grants no child authority. |
| [027](../specs/027-mobile-agent-management/readiness.md) · W06.9 | [029](../specs/029-mobile-agent-oversight/readiness.md) · W12.14 | Only the matching reviewer decision can deny the request. |
| [028](../specs/028-mobile-agent-protection/readiness.md) · W08.10 | [029](../specs/029-mobile-agent-oversight/readiness.md) · W13.1 | Scheduling a review does not change grant validity. |
| [029](../specs/029-mobile-agent-oversight/readiness.md) · W12.9 | 013 · X02.3 | A private selection gives no broker authority. |

## File ownership

Across both references, 65 of the 287 distinct planned source paths exist. The other 222 and all 215 named test paths are proposed. An absent path is expected for new work. It is not evidence of a missing requirement. Path overlap describes an editing constraint, not an extra product dependency.

| Product | Source paths | Present | Proposed | Shared across features | Test paths |
| --- | --- | --- | --- | --- | --- |
| openPass | 201 | 65 | 136 | 30 | 157 |
| openWallet | 86 | 0 | 86 | 0 | 58 |

The approved task lists mark 45 disjoint pairs inside stories. Keep the sequence between features. All ten openPass features touch `server.ts`, `web/vault.mjs` and `web/vault-lock.mjs` under `src/human-vault/`. The openPass index lists those 30 paths. Wallet source paths are disjoint by feature. Repeated module names in the planned test suite still need R03.

## Review basis

Local document checks covered 14 feature packages in order, 34 direct predecessors, 45 stories, 64 requirements, 45 measurable outcomes, 347 logical field references and 778 primary scenario assignments. Original tiers remain 250 MVP, 251 Beta and 120 Future previews. The 621 original previews still represent 574 distinct destinations.

All 14 document quickstarts compare acceptance mappings with adopted OpenSpec scenarios. The verification review parsed the 302 future command lines without running them. The final selectors cover the names of the proposed test files. That comparison cannot establish discovery, runtime compatibility or a passing suite.

The draft openPass constitution governs authority, custody, restricted effects, durable admission and disposable evidence. The openWallet assembly has no local Spec Kit constitution. Its project rules, Q7 ownership and approved wallet specifications govern this review.

The [earlier phase fingerprints](mobile-speckit-convergence.md#revision-history) identify the reviewed baseline. Each readiness document fingerprint covers 28 feature documents. Follow the order above and concatenate each feature’s `readiness.md` then `checklists/readiness.md` as UTF-8 text with LF endings and final newlines. Exclude indexes and catalogs.

**Feature documents as reviewed · SHA-256** · `651d2448870048857bbe11115b2d2edea3649adf09bd0bcbca5c838b39da8bdc`

The decision fingerprint includes, in order, the ID, title, timing, finding, recommendation and evidence to close for each of R01–R07. Use the plain Markdown field values without the fixed heading and label prefixes. End each field with one LF. Both products use identical wording.

**Decision SHA-256** · `bc87ba3ab5320c646cd99c654461512127fe42cde624758614b07ecbb83c8ede`

## Approved revision

This revision supersedes the earlier working copies for the seven approved decisions. Each phase uses the original file order in its linked index. The 16 adopted OpenSpec sources, 778 primary scenario assignments and 302 task identifiers are unchanged.

| Document set | As reviewed | After R01–R07 |
| --- | --- | --- |
| [Adopted OpenSpec](mobile-spec-adoption.md#reviewed-text) | `ebd211cf85b9d9f46c5cdc46a0ca1bdef7e9865ee6a2a9d3a5ad7b8b4afa591a` | `ebd211cf85b9d9f46c5cdc46a0ca1bdef7e9865ee6a2a9d3a5ad7b8b4afa591a` |
| [Handoff](mobile-speckit-handoff.md#reviewed-drafts) | `2167bdfde086a885f1d26cdc15cdbc0b30c1e2ae70ce4312c40cca5e56bba78d` | `8159b7584df77215f6dc411ab3e1e2e14c8ee3812c18b03c7cc7393ba9d3871a` |
| [Planning](mobile-speckit-planning.md#reviewed-files) | `9b997d7d365b11235bac3dc34644c0a89aff5e7f34a85d7cf7919452995a094d` | `0e228d6c075fcecea7f428173bb0c9e84b038da9109ea644bbfc55acdfcb353e` |
| [Tasks](mobile-speckit-tasks.md#reviewed-files) | `9735e1fed12229dd4db49ca328f2051cac14c8b9c44115f43db0015f96a50ca3` | `540993e2d055316f11cc0f95ac1f50454697b49fb415720a2ad39a031b76ae51` |
| [Readiness documents](#review-basis) | `651d2448870048857bbe11115b2d2edea3649adf09bd0bcbca5c838b39da8bdc` | `26d7b7cd3d30d87e42866780eca997d6e19b9beef8d8d4d0bc9610b3935158c7` |

No merge, installation, implementation, product test, live invitation, account change or release is authorized.

All 302 implementation tasks and 43 outstanding mobile OpenSpec tasks remain open. Physical acceptance remains deferred. Keep the QA vault intact, the store listing in draft and the live pilot closed.
