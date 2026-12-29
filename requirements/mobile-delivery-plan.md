# openWallet mobile delivery plan

**Brett approved D01–D06 for all 14 features · Design and specification only · 2026-12-28**

[Milestones](#milestones) · [Delivery order](#delivery-order) · [Decisions](#approved-decisions) · [Return checks](#return-checks) · [Planning files](#planning-files) · [Approved baseline](mobile-delivery-baseline.md) · [Catalog](mobile-design-catalog.md)

**Start with 004 US1.** The first demonstration would show a person reaching one locked Personal vault after an interrupted setup, without requiring a wallet. The independent openWallet starting point is 026 US1 at step 10. Keep 013 last and assess its two integrations separately.

**Combined approval** · Brett approved D01–D06 for all 14 openPass and openWallet features on 2026-12-28. “Approved all. Keep it design and spec only.” This decision covers the six checkpoints, delivery order, scope boundaries and evidence requirements. It assigns no people, dates or release scope. Implementation, product testing and release remain deferred.

## Milestones

Each row groups related features for a combined review. The numbers describe work already in the approved task lists. They are counts, with no estimate of duration. A checkpoint may contain several original release tiers.

| Checkpoint | Stories | Tasks | Cases | Demonstrate together | If unresolved |
| --- | --- | --- | --- | --- | --- |
| Private vault · 004–006 | 9 | 64 | 229 | Resolve one Personal vault, save a login, lock and find the current revision after a fresh unlock. | Keep editing closed until 005 and withhold shortcuts for a source that cannot be rechecked. |
| Sharing and portability · 007–008 | 6 | 42 | 78 | Reconcile one shared link and one import without duplicate effects. Restore a backup into an isolated copy. | Keep required rotation pauses, unresolved import rows and the last verified backup. |
| Account and security · 009–012 | 14 | 92 | 274 | Contain a lost phone, transfer management with separate acceptance and reconcile an interrupted login change. | Keep ownership and exposure unknown where proof is missing. The owner submits changes at the site. |
| Wallet custody · 026 | 3 | 21 | 38 | Compare recovery per credential across two independent endpoints. Separate proof, disclosure and transfer. | Retain working originals when destination use remains unverified. |
| Agent authority · 027–029 | 9 | 61 | 132 | Follow one delegated task from composition proof through containment, the final shared use and an attributable result. | Keep the held branch blocked. Show unconfirmed provider effects separately from local revocation. |
| Linked sign-ins · 013 | 4 | 22 | 27 | Demonstrate X01 with X02 unavailable and X02 with X01 unavailable. Repeat with caller change and revocation. | Keep either unsupported path closed. Retain ordinary vault use and prevent repeat dispatch. |

## Delivery order

Each product links its own feature plans. Find the other product’s plans in `opensoft/openPass-spec/requirements/mobile-delivery-plan.md`. The last column identifies the existing check after all stories. It remains outside the US1 range.

| Step | Feature | Direct inputs | First outcome | Through US1 | Final check |
| --- | --- | --- | --- | --- | --- |
| 01 | openPass 004 · openPass | Independent | Reach a locked Personal vault without a connected service. | T001–T014 | T022 |
| 02 | openPass 005 · openPass | 004 | Save one login and return only the selected fields to a verified destination. | T001–T011 | T021 |
| 03 | openPass 006 · openPass | 004, 005 | Find the same authorized item across views without retaining its secret in a shortcut. | T001–T009 | T021 |
| 04 | openPass 007 · openPass | 004, 005 | Close one sharing path while leaving other links and independent grants intact. | T001–T008 | T021 |
| 05 | openPass 008 · openPass | 004, 005, 006 | Account for every reviewed import row before reporting success. | T001–T010 | T021 |
| 06 | openPass 009 · openPass | 004, 007, 008 | Keep a viable sign-in route while separating account sessions from phone permissions. | T001–T010 | T021 |
| 07 | openPass 010 · openPass | 004, 005, 008, 009 | Recover the same Personal vault and distinguish regained access from control of a missing phone. | T001–T010 | T022 |
| 08 | openPass 011 · openPass | 007, 009, 010 | Change membership and management rights without changing unrelated vault ownership. | T001–T009 | T025 |
| 09 | openPass 012 · openPass | 005, 006, 009, 010 | Show incomplete security coverage honestly and let the owner fix one login at a time. | T001–T006 | T024 |
| 10 | [026](../specs/026-mobile-wallet-workflows/delivery-plan.md) · openWallet | Independent | Resolve a wallet and show which credentials can actually be recovered on another endpoint. | T001–T011 | T021 |
| 11 | [027](../specs/027-mobile-agent-management/delivery-plan.md) · openWallet | 026 | Register an accountable agent without granting it authority by default. | T001–T009 | T021 |
| 12 | [028](../specs/028-mobile-agent-protection/delivery-plan.md) · openWallet | 027 | Contain one branch while exposing what is still unconfirmed elsewhere. | T001–T009 | T020 |
| 13 | [029](../specs/029-mobile-agent-oversight/delivery-plan.md) · openWallet | 026, 027, 028 | Admit one bounded use and retain the evidence needed to explain it later. | T001–T010 | T020 |
| 14 | openPass 013 · openPass | 004, 005, 009, 026, 027, 028, 029 | Qualify passkey sign-in and agent use independently after the seven predecessor assessments. | T001–T008 | T022 |

## Approved decisions

### D01

**Use six review checkpoints and retain the approved order.** Treat the two independent starts as separate proofs. Complete the planned sequence for each feature before moving to its consumers. The full sequence has 34 direct dependencies. An earlier feature may demonstrate a later route with a simulated return while the integrated result remains pending. That outstanding result cannot be used to claim the later feature has passed.

Before any future implementation, select the exact product, feature, clients and route tiers, name the delivery owner, record exclusions and confirm the necessary product and security reviews. Recheck the assembly, both pins, working changes and feature numbers against [B01–B06](mobile-delivery-baseline.md#approved-decisions). The approved comparison remains the reference. No checkout has been chosen.

### D02

**Use the 45 approved stories as increments.** Include setup and foundation once in each first increment. Keep the 14 final checks after the last story. The 302 open tasks divide into 28 setup and foundation tasks, 260 story tasks and 14 final checks. The work order preserves the 45 allowed pairs within stories. Start a pair only when both tasks have their required inputs, including any shared file from another feature. Both tasks must finish before the next common task. Treat every other task on that feature’s path as sequential.

Use the paired examples on each dependency to demonstrate the handoff under interruption. Before claiming a result, check the full selected scenarios, earlier story behavior and affected return paths against the same revision. A minimum input listed for an isolated exercise never waives the actual predecessor evidence. If scope is narrowed later, record omitted tasks and cases explicitly and review the adjusted dependencies.

### D03

**Keep route tiers independent of story priority.** The 56 workflows have 250 MVP, 251 Beta and 120 Future previews. The 621 original previews lead to 574 distinct destinations. Of 47 reused routes, 10 have different source and destination tiers. Keep both labels. For example, W06.7 is Future even though it opens the MVP W12.1 review. The existing reviewer screen grants no early delegation authority.

Of 45 increments, 27 touch more than one tier. Of 778 primary cases, 117 refer to previews in multiple tiers. Keep one primary story and task per case. For a selected client and tier, evaluate every applicable route and condition and leave the others visible as deferred. P38 household membership and management succession retain their Beta scope. Company domain review, groups and administrators remain Future.

### D04

**Serialize shared files and recheck the receiving scope.** The baseline covers 287 source paths and 215 proposed tests. Thirty openPass source paths recur across features, producing 71 transitions from the prior feature’s last touch to the receiver’s first. Reconcile each file with its accepted revision and repeat the affected earlier checks after the receiving change. A file overlap controls editing order without conferring product authority. The 53 test paths serving multiple tasks need attributable results per case. The four wallet features share contracts. They have no recurring mobile source paths across features.

Two separate local S08 references advanced after the baseline. In the code comparison from `1bd02e8` to `41b6c09d43472e2079d12807e4959a0864ad0d6c`, only `src/human-vault/web/shared-page.mjs` overlaps planned paths. Recheck 007 T017 and T021 before 011 T009. The spec comparison from `e536d03` to `86a8d2769b55decb4743e4f09b613ffd1cdd31e4` adds evidence to the separate incident task list. Carry no qualification across branches. Preserve B04, including the distinct meanings of 3.15 and 3.16. Recheck moving references before selection.

### D05

**Record evidence at the level it can support.** For each selected case capture the feature, story, task, case, original route and tier, client and build, exact revisions, starting permissions, action, expected and observed results, and a redacted evidence reference. Distinguish pass, fail, skipped, blocked and unknown. Retain original operation identifiers only as fictional or opaque aliases. A missing reply is unknown until reconciled. Preserve confirmed revocation and write pauses during any retry.

| Future review | Evidence required | What stays open |
| --- | --- | --- |
| Story | All applicable cases, including interruption and access loss, meet the stated outcome on the recorded revision | Any unselected branch, client or tier |
| Feature | All selected story results, regression checks, accessible navigation, privacy and the final task result | Any later service return lacking current evidence |
| Android | Match the vault build to 004 T010, T014, T022, 010 T022 and 013 T012. Match autofill to 005 T009 and T011 | Physical acceptance, caller association and device behavior require their own results |
| openWallet | Keep the numbered Python checks distinct for 026–029 and compare holder, policy and consumption outcomes | Packaging, native transport and provider support |
| Integration | Both sides agree on the same scope, version, attempt and result. Reject late or mismatched responses | Unavailable partner or unsupported contract |
| Release | Separate authorization and the applicable client, physical and release evidence | No pilot, publication or deployment follows from a design decision |

### D06

**Decide the two linked paths independently.** Keep openPass standalone and passkeys in openWallet. Proof for one path cannot substitute for the other. Use fictional requests in design review. Product and physical tests remain deferred.

| Path | Inputs before use | Interruption and exit |
| --- | --- | --- |
| X01 · 013 US1–US2 | Approved connection, compatible lookup and provider versions, corresponding fixtures, verified site or app and distinct user consent | Expire checks within 60 seconds. A missing lookup is unavailable. Discard a changed caller and retain permitted standalone use. Require separate platform evidence |
| X02 · 013 US3–US4 | Current holder and chain, live policy, holds and limits, plus both decisions for the same enrolled operation | A pre-admission revocation prevents dispatch. Reconcile one previously admitted operation without another debit or dispatch. Record external sign-out separately |

The wallet lookup fixtures in 3.1, openPass consumer 1.1 and 13 open provider actions remain independent obligations. Preserve the existing 43 outstanding mobile OpenSpec tasks. Keep the QA vault intact, the store listing in draft and the live pilot closed.

## Return checks

The first use of a later route can be simulated. Revisit the original entry when the receiving feature is available. Require a matching return and repeat with an expired, missing or changed result. Without that proof keep the dependent effect closed and preserve eligible standalone alternatives.

Eleven rows below show a route to a later feature. Four rows keep their original destination and require a later acceptance check. Edit login belongs to the 004 preview inventory and uses 005 case P04-03. Three private alert surfaces in 009 also carry incident checks in 012. These assignments add no new previews, cases or feature dependencies.

| Original reference | Start | Recheck with | Boundary |
| --- | --- | --- | --- |
| P01.12 → P31.1 | 004 | openPass 010 | Keep kit setup unconfirmed until the owner returns its receipt. |
| P02.10 → P04.1 | 004 | openPass 005 | Recheck the unlocked item and revision before opening details. |
| P02.11 · Edit login | 004 | openPass 005 | Keep the draft unavailable in 004 until 005 confirms P04-03 for the original login revision. |
| P02.13 → P31.1 | 004 | openPass 010 | Keep kit setup unconfirmed until the owner returns its receipt. |
| P02.14 → P31.9 | 004 | openPass 010 | Recovery still requires the owner proofs for the original vault. |
| P02.15 → P28.1 | 004 | openPass 009 | Read current registrations without inferring session closure. |
| P02.16 → P34.1 | 004 | openPass 010 | No local access before separate offline enrollment. |
| P30.1 · Notification Center | 009 | openPass 012 | An inbox read can change unread status only. Recheck report eligibility and correction history in 012. |
| P30.4 · Security alert | 009 | openPass 012 | Require authenticated review of the current site and revision before opening 012. A notification never authorizes a change. |
| P30.11 · Lock screen | 009 | openPass 012 | Expose only a generic public notice. After unlock recheck the active scope and retire stale results in 012. |
| [W01.13](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) → X01.1 | 026 | openPass 013 | Account confirmation cannot link a credential or sign in. |
| [W06.7](../openspec/changes/define-mobile-agent-management/coverage.md#w06) → W12.1 | 027 | [029](../specs/029-mobile-agent-oversight/delivery-plan.md) | A pending request grants no child authority. |
| [W06.9](../openspec/changes/define-mobile-agent-management/coverage.md#w06) → W12.14 | 027 | [029](../specs/029-mobile-agent-oversight/delivery-plan.md) | Only the matching reviewer decision can deny the request. |
| [W08.10](../openspec/changes/define-mobile-agent-protection/coverage.md#w08) → W13.1 | 028 | [029](../specs/029-mobile-agent-oversight/delivery-plan.md) | Scheduling a review does not change grant validity. |
| [W12.9](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) → X02.3 | 029 | openPass 013 | A private selection gives no broker authority. |

## Planning files

The openWallet files below cover 4 feature plans, 82 tasks, 170 primary cases and 248 original previews. All execution fields are deferred.

| File | How to use it |
| --- | --- |
| [Work order](mobile-delivery-planning/work-order.csv) | Match each existing task to its increment, prior tasks, permitted partner, cases and proposed test. The first task of a dependent feature lists its predecessor close checks. A blank primary scenario field means the task supports verification without owning a separate case |
| [Dependency checks](mobile-delivery-planning/dependencies.csv) | Read each example as feature, story, task and case. Compare both sides under the interruption described |
| [Routes](mobile-delivery-planning/routes.csv) | Locate a source preview, its case owners, the destination tier and the last feature to recheck. Read all applicable cases against the [approved case list](mobile-delivery/cases.csv) |
| `openPass-spec/requirements/mobile-delivery-planning/shared-files.csv` | Follow each recurring source path from the prior task to the next feature. Use the [approved path inventory](mobile-delivery/paths.csv) to check affected files |

**Reference revision** · [Approved baseline fingerprint](mobile-delivery-baseline.md#review-fingerprint) `62e69981786642c69d1c06a75cfd8dd86e7279455a2440abbd4b47fbba813eca`. Both cached assembly references and the four component pins matched that comparison. This is a local document review without a remote refresh.

**Review limits** · The approved tasks and their commands remain unchanged. No task was executed. The delivery plan link and approval paragraph are outside the original catalog input used in the baseline comparison.

## Review fingerprint

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `fe678544b7760e9b7ebdaf6254f0fee791090281f7a092b11fb40499166f0944` |
| Approved on 2026-12-28 | `ef79b7fab6af41f5e6fd50f09939f3961519f720d20c33709f3289c150beead8` |

The first value identifies the package Brett reviewed. The second includes the approval in both product plans and all 14 feature plans. The seven planning CSV files and all execution statuses are unchanged.

To verify the approved revision, hash the concatenated bytes of the 14 feature plans in delivery order. Then include openPass followed by openWallet. For each product include the planning CSV files in alphabetical order and the product plan through the newline after Review limits. Exclude this fingerprint section.
