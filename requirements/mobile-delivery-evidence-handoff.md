# openWallet mobile delivery evidence handoff

**Brett approved EH01–EH06 for all 14 features · Design and specification only · 2026-12-28**

[Feature order](#feature-order) · [Approved decisions](#approved-decisions) · [File guide](#file-guide) · [Blank transfer sheet](mobile-delivery-evidence-handoff/transfer.md) · [Approved readiness](mobile-delivery-evidence-readiness.md#approved-decisions) · [Catalog](mobile-design-catalog.md)

**Combined approval** · On 2026-12-28 Brett approved EH01–EH06, all 14 feature briefs, the indexes for 39 client packets and both blank transfer sheets for First and cumulative Next. “Approved all. Keep it design and spec only.” Approval covers the written handoff only. All exclusions and holds remain in force. No reviewer is assigned and no candidate is selected. Evidence collection, implementation, product testing and release remain deferred.

**Start here** · Pick a feature below. Read First in order, then repeat for cumulative Next. Open the packet for the exact client. Use [lookup](mobile-delivery-evidence-handoff/lookup.csv) to find one plan ID and its two scope columns. Send only permitted references under a future authorization. No records have been sent or received.

## Feature order

This guide links the openWallet briefs. For the other product use `opensoft/openPass-spec/requirements/mobile-delivery-evidence-handoff.md` at the same combined revision. Each product retains its own records. WEB means mobile browser, VAULT Android Vault, FILL Android Autofill and REF the isolated openWallet reference.

| Step | Product and feature | Clients through Next | First | Next additions | Through Next |
| --- | --- | --- | --- | --- | --- |
| 01 | openPass 004 · Sign in and open Personal | WEB, VAULT | 181 | 12 | 193 |
| 02 | openPass 005 · Save and use private items | WEB, VAULT, FILL | 96 | 13 | 109 |
| 03 | openPass 006 · Find, organize and recover items | WEB | 27 | 65 | 92 |
| 04 | openPass 007 · Share a login or a vault | WEB | 0 | 150 | 150 |
| 05 | openPass 008 · Move and back up Personal | WEB | 0 | 57 | 57 |
| 06 | openPass 009 · Manage an account and its sessions | WEB, VAULT | 266 | 11 | 277 |
| 07 | openPass 010 · Recover access and limit device exposure | WEB, VAULT | 245 | 0 | 245 |
| 08 | openPass 011 · Manage membership, succession and recovery | WEB | 0 | 26 | 26 |
| 09 | openPass 012 · Review and fix security findings | WEB, VAULT | 14 | 98 | 112 |
| 10 | openWallet [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/delivery-evidence-handoff.md) | REF | 80 | 43 | 123 |
| 11 | openWallet [027 · Register agents and delegate work](../specs/027-mobile-agent-management/delivery-evidence-handoff.md) | REF | 54 | 6 | 60 |
| 12 | openWallet [028 · Protect and contain agents](../specs/028-mobile-agent-protection/delivery-evidence-handoff.md) | REF | 56 | 49 | 105 |
| 13 | openWallet [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/delivery-evidence-handoff.md) | REF | 93 | 36 | 129 |
| 14 | openPass 013 · Connect passkey and agent sign-ins | WEB, VAULT | 29 | 48 | 77 |
|  | **Combined** |  | 1141 | 614 | 1755 |

<a id="decisions"></a>

## Approved decisions

### EH01

**Make one handoff per feature, client build and scope.** The 18 First packets and 21 Through Next packets group planned work by client. At a later authorized review split a packet again for distinct builds, policies or environments. Never transfer a result between clients. Features 007, 008 and 011 have no First packet. Keep their exclusions and downstream limits visible.

| Proposed role | What to supply or check | If missing |
| --- | --- | --- |
| Delivery owner | [Decision record](mobile-delivery-handoff/record.md), exact scope, assembly and both gitlinks, pin digests, revisions, local differences and exclusions | Keep the candidate unselected. |
| Product and security reviewers | Independent decisions on the same client, boundaries and unresolved effects | Keep the relevant work on hold. |
| Client and service reviewers | Separate collection authority, allowed environment, fictional fixtures, observable effects and protected storage | Do not collect. |
| Receiving reviewer | Reconcile expected records, actual references, earlier versions, missing sides and the next permitted status check | Return the discrepancy to its responsible authority. |

All roles are proposals. Keep the 43 mobile items and 15 separate X01 items open. Use [gates](mobile-delivery-evidence-readiness/gates.csv) for exact timing. In 004, 2.4 requires a future authorized handoff and 2.5 belongs to final release testing. This document satisfies neither.

### EH02

**Keep the claim as narrow as its observation.** F denotes First and N denotes Through Next. An N packet contains the applicable First plans again and any additions. The 2,896 scope entries describe 1,755 distinct plans. Preserve the original plan ID, source, destination, client, tier and exact [criterion](mobile-delivery-evidence/cases.csv). Keep all 904 deferred route and case combinations outside collection. Of 778 cases, 251 have no selected target.

1. Match the packet in [packets](mobile-delivery-evidence-handoff/packets.csv). Use [lookup](mobile-delivery-evidence-handoff/lookup.csv) to recover the full set. An empty First packet field means the plan enters in Next. An empty hold field never clears a dependency or gate.
2. Check the [observation](mobile-delivery-evidence/observations.csv) and [readiness target](mobile-delivery-evidence-readiness/targets.csv). Include every applicable condition. For isolated branches name what stays out. For guards require independent confirmation of zero prohibited effects.
3. Compare expected IDs with supplied references both ways. Report missing, unexpected, wrong-client and duplicate entries separately. Multiple attempts on one plan keep their own references and count once for inventory.
4. Preserve the First claim when 46 carried targets move from isolated branches to behavior in cumulative Next. Require separate support for newly available branches. Keep all 48 conditional X01 claims on hold.

**Worked lookup** · In openPass `N-006-WEB`, find `006-US3-P15-06-P15.3@WEB`. Read case line 226, observation line 388 and target line 1246. Follow `N-006-I05` and `N-D005-006@WEB`. A matching current-policy refusal must establish no exposure, write or history change. Withhold full restore and joint credit. P08-13 remains deferred and P08-12 cannot supply the missing proof.

### EH03

**Reconcile what could actually be observed.** Check the [task list](mobile-delivery-evidence/checks.csv) and [path inventory](mobile-delivery-evidence-readiness/paths.csv) before using a future collection list. All 215 planned paths were absent at the approved code pins. First selects 161 tasks and cumulative Next 250 of 302. Preserve excluded tasks even if a broad selector would match them. Keep the 49 excluded paths matched in active features in First and the 31 in cumulative Next out of the collection list. Separate selected assertions in six mixed files in First and five in cumulative Next. A path or build name alone supplies no result.

| Client | First | Through Next | Required distinction |
| --- | --- | --- | --- |
| WEB | 423 | 881 | Match browser, origin and service. Verify browser collection explicitly. |
| VAULT | 416 | 438 | Match package, build, signer and authorized device. 192 First and 208 cumulative targets still need a build reference. One verified build may cover several. |
| FILL | 19 | 19 | Match the dedicated build, caller package and signer, requested fields and delivery count. |
| REF | 283 | 417 | Match Python collection, isolated state and reference effects. Keep installation, transport and provider outcomes separate. |

For rendered states retain the [presentation checks](mobile-delivery-handoff.md#presentation). Include viewport, theme, accessible names, protected labels, assistive input, focus after return and safe announcements. Separate visible state, authoritative effect and external confirmation on the [observation worksheet](mobile-delivery-evidence/observation.md).

### EH04

**Route each comparison to its scheduled review step.** [Comparisons](mobile-delivery-evidence-handoff/comparisons.csv) lists 34 dependencies and 51 returns in each scope. Client separation yields 135 First rows and 141 cumulative Next rows. All 276 remain open, including 22 excluded rows. The review step may differ from the source register or the feature owning the receiving plan.

- Read the original [joint record](mobile-delivery-evidence/joint.csv) and [readiness limits](mobile-delivery-evidence-readiness/links.csv) in the product named by `source_register`. Reconcile producer, entry and receiving IDs separately. Return comparisons have no entry side. Keep any empty, partial, limited or different-client side explicit.
- Retain 1,763 references by role. Counting a plan once within each comparison leaves 1,608 comparison and plan pairs. For P02.11 the same 005 plan fills both sides. Match the one receipt to both roles without inventing a second observation.
- Fifty return rows are reviewed later than the source record. In 55 rows the receiving plan includes an earlier feature. Follow `recheck_at`, the actual packet IDs and `refer_back_to`. These counts can overlap. For example, N-RP13.2 is reviewed at 006 even though its receiving plans belong to 005.
- Compare the same subject, effective permission, revision, service contract, caller and operation. Keep partial outcomes local. Of 99 rows marked Joint comparison, two N-D004-013 rows and one N-D005-006 row have explicit additional holds. No other row is presumed complete.

**Across products** · Step 14 in openPass holds all 28 cross-product rows across the two scopes. It reconciles the 026–029 dependency sets and W01.13 and W12.9 returns. Eight return rows point back to the openWallet registers. Preserve the three additional openPass dependencies from 004, 005 and 009. WEB, VAULT, FILL and REF retain their own decisions. For a comparison involving 013 and an openWallet feature, look up the comparison in openPass and the REF plan in openWallet. No cross-product row establishes joint success.

Keep openPass standalone and passkeys in openWallet. X01 requires supported versions, released fixtures, the original verified caller and account, separate consent and a lookup valid for at most 60 seconds. An unavailable or expired lookup cannot prove absence or support sign-in. Keep replacement, removal, X02, new child delegation and broker dispatch deferred.

### EH05

**Send changes back to the reviewers whose claims depend on them.** The [recheck register](mobile-delivery-evidence-handoff/rechecks.csv) covers 49 direct decisions, 23 comparisons with returned inputs and 71 shared-file transitions in each scope. Keep the 43 excluded file rows visible. Identify the last actual contributor, its accepted revision and the receiving change. If no edit occurred, trace the prior contributor. Preserve both earlier records and repeat the affected comparison when required.

1. For one plan use `direct` and `file_or_repeat` on its readiness target. Use the scope-specific [impact](mobile-delivery-evidence-handoff/impact.csv) ID for all indirect rechecks. The 73 groups compress identical lists within a scope and feature. Product columns route the same IDs to their owning registers.
2. For a changed input start with its review ID. Follow `affected_packets` and `plans_by_packet`. Filter each packet by direct IDs or impact membership to find the affected plans. Include the full chain through feature close. Count each plan once per review even when several tasks depend on it.
3. Compare the actual candidate, versions, accepted inputs, authority and scope before proposing any reuse. Identify what remained unchanged and what needs fresh observation. A changed decision does not imply that every affected plan must run.

For example, `N-repeat-F004-T013` directly touches 8 targets. Its downstream total including those 8 is 1,338. Through Next, 1,049 targets have an indirect file comparison and 1,712 have an indirect comparison with a returned input. These sets overlap. A reviewer in openPass may need to look up an earlier decision in openWallet. All 1,141 earlier targets need an applicability review. If the independent incident revision enters a candidate, start with 004/T014 and the [approved reference check](mobile-delivery-evidence-readiness.md#reference-check). No candidate or new baseline is selected.

### EH06

**Return a precise gap when an effect is uncertain.** Use a protected copy of the [blank transfer sheet](mobile-delivery-evidence-handoff/transfer.md) only after separate authorization. Link the governing decision and one worksheet per attempt. Preserve the original operation alias and give each new attempt a separate alias. Record individual effects and the permitted next status check. Never repeat a write, grant, delivery, debit or dispatch to resolve uncertainty.

| Future event | Receiver response |
| --- | --- |
| Missing reference, wrong client, stale revision or unexpected scope | Identify the affected IDs and requested correction. Keep the affected claim open. |
| Earlier result retained but another effect unknown | Preserve the confirmed portion. Refer only the unresolved effect to its original authority. |
| Unsafe or inaccessible material | Do not copy it. Request an opaque redacted reference with access and retention decisions. |
| Records received | Acknowledge receipt only. Keep observation disposition, product and security decisions and release authority separate. |

Use [EP06](mobile-delivery-evidence.md#ep06) for a later authorized disposition. An unrun plan remains open and deferred. Keep both shared templates and the new cover sheet blank. No secrets, identity documents, vault contents, raw replies, traces or live data belong here. Preserve the QA vault, draft store listing and closed pilot.

## File guide

Line numbers include the CSV header as line 1 in the original file. Check the ID and scope before relying on a line. After sorting or a revision change, use stable keys and reconcile the source revision again. Open CSVs as text to retain identifiers. Each feature brief links to the adopted criteria and the open obligations.

| Local file | Local rows | How to use it |
| --- | --- | --- |
| [packets.csv](mobile-delivery-evidence-handoff/packets.csv) | 8 | Match packet ID. Checks lines refer to the evidence plan. Paths and gates lines refer to readiness. Split path lines need separate assertion attribution. |
| [lookup.csv](mobile-delivery-evidence-handoff/lookup.csv) | 417 | Find a plan once. Case and observation lines refer to the evidence plan. Use the matching scope for targets, comparisons and indirect impact. |
| [comparisons.csv](mobile-delivery-evidence-handoff/comparisons.csv) | 30 | Find review ID plus client at the review step. Joint and links lines belong to the source register. Outside denotes an excluded comparison. |
| [rechecks.csv](mobile-delivery-evidence-handoff/rechecks.csv) | 16 | Use review ID. Plan and readiness lines point to the respective rechecks files. Packet counts overlap across reviews. |
| [impact.csv](mobile-delivery-evidence-handoff/impact.csv) | 19 | Find the scope and impact ID. Filter the upstream lists by exact review ID. An empty list means no indirect comparison of that type. |

The [approved plan](mobile-delivery-evidence.md#evidence-files) and [readiness registers](mobile-delivery-evidence-readiness.md#review-files) govern each comparison. References across repositories use the same relative paths in the named product. A missing file or revision is an unresolved handoff.

## Review fingerprint

**Approved evidence readiness input** · `272eb4f95d09fd862aa9204117f7656d18011d6bd5647ee88d2d5103d9cd7c74`

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `04252fdb9fa1fc8e49c659df586254378bb9c595d6e8ee400a48f4ed83b5ecd0` |
| Approved on 2026-12-28 | `82c28b43f32987c5bd6ecc14945ec12b5796bb263a2b092ce36b9c768fdf2b73` |

Both guides and all 14 feature briefs record the approval. The 10 handoff CSV files and both blank transfer sheets remain byte-for-byte unchanged. All 2,357 handoff records retain open evidence and deferred execution.

Hash the 14 feature briefs in review order. Then for openPass followed by openWallet include the five handoff CSV files and blank transfer sheet in filename order, followed by the guide through the newline after File guide. Omit this fingerprint section and the catalogs.
