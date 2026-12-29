# openWallet mobile delivery readiness

**Brett approved E01–E06 and all 70 criteria for 14 features · Design and specification only · 2026-12-28**

[Feature order](#feature-order) · [Approved decisions](#approved-decisions) · [Delivery record](#future-delivery-record) · [Evidence maps](#evidence-maps) · [Approved plan](mobile-delivery-plan.md) · [Approved baseline](mobile-delivery-baseline.md) · [Catalog](mobile-design-catalog.md)

**The written plan supports a scoped delivery review for all 14 features. No feature has authorization to begin implementation.** The approved documents leave the delivery revision, accountable owner, supported clients, selected routes, exclusions and product and security decisions open. No build, device or release result is inferred.

**Combined approval** · On 2026-12-28 Brett approved E01–E06 and all 70 written criteria across the 14 openPass and openWallet features. “Approved all. Keep it design and spec only.” The decision covers the scope boundaries and required evidence. All 302 implementation tasks and 43 outstanding mobile OpenSpec items remain open.

| First decision | Proposed scope for a later handoff | Limit |
| --- | --- | --- |
| openPass 004 · US1 | T001–T014. Resolve one Personal identity through an interrupted setup and keep Start empty available | Do not declare every sign-in method, kit output or import format supported. The 55 cases span MVP and Beta |
| openWallet 026 · US1 | T001–T011. Resolve the holder and prove distinct recovery endpoints per credential | Independent at step 10. All 12 cases reference MVP previews. The offline service cannot qualify a device provider |
| Other 12 features | Preserve the approved predecessor order and the service evidence each action needs | Withhold dependent effects when evidence is missing. Assess 013 last with two independent decisions |

## Feature order

Follow the [six approved checkpoints](mobile-delivery-plan.md#milestones). Each product links its own assessments. The companion is `opensoft/openPass-spec/requirements/mobile-delivery-readiness.md`. Later examples count dependency examples exercised after US1. Other file transfers count shared files received from features outside the direct prerequisite list. A zero says nothing about execution.

| Step | Feature | US1 cases | Later examples | Other file transfers | Reviewer checklist |
| --- | --- | --- | --- | --- | --- |
| 01 | 004 · Sign in and open Personal | 55 | 0 | 0 | openPass |
| 02 | 005 · Save and use private items | 33 | 0 | 0 | openPass |
| 03 | 006 · Find, organize and recover items | 33 | 1 | 0 | openPass |
| 04 | 007 · Share a login or a vault | 21 | 1 | 5 | openPass |
| 05 | 008 · Move and back up Personal | 16 | 0 | 5 | openPass |
| 06 | 009 · Manage an account and its sessions | 29 | 2 | 0 | openPass |
| 07 | 010 · Recover access and limit device exposure | 24 | 2 | 0 | openPass |
| 08 | 011 · Manage membership, succession and recovery | 15 | 2 | 0 | openPass |
| 09 | 012 · Review and fix security findings | 12 | 4 | 3 | openPass |
| 10 | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/delivery-readiness.md) | 12 | 0 | 0 | [5 questions](../specs/026-mobile-wallet-workflows/checklists/delivery-readiness.md) |
| 11 | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/delivery-readiness.md) | 14 | 0 | 0 | [5 questions](../specs/027-mobile-agent-management/checklists/delivery-readiness.md) |
| 12 | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/delivery-readiness.md) | 23 | 0 | 0 | [5 questions](../specs/028-mobile-agent-protection/checklists/delivery-readiness.md) |
| 13 | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/delivery-readiness.md) | 25 | 1 | 0 | [5 questions](../specs/029-mobile-agent-oversight/checklists/delivery-readiness.md) |
| 14 | 013 · Connect passkey and agent sign-ins | 10 | 4 | 5 | openPass |

<a id="decisions"></a>

## Approved decisions

### E01

**Separate design acceptance from delivery entry.** Retain the existing open tasks and the named boundaries below. Use the [future delivery record](#future-delivery-record) to collect evidence for a particular scope. Proposed reviewer roles identify responsibilities only. The current records do not name assignees.

| OpenSpec scope | Open items | Evidence still required |
| --- | --- | --- |
| 004 · 2.2 and 2.3 | 2 | Enabled identity policy and per-client file capability before support claims. Distinguish private kit output from import support |
| 004 · 2.4 and 2.5 | 2 | Confirm the actual feature identity and coverage for M01–M10 and MX at authorized handoff. Retain non-Apple client outcomes for final release testing |
| Other 13 · 3.1 | 13 | Review design trade-offs, authority, tiers, accessibility, cancellation, interruption and lost access |
| Other 13 · 3.2 | 13 | Name the owner, select the current scope and dependencies, link each selected case to evidence and expose exclusions |
| Other 13 · 3.3 | 13 | Record product and security review before starting implementation. Keep build, physical and release evidence separate |

### E02

**Choose scope by client and original route, never by story priority alone.** The 14 first increments contain 134 tasks including setup and foundation. Their 322 cases are a subset of the approved 778. Count each case once in the table, even if several routes cite it.

| Case scope | MVP only | Beta only | Future only | Multiple tiers | Total |
| --- | --- | --- | --- | --- | --- |
| First stories | 173 | 85 | 21 | 43 | 322 |
| All stories | 242 | 318 | 101 | 117 | 778 |

In 004, M04-07 spans MVP address and returning routes plus Beta work SSO. M08-10 connects the MVP summary to Beta import routes. In 011, P38-05 crosses the Beta household and Future company directory. Describe the selected branch and leave the others deferred. A verified address is insufficient for work access. A household decision supplies no company authority.

### E03

**Record the first boundary and the later proof separately.** All 34 dependencies have paired cases in the approved plan. Seventeen receiving examples belong to US1 and seventeen belong to a later story. The handoff map keeps each original pair and adds a first-story scope reference for the latter group. That reference limits the claim and leaves the original evidence due.

For example, 009 can present current account controls at P27-04. It still needs 007 ownership evidence at P27-14 and 008 export handling at P27-24 in US3. All four approved receiving examples for 012 occur after US1. Showing incomplete findings correctly cannot establish a successful password change or a reconciled incident.

Keep the [eleven forward routes and four additional surfaces](mobile-delivery-plan.md#return-checks) open for integrated evidence until both sides are available. Retain all earlier return and rejection rules. This creates no new product dependencies and removes none.

### E04

**Reconcile prior edits separately from functional prerequisites.** Of 71 transfers over 30 shared source paths, 18 come from features outside the receiving feature’s direct input list. Eleven first affect US1. Preserve all ordering constraints. A prior edit controls the revision to review and confers no runtime authority.

| Prior feature | Receiver | Shared files | First touched in US1 | First touched later |
| --- | --- | --- | --- | --- |
| 006 | 007 | 5 | 3 | 2 |
| 007 | 008 | 5 | 3 | 2 |
| 011 | 012 | 3 | 2 | 1 |
| 010 | 013 | 2 | 1 | 1 |
| 012 | 013 | 3 | 2 | 1 |

For 013, compare the last 010 change to the vault activity before T012, even though 010 is absent from the seven product inputs. Compare the 012 server and vault view before 013 T008. The receiving assessments identify every affected task and path.

The local S08 spec advanced from `86a8d27` to `154ca323c4a18a2ba8e89e980a3fe2f87173dddb` after planning. The difference updates an incident evidence note in `expand-openpass-password-manager/tasks.md`. The note leaves old alerts after revocation, full cross-vault acceptance and RC1 source qualification open. Its cited hosted work was not independently verified. Keep [B04](mobile-delivery-baseline.md#b04) in force. The separate code comparison from `41b6c09` to `7250174229dd31bdc56fa7d61adf95a2a7aec9bb` changes only `tests/acceptance/employee-incidents.test.ts`, outside the planned mobile files. Neither change alters the approved baseline.

### E05

**Require evidence beyond the primary case assignment.** All 778 cases point to 112 rule tasks. The remaining 190 tasks cover 14 setup, 14 foundation, 58 record, 45 view, 45 flow and 14 final checks. The evidence map ties each case to the view, flow and close task for its scope. These references identify where to look for supporting results. They do not assert that those results exist.

| Static comparison | Finding | Required distinction |
| --- | --- | --- |
| openPass code `c3ac81fc7463` · `package.json` and `.github/workflows/test.yml` | The default test pattern targets TypeScript. It misses all 76 proposed browser files. The feature close selectors name both the 81 TypeScript and 76 browser files collectively | Retain browser evidence for each selected flow. Existing named browser jobs or an aggregate package result cannot establish this coverage |
| Android · seven planned build checks | 004 T010, T014, T022, 010 T022 and 013 T012 target the vault. 005 T009 and T011 target autofill | Identify the project and resulting revision. Require separate physical evidence for device behavior, provider return, accessibility and signer association where applicable |
| openWallet code `6fb72ed4c820` · `pyproject.toml` and `.github/workflows/pytest-suite.yml` | The suite targets the tests tree. All 58 proposed checks have distinct names. The package includes `openwallet_runtime*` while the 86 planned source paths are under `src/mobile_wallet/` | Separate future test collection from installability and native support. Decide package inclusion before claiming a mobile distribution |

All 215 proposed test paths match their own feature’s final selector by name. None matched another feature’s selector. All are absent from the compared code pins. These are path comparisons only. This assessment ran no product test collection or execution.

### E06

**Withhold each linked effect until its own evidence is current.** Keep openPass usable independently and passkeys in openWallet. For X01 preserve openPass consumer 1.1, [openWallet lookup 3.1](../openspec/changes/add-openwallet-passkey-lookup/tasks.md) and the [13 open provider items](../openspec/changes/add-openwallet-passkey-provider/tasks.md). Require compatible versions, verified caller and account, and separate holder consent. Keep confirmed absence distinct from unavailability and enforce a maximum lookup lifetime of 60 seconds.

For X02 require the current holder and grant chain, active policy, holds and remaining use, and independent admission for the same enrolled operation. Revocation before admission prevents dispatch. Reconcile an admitted operation by its original identity without repeating a debit or dispatch. An outstanding provider sign-out stays unknown. Never use personal lookup evidence to clear an agent decision.

## Future delivery record

Use one record per proposed feature, client and scope decision. No entry is selected by this assessment.

| Field | Evidence to attach in a future authorized review |
| --- | --- |
| Accountability and scope | Responsible owner, decision date, product, feature, story, client build, chosen preview IDs and tiers, deferred branches and exclusions |
| Revision | Exact assembly, code and specification identifiers, both pin records, reviewed differences and affected shared paths. Recheck the local comparison against that candidate |
| Entry | Applicable OpenSpec items, product and security dispositions, current predecessor evidence and unconfirmed returns. Distinguish a fictional example from an authoritative result |
| Acceptance | Case, starting permissions, exact action, expected and observed effect, client and service revisions, check references and redacted evidence. Record pass, fail, blocked, skipped or unknown separately |
| Interruption | Original operation alias, confirmed and unresolved effects, scope change, retry boundary and responsible service. Retain no credentials or private values |
| Authority to proceed | Record implementation, physical acceptance, pilot and release decisions separately. A missing decision leaves that activity on hold |

## Evidence maps

openWallet owns 4 assessments, 12 open items, 5 incoming dependencies and 170 primary cases. Each checklist lives beside its feature at `specs/<feature>/checklists/delivery-readiness.md`.

- [Open reviews](mobile-delivery-readiness/open-reviews.csv) identifies the source item, timing, suggested reviewer role and evidence still needed.
- [Handoffs](mobile-delivery-readiness/handoffs.csv) distinguishes the first-story limit from the original receiving example. Each reference gives feature, story, task and case.
- [Case evidence](mobile-delivery-readiness/case-evidence.csv) preserves the original tier for every cited preview. Native columns describe the story’s planned builds. Also retain the feature close check and any separate device obligations.

**Document basis** · The [approved delivery plan](mobile-delivery-plan.md#review-fingerprint) has combined SHA-256 `ef79b7fab6af41f5e6fd50f09939f3961519f720d20c33709f3289c150beead8`. All seven planning CSVs reproduced exactly. The cached assemblies, component pins and tree digests matched the [baseline](mobile-delivery-baseline.md#reference-revisions). The local checklist helper lacks the combined template options. Read-only path resolution, direct file checks and both local templates supplied the same inputs without changing feature selection.

**Holds** · No new checkout, pin movement, implementation, product or physical testing, pilot activation or publication. Preserve the QA vault, draft store listing and closed live pilot.

## Review fingerprint

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `cde252d8bab3b6984b60673816912444efed76b6e1d2b057e83013f65c9308c5` |
| Approved on 2026-12-28 | `2cff6cdbdb7d45114c82306a0f72777b9c57b107e23a81a2096fdfcf51b9c912` |

The approved revision records Brett’s decision in both indexes, all 14 assessments and their checklists. The 70 criteria retain their original wording. All six evidence tables and their execution statuses are unchanged.

Hash the concatenated bytes of each assessment followed by its checklist in feature order. Then for openPass followed by openWallet include the three readiness CSVs in alphabetical order and the readiness index through the newline after Holds. Exclude this fingerprint section.
