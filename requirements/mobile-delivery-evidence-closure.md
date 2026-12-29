# openWallet mobile delivery evidence closure

**Brett approved CL01–CL06 for all 14 features · Design and specification only · 2026-12-29**

[Approved decisions](#approved-decisions) · [Feature order](#feature-order) · [Local registers](#local-registers) · [Approved reconciliation](mobile-delivery-evidence-reconciliation.md#approved-decisions) · [Catalog](mobile-design-catalog.md)

**Combined approval** · On 2026-12-29 Brett approved CL01–CL06, all 14 closure briefs and all six supporting registers for First and cumulative Next. “Approved all. Keep it design and spec only.” This completes the design review of the written evidence specification. All product findings remain open. Reviewer assignment, candidate selection, collection, transfer, implementation, testing and release remain on hold.

## Feature order

The table covers both products in dependency order. Read the other product’s briefs from `opensoft/openPass-spec/requirements/mobile-delivery-evidence-closure.md` at the same combined fingerprint. Through Next includes First. Counts refer to planned observations. The last column counts distinct local plan IDs cited at a later step, in First and Through Next respectively.

| Step | Product and feature | First | Through Next | Close task | IDs needed later |
| --- | --- | --- | --- | --- | --- |
| 01 | openPass 004 · Sign in and open Personal | 181 | 193 | `004/T022` | 67 / 68 |
| 02 | openPass 005 · Save and use private items | 96 | 109 | `005/T021` | 31 / 33 |
| 03 | openPass 006 · Find, organize and recover items | 27 | 92 | `006/T021` | 0 / 8 |
| 04 | openPass 007 · Share a login or a vault | 0 | 150 | `007/T021` | 0 / 0 |
| 05 | openPass 008 · Move and back up Personal | 0 | 57 | `008/T021` | 0 / 7 |
| 06 | openPass 009 · Manage an account and its sessions | 266 | 277 | `009/T021` | 35 / 38 |
| 07 | openPass 010 · Recover access and limit device exposure | 245 | 245 | `010/T022` | 4 / 4 |
| 08 | openPass 011 · Manage membership, succession and recovery | 0 | 26 | `011/T025` | 0 / 0 |
| 09 | openPass 012 · Review and fix security findings | 14 | 112 | `012/T024` | 0 / 0 |
| 10 | openWallet [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/delivery-evidence-closure.md) | 80 | 123 | `026/T021` | 6 / 13 |
| 11 | openWallet [027 · Register agents and delegate work](../specs/027-mobile-agent-management/delivery-evidence-closure.md) | 54 | 60 | `027/T021` | 15 / 15 |
| 12 | openWallet [028 · Protect and contain agents](../specs/028-mobile-agent-protection/delivery-evidence-closure.md) | 56 | 105 | `028/T020` | 11 / 13 |
| 13 | openWallet [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/delivery-evidence-closure.md) | 93 | 129 | `029/T020` | 5 / 5 |
| 14 | openPass 013 · Connect passkey and agent sign-ins | 29 | 77 | `013/T022` | 0 / 0 |
|  | **Total** | 1,141 | 1,755 | 14 | 174 / 204 |

<a id="decisions"></a>

## Approved decisions

### CL01

**Close the written specification only.** The approved [plan](mobile-delivery-evidence.md), [readiness review](mobile-delivery-evidence-readiness.md), [handoff](mobile-delivery-evidence-handoff.md) and [reconciliation](mobile-delivery-evidence-reconciliation.md) identify the expected work. This review sets the limits of each future finding and how a change would affect it. Every planned observation remains unobserved.

| Future question | Minimum basis for a decision |
| --- | --- |
| Is the inventory accounted for? | Match the expected and supplied plan IDs both ways within the scope. List missing, duplicate and unexpected records, excluded work and unresolved effects. An accounted gap is still a gap. |
| Which local finding can stand? | Identify the exact product, feature, source route, client, candidate, build, subject, policy and authority. Require attributable evidence for every applicable condition within the stated limit. Separate each effect. |
| Can a joint finding stand? | Match all required sides, versions and decisions. Resolve contradictions with the authority for the effect. A valid local finding can stand while a joint conclusion stays open. |
| Who can accept delivery? | Delivery authority and scope require a separate decision. The feature close task, a handoff receipt and this design approval cannot supply that decision. |

### CL02

**Limit each finding to its selected routes.** Match the [source selection](mobile-delivery-scope/selection.csv) by row and client. Use the full plan ID to match the [target](mobile-delivery-evidence-readiness/targets.csv). The 18 First packets cover 1,141 plans. The 21 cumulative packets add 614 plans. Keep 904 deferred route and scenario combinations outside both scopes.

| Scenario limit | First | Through Next | What could be supported |
| --- | --- | --- | --- |
| Outside | 475 | 251 | No selected observation. |
| Guard only | 39 | 40 | Only the refusal, safe exit or privacy safeguard and its required absence of side effects. |
| Selected branches | 58 | 69 | At least one behavior route is missing. Name the covered branches individually. |
| Split clients | 6 | 6 | All routes appear across clients. No client covers them alone. |
| Conditional X01 | 0 | 9 | Withhold positive sign-in until the independent conditions in CL04 are met. |
| Restore hold | 0 | 1 | Withhold full restore and `N-D005-006@WEB` until the required refusal is established. |
| All routes on one or more clients | 200 | 402 | At least one client has every behavior route planned. Each client still needs its own results and all applicable conditions. |
| **Total** | **778** | **778** | **No product results** |

Apply explicit holds even when `all_behavior_routes_on` lists a client. For P06-01, P06-03, P06-06, P06-07, P06-08 and P06-12 keep browser P06.1 and Android Autofill P06.2 separate. For P15-06 require the P08-13 restriction under current policy without disclosure, write or history change. P08-13 remains deferred as a separate operation. P08-12 import cannot substitute.

First excludes 007, 008 and 011. Only safeguards enter for 012 and 013. Through Next keeps the 012 Vault packet limited to safeguards. For 013 it retains 29 safeguards and adds 48 conditional X01 plans.

### CL03

**Preserve the status of each effect.** Use [EP06](mobile-delivery-evidence.md#ep06) only after authorization. An unrun plan has no disposition. Pass requires all applicable conditions for the stated claim. Fail records a contradiction. Blocked names a missing prerequisite. Skipped preserves the authorized omission and reason. Unknown preserves an uncertain outcome for reconciliation against the original operation. Keep each gap in the expected set and never average clients or attempts.

For example, in 028 a confirmed wallet suspension can stand while provider termination remains unknown. Preserve containment. Look up the original operation through the authorized provider before considering a retry. A transfer or a replacement credential cannot clear the old exposure.

At the approved revisions all 215 planned test paths were absent. Keep the six [packet restrictions](mobile-delivery-evidence-reconciliation/packets.csv) and require applicable build references for the 208 cumulative Vault targets without named build checks. A reference model cannot establish installed, physical or provider behavior.

### CL04

**Follow every later use before making a combined claim.** In First, 174 IDs appear in 78 later comparison rows. Through Next the figures are 204 and 87. Of those IDs, 54 and 59 respectively reach multiple later steps. The final use of 61 and 63 respectively falls at 013. Review the original limit at each later step. A reference gives no authority to repeat an action.

For example, `004-US2-M09-04-P02.5@WEB` appears as a receiver for `F-RP19.7@WEB` at step 04 and `F-RP33.5@WEB` at step 07. Keep both references even though 007 is outside First. The first reference cannot qualify sharing.

Across the 276 [comparison rows](mobile-delivery-evidence-handoff/comparisons.csv) in both products and scopes, 99 specify joint checks. Keep 42 limited to branches. Three have additional holds, covering `N-D004-013` on WEB and VAULT and `N-D005-006` on WEB. The other 54 still require independent evidence. Keep empty, guarded, excluded and unmatched sides visible.

Review all 28 cross-product rows at openPass 013. Keep openPass standalone and passkeys in openWallet. Require the original verified caller and account, compatible versions, released fixtures, separate consent and a lookup valid for at most 60 seconds. Verify the platform result independently. Stale status cannot prove absence. Replacement, removal, X02, child creation and broker dispatch remain deferred.

### CL05

**Reopen the affected findings when their basis changes.** Following `compare_after` in the [task order](mobile-delivery-dependencies/order.csv) leads to one final check, `013/T022`. Its predecessors plus that check account for all 161 selected tasks in First and 250 through Next. First has 11 active feature close tasks. Through Next retains five, repeats 005, 009 and 012 with returned inputs, reassesses 010, 027 and 013, and adds 007, 008 and 011.

1. Identify the changed input, build, authority, policy, caller, shared file or delayed receipt. Preserve the original finding and its scope. Suspend reliance on the disputed effect.
2. Trace the affected plans, [214 review IDs](mobile-delivery-evidence-reconciliation/rechecks.csv), [indirect effects](mobile-delivery-evidence-handoff/impact.csv) and later comparisons. Use `dependent_close_steps` to find possible downstream effects. Check which comparisons actually used the changed input before deciding what to repeat.
3. Check applicability for all 1,141 carried plans before reuse. Record why each unchanged finding still applies. For an affected finding require current evidence from the proper authority, reconcile the earlier result and revisit each relying decision. Never erase history or replay a confirmed action.

### CL06

**Keep obligations visible at the stopping point.** All 302 Spec Kit tasks remain unchecked. The [open gates](mobile-delivery-evidence-readiness/gates.csv) cover 43 mobile items and 15 separate X01 items across both products. Keep 004 item 2.4 for an authorized handoff and 2.5 for final release testing. No operational gate closes here.

If separately authorized, use copies of the existing [decision](mobile-delivery-handoff/record.md), [observation](mobile-delivery-evidence/observation.md) and [transfer](mobile-delivery-evidence-handoff/transfer.md) forms. For each unresolved effect retain the scope, plan ID, operation alias, distinct attempt, redacted reference, confirmed portion, missing proof, responsible authority and next permitted status check. Use fictional inputs. Keep secrets, private content and raw replies out of these records. Leave the shared forms blank.

The design review checks the approved inputs, route membership, task order and comparison links. It supplies no product or physical test evidence. Preserve the QA vault, draft store listing and closed pilot. Stop here pending separate authorization for any operational work.

## Local registers

These counts cover openWallet only. Each file uses its header as line 1. WEB means mobile web, VAULT means Android Vault, FILL means Android Autofill and REF means the openWallet reference.

- [Cases](mobile-delivery-evidence-closure/cases.csv) · 170 scenarios. Follow `reconciliation_line` into [case reconciliation](mobile-delivery-evidence-reconciliation/cases.csv) for the full source and companion limits.
- [Checkpoints](mobile-delivery-evidence-closure/checkpoints.csv) · 8 feature and scope pairs. Read `check_line` in [checks](mobile-delivery-evidence/checks.csv). An empty close task means the feature is outside that scope.
- [Later reviews](mobile-delivery-evidence-closure/later-reviews.csv) · 83 plan and scope pairs. Follow `lookup_line` in the [local lookup](mobile-delivery-evidence-handoff/lookup.csv) and `receiving_registers` in the named product’s [comparisons](mobile-delivery-evidence-handoff/comparisons.csv). The link opens the local file. Use the other product’s file for its rows.

## Review fingerprint

**Approved evidence reconciliation input** · `1f4ed619524164e7edf6a1c54b9b20183367bc5072735a0210b3ee65cdfb1649`

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `cc6be9fa9cb74955493aabb8c3aae22d747bc89b1e61990a28dd318d4c2bea8c` |
| Approved on 2026-12-29 | `54700ee08d4636bdfc8db4bd4b474e94cf6ca160844c2e4379b1130c1e1ece18` |

Both guides and all 14 feature briefs record the approval. The six closure CSV files remain byte-for-byte unchanged. All 1,184 records retain open evidence and deferred execution.

Hash the 14 closure briefs in review order. Then for openPass followed by openWallet include the three closure CSV files in filename order, followed by the guide through the newline after Local registers. Omit this fingerprint section and the catalogs.
