# openWallet mobile delivery baseline

**Brett approved B01–B06 for all 14 features · 2026-12-28 · Design and specification only**

[Decisions](#approved-decisions) · [Feature order](#feature-order) · [Revisions](#reference-revisions) · [Evidence](#review-files) · [Checks](#document-checks) · [Readiness approval](mobile-speckit-readiness.md#r01) · [Design catalog](mobile-design-catalog.md)

This review compares the approved mobile designs with the cached assembly references for both products. The approved reconciliation preserves the newer openPass rules and the later openWallet proposals. The independent S08 work needs its own decision if it joins a future delivery. No delivery checkout has been selected.

**Combined approval** · Brett approved B01–B06 without exclusions on 2026-12-28. “Approved all. Keep it design and spec only.” Prior approvals remain in effect. The decision covers the comparison, proposed document resolutions and dependency order. Applying the preview, integrating branches, changing pins, implementing features, testing products, accessing accounts and releasing either product remain outside this approval.

## Feature order

Each repository links its own assessments. The companion is `opensoft/openPass-spec/requirements/mobile-delivery-baseline.md`. Present and New count source paths against the corresponding code pin. Tests counts proposed test paths. Shared paths can appear in several rows.

| Step | Product | Feature | Approved treatment | Depends on | Tasks | Cases | Present | New | Tests |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | openPass | 004 | Keep admission, device verification and vault unlock separate | Independent | 22 | 79 | 23 | 11 | 14 |
| 2 | openPass | 005 | Bind each fill to its actual destination | 004 | 21 | 83 | 13 | 13 | 13 |
| 3 | openPass | 006 | Recheck the source before reopening or restoring | 004, 005 | 21 | 67 | 8 | 16 | 15 |
| 4 | openPass | 007 | Distinguish a grant from a mandatory policy condition | 004, 005 | 21 | 47 | 11 | 11 | 15 |
| 5 | openPass | 008 | Keep Personal backup separate from company reporting | 004, 005, 006 | 21 | 31 | 9 | 17 | 15 |
| 6 | openPass | 009 | Bind account controls to the opening session | 004, 007, 008 | 21 | 62 | 12 | 14 | 15 |
| 7 | openPass | 010 | Apply the tightest current travel and recovery limits | 004, 005, 008, 009 | 22 | 64 | 20 | 10 | 14 |
| 8 | openPass | 011 | Preserve management succession without changing custody | 007, 009, 010 | 25 | 49 | 14 | 17 | 19 |
| 9 | openPass | 012 | Keep guided changes under the owner’s control | 005, 006, 009, 010 | 24 | 99 | 8 | 19 | 19 |
| 10 | openWallet | [026](../specs/026-mobile-wallet-workflows/delivery-baseline.md) | Separate wallet recovery, lookup and use | Independent | 21 | 38 | 0 | 22 | 14 |
| 11 | openWallet | [027](../specs/027-mobile-agent-management/delivery-baseline.md) | Keep agent grants separate from holder passkeys | 026 | 21 | 38 | 0 | 22 | 15 |
| 12 | openWallet | [028](../specs/028-mobile-agent-protection/delivery-baseline.md) | Contain the named branch before considering recovery | 027 | 20 | 48 | 0 | 21 | 15 |
| 13 | openWallet | [029](../specs/029-mobile-agent-oversight/delivery-baseline.md) | Check current authority again at use | 026, 027, 028 | 20 | 46 | 0 | 21 | 14 |
| 14 | openPass | 013 | Keep both cross-product paths independently unavailable until proved | 004, 005, 009, 026, 027, 028, 029 | 22 | 27 | 16 | 10 | 18 |

## Approved decisions

### B01

**Use one internally consistent reference per product.** Compare each mobile package with the cached assembly and the code and spec commits it names. Both gitlinks, both pin records and both recomputed tree digests agree in each assembly. No direct component SHA references appeared in the scanned assembly workflows. The active checkouts point elsewhere and contain none of the 287 planned source paths. Preserve them as they are.

For openPass, start the document comparison at the newer spec pin. Retain all 15 intervening commits, including A02–A06, the archived Chromium change, feature 003 and the RC1 evidence. Of 20 paths changed since the design base, 16 carry through unchanged, one archived link needs another parent directory and three overlap the mobile edits. Carry the local README and proposal text separately. The link correction points the archived Chromium review back to the existing RC1 pinned source rehearsal. Its evidence stays unchanged.

For openWallet, preserve the eight commits and eleven proposal files beyond its spec pin as additional review inputs. Carry the local README adjustment. The cached wallet assembly does not contain these proposals. Do not infer a compatible release by pairing a later spec or code branch with an older assembly.

### B02

**Retain the registration and clock decisions side by side.** The openPass design and human vault scenarios combined cleanly in the three-way text comparison. The task list had one conflicting insertion. Preserve the registration entry first, then the approved R01 note and its two clock entries. The preview also narrows one stale design sentence that still described all registration as outstanding. Deployment opt-in on the configured primary provider is documented. Billing, paid-plan conversion and live provider qualification still require separate evidence.

| Task in expand-openpass-password-manager | Meaning in the approved reconciliation | State carried forward |
| --- | --- | --- |
| 3.11 | Earlier Android countdown results | Historical evidence only |
| 3.14 | A06 explicit registration with unique tenant binding | Existing entry from the spec pin |
| 3.16 | W2-01 display and authorization lifetime | Design approval only |
| 3.15 | Qualification of the revised display in 3.16 | Open |

Preserve A03 retry in the initiating client and A04 rejection of stale activation callbacks. Keep the 90-second proof challenge distinct from the 180-second display. Warn for the final 36 seconds. Silent 15-second checks and vault lock add no time. Only a successful explicit Reverify while still current can restart the ring. Expiry requires fresh verification. No verification result opens Personal.

### B03

**Apply current authority before reporting access.** Use A02 session and role checks together with the owner’s vault grants. Evaluate required groups and policy limits before reporting effective rights. Jamie Reed keeps an independently eligible Editor grant after losing the optional Design team Viewer path. Where group membership is required, that same removal denies access. Clear denied content, discard stale edits and pause affected writes until any required key rotation is confirmed.

A06 registration, domain discovery, work pairing and sponsorship give no implicit vault, membership or recovery authority. A management handoff preserves separate vault ownership. Feature 003 Employee stays online under company custody. Routine administration cannot exercise Super Admin recovery. Keep the A05 subscriber report distinct from Personal backup, and keep the canonical Chromium extension rules distinct from native package verification.

### B04

**Keep the S08 proposals separate from the mobile baseline.** The unpinned incident spec modifies five files. Three also have local changes, namely design, proposal and tasks. Two identifiers are reused. Preserve the approved mobile numbers in this comparison. Refer to each draft by its revision, subject and original number. If both sets later enter a common document, assign unused numbers to the incoming entries, update their references together and recheck the full list.

| Mobile subject | Separate S08 subject | Treatment if combined later |
| --- | --- | --- |
| 3.15 · Clock qualification | 3.15 · Breach monitoring and audits | Preserve both open items |
| 3.16 · Clock design approval | 3.16 · Automatic upgrades | Keep approval limited to the clock. Upgrades stay open |
| No matching mobile task number | 3.17–3.19 · Alerts, mitigation and incident history | Preserve the three independent qualifications |

The S08 batch proposal includes automatic site changes. Mobile P22-20 keeps submission with the owner. Keep 012 guided, with a separate decision after site acceptance and no implicit approval from navigation, an alert or an audit. Review any future change to that boundary separately. The incident, upgrade and Employee code branches overlap 12 distinct planned paths in total. The file lists identify which tasks would need a new comparison.

### B05

**Carry the two wallet proposals independently and keep 013 last.** Preserve the provider and handoff contract alongside the narrower lookup proposal. Keep the 13 open provider actions, lookup fixture task 3.1 and openPass consumer task 1.1 open. The wallet code branch contains a lookup reference and later Android QA work. Its changed files have no direct overlap with the proposed mobile paths. Neither the reference service nor a debug build establishes platform support.

For X01 require compatible contracts, matched fixtures, a verified caller and separate holder approval for linking or use. An unavailable lookup cannot establish absence. For X02 require a current wallet decision and exact openPass broker authority. A hold or revocation before admission stops dispatch. Reconcile an admitted operation without replay. A passkey cannot substitute for agent authority. Keep passkey custody in openWallet and preserve standalone openPass when either integration is unavailable.

### B06

**Preserve delivery order and evidence boundaries.** The approved order covers 34 direct dependencies. Start with 004 US1 for openPass and the independent 026 US1 for openWallet. Keep the eleven forward routes under their existing return rules. No feature number collides in the corresponding pinned spec or design tree. Recheck numbers, input hashes, shared paths, external dependencies and pin consistency against any future delivery revision before adopting it.

Of 287 distinct source paths, 65 exist at the code pins and 222 are proposed. All 215 test paths are proposed. Thirty openPass source paths recur. Use the earliest named feature first, then review each later change against that version. In particular, 009 precedes 012 on the private inbox and 010 precedes 011 on recovery steps. Fifty-three test paths serve more than one task. Preserve a separate disposition for every case.

Retain R02–R07, including the distinct Android build roots, numbered wallet tests, unresolved import rows and current evidence for each linked action. All 302 implementation tasks and 43 outstanding mobile OpenSpec tasks remain open. Maintain the QA vault, draft store listing and closed pilot. Physical and product testing stay deferred.

## Reference revisions

These are local Git object comparisons without a remote refresh. Both cached assemblies use the sorted-ls-tree-r-v1 digest. The spec and code pointers at the active assembly revisions remain unchanged. The design branches also contain uncommitted inputs inventoried below.

### openPass

| Reference | Full object ID or digest |
| --- | --- |
| Active assembly | `fe43e8f0510dd2ab4c03e2b55460cb1e8a31c0e2` |
| Active code pointer | `c4501e8c326f19c9d15f97ececb6ae8efc0e610d` |
| Active spec pointer | `a05ffae99da30117457f0e51a798d1b60b68130c` |
| Cached assembly `origin/main` | `dcdc63b7db1ee6bb749f7f1302cacb55c256b195` |
| Code pin | `c3ac81fc74636b75d7a1d8fee90a23eded0c23ab` |
| Code tree SHA-256 | `d2432d86f15c6e82c009739d362dd81b048f3243789cff21e8740d4365e85134` |
| Spec pin | `448bee7ec0acd9d8b8b05ff6ea9c0b2a5a6af4cb` |
| Spec tree SHA-256 | `b5610e63efff5268d9d63830a66353256bed35c2008616322b22becf56289a2c` |
| Design base `define-mobile-onboarding` | `9f33d88a51b58e83e6a8543eaf88a845ced52a59` |

### openWallet

| Reference | Full object ID or digest |
| --- | --- |
| Active assembly | `c3a4afd897380f9335767c97a298b6acc172bda0` |
| Active code pointer | `72313daab1f229c049cb90998931564c1904dbbc` |
| Active spec pointer | `c059714e36dca763af49896bde2b6ba8ecc037fa` |
| Cached assembly `origin/main` | `8be8a2a6af125058ffe956cafbf1e62858d82dd9` |
| Code pin | `6fb72ed4c820d927775ccb698c5cfbd8adff71d7` |
| Code tree SHA-256 | `dd7be6570e3cc07922c89dda9f460c225f27837e509b95abc4a63c60ba69606c` |
| Spec pin | `878293fb3ed84073dd7e285f56f4fee62413297e` |
| Spec tree SHA-256 | `1e8fc9573067260a64ebe0b7406bfced020e1f42596721961a0e692669b52655` |
| Design base `define-mobile-wallet-workflows` | `f32c695d6cbd05c54b4e0de20deb9b58b832483b` |

### Separate branches

| Scope | Branch | Revision | Only at pin | Only on branch | Overlaps |
| --- | --- | --- | --- | --- | --- |
| openPass-code · incident | `codex/s08-incident-response` | `1bd02e8edc670ca5dcc251b3c476e54b6ead4566` | 0 | 77 | 10 |
| openPass-code · upgrade | `codex/s08-automatic-upgrades` | `b61f8d31819697ea7df62272a52defeebec02fa3` | 0 | 11 | 6 |
| openPass-code · employee | `003-employee-custody` | `32cf413b0966855238897b33f2d3dfb7798bb75e` | 16 | 2 | 7 |
| openPass-spec · incident spec | `codex/s08-breach-rebase` | `e536d0338635cdcb320f81633f5d091c1ec46d7b` | 0 | 94 | 3 |
| openWallet-code · provider | `feat/android-credential-provider` | `487e4e21ab4dd3d7c81b23ccb7341f74b0da2446` | 0 | 8 | 0 |

The two middle counts describe commits unique to either side. Overlaps count distinct paths changed on that branch since the common ancestor whose contents also differ from the pin. Code rows compare planned sources and tests. The spec row compares local mobile additions and tracked edits. These selected branches are comparison inputs only. A matching path alone cannot establish a text conflict. Recheck moving branches if their work enters a delivery candidate.

## Review files

| Local document set | Tracked adjustments | Mobile additions | Spec paths differing from pin | Compared paths | Source paths | Test paths | Scenarios |
| --- | --- | --- | --- | --- | --- | --- | --- |
| openPass | 5 | 1286 | 20 | 1308 | 201 | 157 | 608 |
| openWallet | 1 | 323 | 11 | 335 | 86 | 58 | 170 |

The comparison covers 335 distinct openWallet paths. The openPass overlap of three files is counted once. None of the 1,609 original mobile additions across both products collides with a pinned path. The review documents themselves are outside that original inventory.

| Local evidence | How to read it |
| --- | --- |
| [Spec history](mobile-delivery/history.csv) | Every intervening commit with the files changed relative to its first parent |
| [Spec input list](mobile-delivery/spec-inputs.csv) | One row per affected path. SHA-256 values distinguish the branch commit, assembly pin, uncommitted input and proposed result |
| [Tracked document differences](mobile-delivery/tracked-review.diff) | Read-only comparison of existing pinned documents with proposed text. New paths appear in the input list |
| [Planned file list](mobile-delivery/paths.csv) | One row per code or test path, including any existing blob, task order and other branch overlap |
| [Case list](mobile-delivery/cases.csv) | Each approved scenario with its story, requirement, task, intended test file and adopted source. Execution remains deferred |

For the document preview, start with the pinned specification text and preserve all paths outside the input list. Read each listed path according to its decision. The proposed tracked text uses Git line endings. The untracked files retain their original bytes. The catalog input predates the delivery baseline link and approval paragraph. Omit both additions when verifying the original catalog input. Empty hash fields indicate an absent input. The diff covers text only and changes no file modes. This comparison has no assembly or release identity of its own.

## Document checks

- Both active OpenSpec trees passed strict validation, with 16 openPass and 13 openWallet items. The openPass document preview also passed all 16. The wallet validator requires a repository identity, so its result applies to the identified worktree. Every wallet preview OpenSpec file matches that tree after line ending normalization.
- All 14 document quickstarts matched the adopted scenarios in both the working documents and the temporary comparison. The 56 workflows retain 621 original previews, 574 distinct destinations and 47 reused routes. The 45 stories and 64 requirements retain 778 primary scenario assignments.
- The comparison preserved the approved input fingerprints below. Proposal status, stewardship checks, existing hardware results and RC1 evidence retain their original scope. No mobile implementation check was run.

| Approved input | SHA-256 |
| --- | --- |
| Adopted OpenSpec | `ebd211cf85b9d9f46c5cdc46a0ca1bdef7e9865ee6a2a9d3a5ad7b8b4afa591a` |
| Spec Kit handoff | `8159b7584df77215f6dc411ab3e1e2e14c8ee3812c18b03c7cc7393ba9d3871a` |
| Plans | `0e228d6c075fcecea7f428173bb0c9e84b038da9109ea644bbfc55acdfcb353e` |
| Tasks | `540993e2d055316f11cc0f95ac1f50454697b49fb415720a2ad39a031b76ae51` |
| Readiness | `26d7b7cd3d30d87e42866780eca997d6e19b9beef8d8d4d0bc9610b3935158c7` |

[Approved revision and method](mobile-speckit-readiness.md#approved-revision) · [Forward routes](mobile-speckit-readiness.md#forward-routes) · [File ownership](mobile-speckit-readiness.md#file-ownership)

## Review fingerprint

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `ef601a1b01582ad866f18e4db5ea9c9895319534f9f0d26846f9d78aaa080964` |
| Approved on 2026-12-28 | `62e69981786642c69d1c06a75cfd8dd86e7279455a2440abbd4b47fbba813eca` |

The first value identifies the review Brett approved. The second includes the recorded approval in both indexes and all 14 assessments. The ten evidence files are unchanged.

To verify the approved revision, read the 14 assessments in feature order. Then for openPass followed by openWallet read the five evidence files in table order and that product’s index through the single newline after the File ownership link. Exclude this fingerprint section. Hash the concatenated bytes with SHA-256.
