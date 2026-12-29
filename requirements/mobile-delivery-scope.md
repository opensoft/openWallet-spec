# openWallet mobile delivery scope

**Brett approved DS01–DS06 for all 14 features · Design and specification only · 2026-12-28**

[Feature order](#feature-order) · [Approved decisions](#approved-decisions) · [Review files](#review-files) · [Reference check](#reference-check) · [Approved handoff](mobile-delivery-handoff.md) · [Design catalog](mobile-design-catalog.md)

**Approved scope** · Start with reliable access to Personal and one login in openPass. Independently model wallet recovery and individual agent decisions in openWallet. Review sharing, portability and household succession in Next, with unresolved returns shown separately. No new delegated agents or broker sign-ins.

**Combined approval** · On 2026-12-28 Brett approved DS01–DS06 and the First, Next and Deferred selections for all 14 features. “Approved all. Keep it design and spec only.” This decision sets design priorities and client boundaries. It assigns no build, owner or delivery date and authorizes no implementation, testing or release. All unresolved dependencies remain open.

## Feature order

Start this product at [026 Wallet setup](../specs/026-mobile-wallet-workflows/delivery-scope.md). Follow the approved step order within each review. Rows for openWallet total **283 / 134 / 232** in First / Next / Defer order. See `opensoft/openPass-spec/requirements/mobile-delivery-scope.md` for the companion selections.

| Step | Feature | First | Next additions | Rows by group |
| --- | --- | --- | --- | --- |
| 01 | openPass 004 | Personal setup, lock and unlock | CSV setup branch | 99 / 12 / 6 |
| 02 | openPass 005 | Save, edit and fill logins | Notes and import field restrictions | 57 / 13 / 37 |
| 03 | openPass 006 | Search, shortcuts and trash | Collections, codes and version history | 27 / 65 / 12 |
| 04 | openPass 007 | — | Links, copies and direct vault roles | 0 / 150 / 5 |
| 05 | openPass 008 | — | Login CSV and manual protected backup | 0 / 57 / 57 |
| 06 | openPass 009 | Account, device and session review | Private sharing inbox | 141 / 11 / 25 |
| 07 | openPass 010 | Owner recovery and containment | — | 125 / 0 / 148 |
| 08 | openPass 011 | — | Household and succession | 0 / 26 / 112 |
| 09 | openPass 012 | Private alert limits only | Dashboard and owner-led login change | 7 / 98 / 216 |
| 10 | [026](../specs/026-mobile-wallet-workflows/delivery-scope.md) | Holder and recovery evidence | Disclosure, device move and link consent | 80 / 43 / 33 |
| 11 | [027](../specs/027-mobile-agent-management/delivery-scope.md) | Individual agent registration and limits | Individual stewardship transfer | 54 / 6 / 75 |
| 12 | [028](../specs/028-mobile-agent-protection/delivery-scope.md) | Containment and manual cutover | Risk and provider follow-up | 56 / 49 / 62 |
| 13 | [029](../specs/029-mobile-agent-oversight/delivery-scope.md) | Direct request and redacted audit | Manual review and incident detail | 93 / 36 / 62 |
| 14 | openPass 013 | Independent exit and stale status only | Conditional X01 passkey flow | 15 / 31 / 54 |

<a id="decisions"></a>

## Approved decisions

### DS01

**Use two bounded scopes.** First selects MVP behavior or a safe limit on an MVP surface. Next adds only the named follow-on branches. Keep the original tier throughout. Defer the remainder, including every Future row. There is no automatic promotion or waiver. A dash in the table means no added scope there.

| Group | Rows | MVP / Beta / Future | Behavior | Limit | Distinct cases touched |
| --- | --- | --- | --- | --- | --- |
| First | 754 | 754/0/0 | 673 | 81 | 303 |
| Next | 597 | 54/543/0 | 576 | 21 | 255 |
| Defer | 904 | 21/489/394 | 0 | 0 | 336 |

One row means one original preview and one acceptance case. Behavior selects the action only within the stated client and capability. Limit selects only a safeguard, refusal or safe return. It cannot prove the positive action. Defer selects neither. The combined 2,255 rows cover 778 cases, 621 previews and 574 destinations. First and Next together touch 527 distinct cases. The other 251 are wholly deferred. The case counts in the table overlap. For example, 31 cases span First and Next. A partly selected case still needs evidence for every included branch and a record of every exclusion.

### DS02

**Select each client explicitly.** Apply only the client columns marked Behavior or Limit. Out means excluded on that client. A row may cover multiple clients. Obtain separate evidence for each before claiming support. All counts below combine both products.

| Client column | First rows | Next rows | Review target |
| --- | --- | --- | --- |
| mobile_web | 423 | 458 | Shared mobile web vault and a verified browser form. Use explicit browser checks. |
| android_vault | 416 | 22 | Android vault interaction, phone proof and verified native return where named. Require matching build and device evidence. |
| android_autofill | 19 | 0 | Distinct Autofill application. Verify current package and signer on each native request. |
| wallet_reference | 283 | 134 | Fictional mobile interaction against the source-only Python and SQLite reference. No installed provider, distribution or transport claim. |

Keep Apple, other native platforms and unnamed mobile builds outside this approved scope. The service behind each selected surface still needs its own evidence. Retain the 76 separate browser paths and seven [Android build checks](mobile-delivery-readiness.md#e05). For 026–029 the 58 proposed reference tests cannot qualify an installed or native client.

### DS03

**Preserve standalone access and separate authority.** In First an owner can reach an empty vault through the P01.7 checklist and P01.16 summary. The explicit skip on the Beta import picker stays in Next. Keep P18.12 with its sharing flow. On P27.11 allow a safe exit without a deletion commitment. A private P30.4 alert cannot settle P21 incident work.

**Next exclusions** · Start with a supported browser login CSV and protected manual restore into a private copy. Preserve forbidden field checks. Exclude readable export, vendor archive readers, background backup and sync. Keep the household handoff on P38.11 and P38.12 while excluding P38-22 company coverage even there. Keep assisted recovery, emergency viewing, offline editing and travel out. No automatic password submission.

### DS04

**Select wallet behavior independently.** First uses a verified holder, separate recovery endpoints and a named individual agent. Distinguish a current direct grant from group membership. A prior chain can be used as a fictional refusal fixture. Actual child creation and delegation stay deferred. Keep policy publishing, automated scheduling and group changes out. A shared-limit race without the parent evidence cannot establish a successful child admission.

**Keep 013 last.** In First show unavailability and standalone exit only. Next includes X01 lookup and an optional ceremony subject to compatible versions, verified caller and separate consent. Retain the 60-second ceiling. Preserve passkeys in openWallet. Hold replacement, removal and every X02 row. No broker dispatch. Keep all [linked obligations](mobile-delivery-readiness.md#e06) open.

### DS05

**Reconcile reduced scope against the full order.** Review the retained behavior in each feature before moving to the next one. At Next repeat the dependency order, including affected First results. The full plan still governs. An omitted task leaves its dependent work on hold. Compare omitted inputs with the nearest retained tasks, record an accepted narrower alternative or keep the action on hold. A narrower alternative still needs a future explicit decision.

| Combined review | First | Through Next |
| --- | --- | --- |
| Task references including support and close | 161 | 250 |
| Tasks missing an approved predecessor or partner | 30 | 17 |
| Changed file comparisons | 13 | 8 |
| Tasks with either outstanding comparison | 32 | 17 |
| Dependency examples with both complete route sets in scope | 4 | 15 |

For example, First covers setup progress in 004/T013 while T012 concerns later import work. Compare the no-file path and keep the import receipt outstanding. At 006/T009 compare the server path against 005/T011 in First because checkout integration at 005/T020 is outside scope. Recheck the accepted earlier revision before any edit. No changed comparison moves a pin.

### DS06

**Keep every joint result open.** For 34 dependency pairs, Paired means both original examples have all source rows selected for behavior. Partial means a selected behavior has a gap. Limit means at least one side has safeguards only. Absent means an entire example is outside that scope. The least complete side controls. Entry checks remain separate. For 47 reused routes compare source and destination. For the four additional checks examine the receiving cases on the same surface. None of these labels reports execution.

| Original example coverage | Paired | Partial | Limit | Absent |
| --- | --- | --- | --- | --- |
| Dependencies in First | 4 | 5 | 2 | 23 |
| Dependencies through Next | 15 | 4 | 4 | 11 |
| Returns in First | 20 | 3 | 5 | 23 |
| Returns through Next | 31 | 5 | 3 | 12 |

For example, the household invitation in 011 does not depend on a new company group. Its original 007 → 011 group comparison stays open. The review of household membership cannot discharge that check.

The [approved handoff](mobile-delivery-handoff.md#review-fingerprint) and its two blank decision templates remain intact. Use one separate record per client and proposed revision only at an authorized review. Keep owner assignment, compatible build, exclusions, actual permission, product and security decisions and observed results open. All 302 implementation tasks and 43 mobile OpenSpec items remain open, including 004 item 2.4. No product testing, physical acceptance, pilot, publication or release. Preserve the QA vault, draft store listing and closed pilot.

## Review files

1. Filter [selection.csv](mobile-delivery-scope/selection.csv) on case feature, story, client and proposal. Join `row_id` to the original [handoff rows](mobile-delivery-handoff/scope.csv) for visual references and contracts. The original `proposal` column now records the approved design group. The handoff rows remain unchanged and execution stays deferred.

2. Use [cases.csv](mobile-delivery-scope/cases.csv) for one row per owned scenario. Read split actions separately. The example in a feature record does not establish the entire story outcome.

3. Check [tasks.csv](mobile-delivery-scope/tasks.csv) against the [approved work order](mobile-delivery-planning/work-order.csv). Rule tasks follow their actual rows. View, flow and record tasks are supporting review references for selected stories. Setup, foundation and final checks apply at feature level. Next additions can repeat First tasks. The cumulative comparisons retain upstream references even where the selected scope narrows the work.

4. Read [dependencies.csv](mobile-delivery-scope/dependencies.csv) by receiver and [returns.csv](mobile-delivery-scope/returns.csv) by source. Recheck every selected client separately. The 71 file comparisons are in openPass. No openWallet source path is shared between these four features.

## Reference check

Local comparison only. The two cached assembly references and all four code and spec gitlinks, pin files and recomputed tree digests agree with the [approved baseline](mobile-delivery-baseline.md#reference-revisions). No remote refresh or delivery revision selection was performed.

| Product | Cached assembly | Code pin | Spec pin |
| --- | --- | --- | --- |
| openPass | `dcdc63b7db1e` | `c3ac81fc7463` | `448bee7ec0ac` |
| openWallet | `8be8a2a6af12` | `6fb72ed4c820` | `878293fb3ed8` |

Separate openPass incident branches were compared with the last readiness notes. At `3abb8290f82ae898ad3f72dea993812e0cd7ee49`, the only newly changed planned path since `7250174` is `src/human-vault/web/shared-page.mjs`. Compare 007/T017 and T021 before 011/T009. At `70b408effa7b9ed1c7df43ce4611c875030625c5` the spec difference since `154ca32` concerns the separate incident task record. No hosted result was verified or imported. Keep both branches outside this candidate and recheck any moving reference before use.

## Review fingerprint

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `b85a7f1d3ccf9f1ea3b1624a3e524030b5455249dc39e79b8e9484f333114c03` |
| Approved on 2026-12-28 | `76d17d28f5db534c8c84712a02410f9561317b33b8e41fc3b9ee86b21c47c842` |

The second revision records Brett’s decision in both guides and all 14 feature records. All 11 CSV files, including the 2,255 scope selections, remain byte-for-byte unchanged. The 30 tasks with missing inputs in First and 17 through Next still require reconciliation.

Hash the 14 feature scope records in delivery order. Then for openPass followed by openWallet include each scope CSV in filename order and its guide through the newline after Reference check. Omit this fingerprint section.
