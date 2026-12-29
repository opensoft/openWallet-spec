# openWallet mobile delivery evidence reconciliation

**Brett approved EC01–EC06 for all 14 features · Design and specification only · 2026-12-28**

[Findings](#findings) · [Feature order](#feature-order) · [Approved decisions](#approved-decisions) · [Local registers](#local-registers) · [Approved handoff](mobile-delivery-evidence-handoff.md#approved-decisions) · [Catalog](mobile-design-catalog.md)

**Combined approval** · On 2026-12-28 Brett approved EC01–EC06, all 14 reconciliation briefs and their supporting registers for First and cumulative Next. “Approved all. Keep it design and spec only.” Approval covers the written reconciliation rules and findings only. All exclusions remain in force. Reviewer assignment, evidence collection and transfer, implementation, product testing and release remain on hold.

## Findings

The approved scope, dependency records, plans, readiness and handoff agree on the expected plan IDs. All 778 adopted triggers, outcomes and additional conditions match their planned text after formatting normalization. No planned ID was lost, duplicated or added in the handoff. Product evidence is still absent. Nothing here establishes a product result.

| Where totals can mislead | Reconciliation required |
| --- | --- |
| 48 plan IDs share 22 combinations of case, client and destination across 12 scenarios | Match the source route as well. Collapsing these groups would lose 26 distinctions. |
| Six packets contain fewer eligible tasks than their feature | Apply five extra client splits and exclude 20 other-client path entries. These are counts by packet and path. |
| 99 client rows describe a joint comparison | Keep 42 limited to selected branches and three subject to further holds. All 54 remaining rows still need independent evidence. |
| 36 shared-file transitions occur in both scopes | The participating tasks change for 12. Even the other 24 require a candidate and revision check before reuse. |

## Feature order

Read the two scopes separately in this order. The figures below cover both products. For the other product use `opensoft/openPass-spec/requirements/mobile-delivery-evidence-reconciliation.md` at the same combined revision.

| Step | Product and feature | Cases | First plans | Through Next plans | Discrepancy to resolve |
| --- | --- | --- | --- | --- | --- |
| 01 | openPass 004 · Sign in and open Personal | 79 | 181 | 193 | Two routes, one destination |
| 02 | openPass 005 · Save and use private items | 83 | 96 | 109 | A shared rules file covers different callers |
| 03 | openPass 006 · Find, organize and recover items | 67 | 27 | 92 | An old revision conflicts with current policy |
| 04 | openPass 007 · Share a login or a vault | 47 | 0 | 150 | Two lists disagree about a link |
| 05 | openPass 008 · Move and back up Personal | 31 | 0 | 57 | The sum is right but a row is missing |
| 06 | openPass 009 · Manage an account and its sessions | 62 | 266 | 277 | A notification preview is treated as consent |
| 07 | openPass 010 · Recover access and limit device exposure | 64 | 245 | 245 | Recovery appears complete on another route |
| 08 | openPass 011 · Manage membership, succession and recovery | 49 | 0 | 26 | A late invitation conflicts with withdrawal |
| 09 | openPass 012 · Review and fix security findings | 99 | 14 | 112 | A corrected count looks like new work |
| 10 | openWallet [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/delivery-evidence-reconciliation.md) | 38 | 80 | 123 | Inspection is mistaken for acceptance |
| 11 | openWallet [027 · Register agents and delegate work](../specs/027-mobile-agent-management/delivery-evidence-reconciliation.md) | 38 | 54 | 60 | Two attempts may refer to one wallet |
| 12 | openWallet [028 · Protect and contain agents](../specs/028-mobile-agent-protection/delivery-evidence-reconciliation.md) | 48 | 56 | 105 | Overlapping risk lists inflate headcount |
| 13 | openWallet [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/delivery-evidence-reconciliation.md) | 46 | 93 | 129 | A timeout is treated as unused capacity |
| 14 | openPass 013 · Connect passkey and agent sign-ins | 27 | 29 | 77 | A recent lookup is offered as sign-in proof |
|  | **Total** | 778 | 1141 | 1755 |  |

<a id="decisions"></a>

## Approved decisions

### EC01

**Reconstruct the expected set before matching references.** Use the approved [scope](mobile-delivery-scope/selection.csv), [case conditions](mobile-delivery-evidence/cases.csv), [observations](mobile-delivery-evidence/observations.csv), [readiness targets](mobile-delivery-evidence-readiness/targets.csv) and [handoff lookup](mobile-delivery-evidence-handoff/lookup.csv). Match product, feature, scope and full plan ID, including source route and client. Confirm the candidate, client build, policy, authority and accepted revisions before relying on any earlier record.

| Inventory | First | Added in Next | Through Next |
| --- | --- | --- | --- |
| Route and scenario combinations | 754 | 597 | 1,351 |
| Plans after splitting by client | 1,141 | 614 | 1,755 |
| Behavior, including conditional branches | 1,017 | 593 | 1,610 |
| Guard only | 124 | 21 | 145 |

A later review must compare expected and supplied IDs in both directions. List missing and unexpected IDs separately. Flag a repeated reference within a role, preserve different attempts and count each plan once per scope. A reference copied across roles cannot supply independent confirmation. The same operation may have several attempts. Keep its alias stable and match each attempt to its own authority, time and result.

First and Through Next together contain 2,896 scope entries. The latter includes all earlier plans. Exclude 904 deferred route and scenario combinations, including 21 with MVP sources. Of 778 scenarios, 251 have no selected target through Next. A missing plan outside scope needs no substitute.

### EC02

**Preserve the source and the permitted claim.** Read [cases](mobile-delivery-evidence-reconciliation/cases.csv) before consolidating. The 48 IDs sharing destinations are already in First. For example, `004-US1-M05-03-P01.6@WEB` and `004-US1-M05-03-P02.7@WEB` both land at P01.6. A second copy of the first reference leaves the return unobserved. Keep each source identifiable without requesting a second creation.

- In First, two case and client combinations contain both a safeguard and a behavior claim. Through Next there are ten across nine scenarios. In P21-23, P30.4 stays a private alert safeguard even after P21.1 gains browser behavior. A verified refusal supports only the refusal.
- Forty-six earlier IDs move from isolated branches to behavior on the same client. Their prior results cannot qualify newly included branches. Compare all applicable conditions and retain the earlier scope.
- Of 614 added plans, 84 land on MVP destinations. They include 71 with MVP sources and 13 from Beta. Keep them in Next. Destination tier alone cannot determine inclusion.
- Retain P04-05 with the selected P07-07 clipboard check and P31-10 with P31-09. For P15-06 the independently required P08-13 restriction remains deferred as a separate action. Require a current-policy refusal without disclosure, writes or history changes before full restore or N-D005-006@WEB credit. P08-12 import cannot substitute.

### EC03

**Check tasks at the packet level.** The [approved packet index](mobile-delivery-evidence-handoff/packets.csv) identifies paths split between selected and excluded work across a feature. A separate check is needed when tasks are selected for different clients of that feature. Intersect each [path](mobile-delivery-evidence-readiness/paths.csv) with the packet’s eligible [task IDs](mobile-delivery-evidence/checks.csv). Keep the original exclusions. Require attributable assertion references for every applicable task.

| Packet | Additional restriction within selected work |
| --- | --- |
| N-004-VAULT | Separate browser import task T012 on the shared onboarding rules path. |
| F-005-VAULT and N-005-VAULT | Keep T006 and T008 on the shared rules path. Exclude T009 and T010 from the Vault claim. |
| F-005-FILL and N-005-FILL | Keep T009 and T010 on the same path. Exclude T006 and T008 from the Autofill claim. |
| N-005-VAULT and N-005-FILL | Six further browser-only paths per packet are outside those client claims. |
| N-012-VAULT | All eight additional browser-only paths stay outside the Vault alert safeguard. |

The additional shared-path splits touch 48 targets in First and 105 through Next. They supplement the six and five scope-level mixed paths respectively. See [packets](mobile-delivery-evidence-reconciliation/packets.csv) for exact line numbers and task IDs. This changes attribution only. No task is removed from the approved scope.

The approved pins lack all 215 planned test paths. The 208 cumulative Vault observations without named build checks still need applicable build references. Keep browser, Vault, Autofill, reference, service and external results separate. A path match cannot verify actual collection, an installed build, physical behavior or provider support.

### EC04

**Reconcile every side of a comparison.** Start with [comparisons](mobile-delivery-evidence-reconciliation/comparisons.csv). Its 34 dependencies and 51 returns each have both scopes. Read the corresponding client rows at the scheduled review step in the [handoff](mobile-delivery-evidence-handoff/comparisons.csv). Use the product named in `source_register` for the [joint plan](mobile-delivery-evidence/joint.csv) and [readiness limits](mobile-delivery-evidence-readiness/links.csv). Preserve producer, first entry where applicable and receiver. An empty side stays unobserved. A guard supplies no evidence of the positive action.

| Client comparisons | First | Through Next |
| --- | --- | --- |
| Joint with a branch restriction | 19 | 23 |
| Joint with an additional hold | 0 | 3 |
| Other joint comparisons, still open | 20 | 34 |
| Local, subset, guard, separate clients or excluded | 96 | 81 |
| Total | 135 | 141 |

Across 44 client comparisons the same plan fills more than one role. Keep 1,763 role references but count 1,608 distinct comparison and plan pairs. For P02.11 the 005 receipt may be referenced in both roles. Keep the two checks separate. Preserve the 50 later return reviews and 55 comparisons with earlier receiving plans. Those groups overlap.

In cumulative Next, 005 → 012 and 005 → 013 are paired at route level without a complete matching client. Keep P06.2 with Autofill. The two N-D004-013 rows remain conditional even though both routes match. The third additional joint hold is the restore restriction in EC02.

All 28 cross-product rows are reviewed under openPass 013. Eight reference openWallet return records. Preserve the original caller, account, version, separate consent and lookup validity of at most 60 seconds. Keep all 48 X01 behavior claims conditional and hold positive sign-in. Keep openPass standalone and passkeys in openWallet. X02, replacement, removal, child creation and broker dispatch remain deferred.

### EC05

**Reconcile both orders before reusing a result.** The [paired rechecks](mobile-delivery-evidence-reconciliation/rechecks.csv) connect all 214 review IDs across scopes. For a task compare `retained_after` against `compare_after` in the [approved order](mobile-delivery-dependencies/order.csv). The latter includes earlier inputs through omitted steps and shared-file predecessors. Following retained tasks alone would miss 152 input references across 28 tasks in First and 43 across 16 tasks through Next. These are comparison requirements, never additional work authorization.

- The 32 First decisions lead to 23 comparisons with returned inputs and nine reassessments. Eight more tasks enter with decisions in Next. That accounts for 49 direct decisions and 23 repeats on 40 tasks.
- Of 71 shared-file transitions, 27 enter in Next and eight stay out. Twelve change participants and 24 keep the same task pair. For example, the prior server task for 006/T009 changes from 005/T011 to 005/T020. Identify the last actual edit and compare both accepted revisions.
- Revisit applicability for all 1,141 carried plans. Use the [handoff rechecks](mobile-delivery-evidence-handoff/rechecks.csv) and [indirect effects](mobile-delivery-evidence-handoff/impact.csv). Reuse only a documented unchanged claim with matching authority, revisions, subject, environment and conditions. Preserve the earlier result alongside any new record. Never add overlapping downstream counts.

No delivery candidate was selected. Recheck the [approved references](mobile-delivery-evidence-readiness.md#reference-check) if a candidate is proposed, including 004/T014 if the separate incident revision enters scope.

### EC06

**Resolve conflicts by effect and authority.** Use the existing [transfer sheet](mobile-delivery-evidence-handoff/transfer.md), [decision record](mobile-delivery-handoff/record.md) and [observation worksheet](mobile-delivery-evidence/observation.md) only under later authorization. Keep the shared templates blank. For each gap retain the disputed ID and revision, scoped claim, confirmed effect, unresolved effect, permitted next lookup and responsible authority.

| Discrepancy | How to carry it forward |
| --- | --- |
| Missing, unexpected, wrong client or wrong revision | Identify both sides of the mismatch. Leave the expected claim open. Do not promote unexpected work. |
| Duplicate reference or repeated attempt | Count a repeated reference once. Preserve each attempt. If two effects are confirmed, report both and the violated condition. |
| Client and service reports disagree | Keep both reports and their times. Check the effective service decision for the same operation. Keep any independent external effect unresolved. |
| Stale role, device, caller or policy | Preserve the earlier state and withdraw reliance on it for changed claims. Return the affected comparisons to their reviewers. |
| Interrupted or unknown submission | Seek the original status from the responsible service when authorized. Never repeat a write, grant, delivery, debit or dispatch to manufacture certainty. |
| Unsafe reference | Request an opaque redacted reference with permitted access and retention. Do not copy secrets, identities, vault content, raw replies or logs. |

Use [EP06](mobile-delivery-evidence.md#ep06) for future dispositions. No unrun plan receives a disposition. A receipt acknowledges references only. Keep the 43 mobile and 15 linked X01 [obligations](mobile-delivery-evidence-readiness/gates.csv) open. Item 004/2.4 still requires authorized handoff and 004/2.5 final qualification. Product, security, physical acceptance, pilot, publication and release remain separate. Preserve the QA vault, draft listing and closed pilot.

## Local registers

| File | Local rows | How to read it |
| --- | --- | --- |
| [cases.csv](mobile-delivery-evidence-reconciliation/cases.csv) | 170 | Use the case ID and the original evidence cases line. Separate guard, branch, conditional and deferred references. A plan can appear in more than one list. |
| [packets.csv](mobile-delivery-evidence-reconciliation/packets.csv) | 8 | Use the packet ID and original handoff line. All path line numbers refer to readiness paths, including the header as line 1. Each grouped entry gives the line followed by task IDs. |
| [comparisons.csv](mobile-delivery-evidence-reconciliation/comparisons.csv) | 15 | Read both scope columns at the review step. Match review ID and client in the handoff. A blank joint column grants no credit. |
| [rechecks.csv](mobile-delivery-evidence-reconciliation/rechecks.csv) | 8 | Match the task or file within its feature and follow both review IDs. Extra inputs supplement the retained task list. File arrows give the earlier and receiving task. |

Use stable IDs after any reordering. Resolve all references in the named product and approved revision. Files are local to each product. The briefs use fictional discrepancies only. No authorization, operational receipt or test result is recorded.

**Document checks** · Compared copies of all 39 packet ID lists with one omission, duplicate, client substitution and excluded row per packet. Also checked 44 equal-count route substitutions and 44 shared-role cases. Each discrepancy was detected without changing the source records. These checks evaluated the written mappings only.

## Review fingerprint

**Approved evidence handoff input** · `82c28b43f32987c5bd6ecc14945ec12b5796bb263a2b092ce36b9c768fdf2b73`

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `38fb044722318252e769501177514a7afdcf8c4367768ba18c65466d0b8a1ae2` |
| Approved on 2026-12-28 | `1f4ed619524164e7edf6a1c54b9b20183367bc5072735a0210b3ee65cdfb1649` |

Both guides and all 14 feature briefs record the approval. The eight reconciliation CSV files remain byte-for-byte unchanged. All 1,013 reconciliation records retain open evidence and deferred execution.

Hash the 14 reconciliation briefs in review order. Then for openPass followed by openWallet include the four reconciliation CSV files in filename order, followed by the guide through the newline after Local registers. Omit this fingerprint section and the catalogs.
