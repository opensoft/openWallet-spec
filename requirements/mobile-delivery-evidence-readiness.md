# openWallet mobile delivery evidence readiness

**Brett approved ER01–ER06 for all 14 features · Design and specification only · 2026-12-28**

[Approved decisions](#approved-decisions) · [Feature order](#feature-order) · [Review files](#review-files) · [Approved evidence plan](mobile-delivery-evidence.md#approved-decisions) · [Catalog](mobile-design-catalog.md)

**Readiness finding** · All 14 written plans link to the approved scope. Evidence collection remains on hold for every feature. No delivery candidate, named owner, authorized environment or product result is recorded. The 215 planned test paths are absent from the compared code pins. One selected restore case also refers to a deferred restriction.

**Combined approval** · On 2026-12-28 Brett approved ER01–ER06 and all 14 delivery evidence readiness assessments for First and cumulative Next. “Approved all. Keep it design and spec only.” All exclusions and evidence requirements remain in force. This approval covers the written assessments only. Evidence collection, implementation, product testing and release remain on hold.

<a id="decisions"></a>

## Approved decisions

### ER01

**Separate a traceable plan from permission to collect.** Keep the [decision record](mobile-delivery-handoff/record.md) and [observation worksheet](mobile-delivery-evidence/observation.md) blank. At a later authorized review use one decision per feature, client build and scope, then a separate observation per attempt. No status in this review substitutes for an actual disposition.

| When | Evidence required before credit | If missing |
| --- | --- | --- |
| Scope review | Exact product, case, client, tier, applicable conditions, exclusions and accountable reviewer | Hold the disputed claim. Preserve the selected scope. |
| Before implementation | Named owner and candidate, assembly, gitlinks, pin digests, spec and code revisions, accepted differences and separate product and security decisions | Keep implementation closed. |
| Before collection | Separate authorization, permitted environment, fictional fixtures, available checks, verified client, authoritative observer and approved redaction location | Do not collect. Keep the written requirement open. |
| Before a support claim | Authorized observations on the actual client and service, required device or provider results, reconciled effects and earlier comparisons | State the narrower supported outcome or retain uncertainty. |
| Before release | Applicable final qualification and independent decisions for pilot, publication and release | Keep the pilot closed and listing in draft. |

Preserve timing for the 43 open mobile items. In particular, 004 item 2.4 remains a handoff check and 2.5 is for final release testing. Keep the 15 linked X01 obligations separate and confirm applicability individually. Their presence cannot expand the selected mobile scope.

### ER02

**Use the exact route and client to bound every claim.** First covers 1,141 observation targets. Through Next adds 614 and revisits the original targets. Keep 904 deferred route and case combinations outside both reviews. The 2,896 target rows in this assessment describe two scopes over 1,755 IDs. They do not count executions.

| Exclusive classification | First | Through Next | Required interpretation |
| --- | --- | --- | --- |
| Behavior | 695 | 1,200 | All original rows of this case are selected for behavior on the client. Still check the conditions inside each row. |
| Isolate branches | 322 | 362 | Name the other routes, client exclusions and safeguards. Give credit only to the selected branch. |
| Guard only | 124 | 145 | Require the refusal or safe return and confirmation that the prohibited effect did not occur. |
| X01 conditional | 0 | 48 | Keep positive sign-in claims on hold even where the route and client match. |

Evaluate Guard first, then X01, then the other two categories. For example, P06-03 spans web and Autofill. Its browser observation cannot qualify P06.2. A full case name or a shared screen is insufficient.

**Restore restriction** · P15-06 in 006 references P08-13 in 005. P08-13 stays deferred. For `006-US3-P15-06-P15.3@WEB` require an independent comparison of current field policy with an older revision using categories only. Require a safe refusal with zero exposure, zero writes and unchanged history. Withhold full restore credit and the associated N-D005-006 result while that evidence is missing. P08-12 concerns import and cannot supply this proof. If the required check would involve a separate deferred card action, seek a new scope decision before that action.

The scan found eight explicit references between numbered cases in the approved trigger and outcome text. Three originate in selected cases. The two other selected references have same-client targets. P07-07 must preserve clipboard ownership under P04-05. A lost kit submission in P31-09 must use P31-10. Named references supplement the dependency map and cannot replace a review of implied conditions.

### ER03

**Reconcile the actual collection list before relying on a planned selector.** The comparison used the planned names and the exact pinned trees. It did not invoke a product runner. The full selectors match all 215 proposed paths by name. The default browser coverage limitation in [E05](mobile-delivery-readiness.md#e05) still applies.

| Path treatment | First | Through Next |
| --- | --- | --- |
| Single selected task | 87 | 139 |
| Several selected tasks, separate attribution | 24 | 40 |
| Selected and excluded tasks share a path | 6 | 5 |
| Exclude entire path from an active feature’s closing selector | 49 | 31 |
| Entire feature outside this review | 49 | 0 |

The top three rows cover 117 selected paths in First and 184 through Next. Require an assertion-to-task list for mixed files. There are 217 affected targets in First and 91 through Next. For example, 005/T016 in Next covers the import restriction while T018 and T019 remain excluded in that same rules file. If the approved subset cannot be isolated, hold that check. Do not execute a broad selector to resolve uncertainty. Preserve the full approved task order.

### ER04

**Bind every target to its own client and evidence source.** A planned build reference establishes a location to inspect. All physical results remain open. No build, device, transport, package or provider is qualified by this review.

| Evidence needed | First | Through Next |
| --- | --- | --- |
| Browser, origin when applicable, rendered interaction and independent service result | 423 | 881 |
| Android Vault with a named build check in the task chain | 224 | 230 |
| Android Vault requiring a separate build reference | 192 | 208 |
| Android Autofill with its own build and caller verification | 19 | 19 |
| Wallet Python and SQLite reference only | 283 | 417 |

Use the correct package, signer, build identity and device behavior for Vault and Autofill. Match existing applicable evidence before requesting any new build. One verified build may support several of the 208 observations. For the reference client keep Python collection and isolated state distinct from installation, UI, transport and provider claims. For rendered flows require accessible names, status, focus, dismissals and return order under the applicable layout, theme and assistive settings. Use the [approved presentation guidance](mobile-delivery-handoff.md#presentation).

### ER05

**Reopen affected comparisons without losing history.** Retain 49 approved direct decisions and 23 repeated comparisons where inputs return. Keep all 71 shared-file transitions in both reviews. File order cannot confer authority. Confirm the actual last contributor and compare both results after the receiving change. A missing input, changed subject, stale authority or unverified revision leaves the dependent effect open.

All 1,141 carried targets have at least one direct or inherited decision whose terms differ between scopes when their full task chain, including close, is considered. Recheck applicability before relying on an earlier result. This does not require 1,141 new executions. Document unchanged evidence and its permitted scope separately from anything requiring a fresh observation.

| Revisit flag | Carried targets | What to compare |
| --- | --- | --- |
| Dependencies | 1,141 | Decision inputs, treatment, path, required record or retained hold changed |
| Order | 763 | Direct predecessors, partner rule or presence of a direct decision changed |
| Repeat | 734 | A task in the chain regains an original input or file order |
| File | 529 | A retained file contributor, receiver or path changes |
| Path | 199 | Selected versus excluded task mix changes the treatment of a test file |
| Joint | 113 | The linked comparison type, role or hold changes |
| Case | 70 | Another row on this client enters scope for the same case |

Flags overlap. Initial marks first entry into a scope. Revisit flags describe changes to written requirements. Always check the actual candidate for additional changes.

Reconcile 34 dependencies and 51 return checks separately in each scope. Splitting them by participating client and retaining fully excluded reviews gives 276 rows. Of 99 rows with all sides selected for comparison, two through Next still withhold positive X01 under N-D004-013 and one carries the P15-06 restriction. These three are explicit additional holds. No other comparison is presumed satisfied. Keep the 005 → 012 and 005 → 013 client boundaries separate.

### ER06

**Reject incomplete or unsafe records.** Compare one fictional operation across attempts. Give each attempt its own alias and tie a retry to the original decision. Require the actual starting permission and revision, exact action, interruption point, safe client response, independent service result, effective time, effect count and preserved unrelated state. A screen alone cannot prove a refusal. An absent reply cannot establish zero effects.

| Future record defect | Required treatment |
| --- | --- |
| Missing permission, build, version, recipient or compatible contract | Keep the affected claim on hold. Identify the missing proof and proposed reviewer. |
| Changed or late caller, expired scope or superseded revision | Retire stale results, preserve confirmed changes and obtain a new authorized comparison. |
| Uncertain effect after submission | Keep the result unknown. Identify the original service and next permitted status lookup. Never repeat a write, debit, dispatch or delivery to obtain certainty. |
| Evidence contains personal information, secrets, key material, raw responses or protected labels | Do not attach it. Require a safe redacted reference with access and retention decisions. |
| One side succeeds while another is unresolved | Preserve separate outcomes. Never infer a provider result, global recovery or joint success. |

Keep uncollected work open. Only a future authorized record can report pass, fail, blocked, skipped or unknown under [EP06](mobile-delivery-evidence.md#ep06). Keep openPass standalone and passkeys in openWallet. A compatible lookup must expire within 60 seconds and cannot substitute for distinct consent or the original caller. X02, new child delegation and broker dispatch remain deferred. Preserve the QA vault and all release holds.

## Feature order

Read First in this order, then repeat for cumulative Next. Each feature record shows an example of insufficient evidence, the required comparison and its exclusions. The companion guide is `opensoft/openPass-spec/requirements/mobile-delivery-evidence-readiness.md`.

| Step | Feature | First | Through Next | Vault build references needed | Review example |
| --- | --- | --- | --- | --- | --- |
| 01 | openPass 004 · Sign in and open Personal | 181 | 193 | 0 | M05-04 |
| 02 | openPass 005 · Save and use private items | 96 | 109 | 29 | P06-03 |
| 03 | openPass 006 · Find, organize and recover items | 27 | 92 | 0 | P15-06 |
| 04 | openPass 007 · Share a login or a vault | 0 | 150 | 0 | P20-13 |
| 05 | openPass 008 · Move and back up Personal | 0 | 57 | 0 | P36-08 |
| 06 | openPass 009 · Manage an account and its sessions | 266 | 277 | 141 | P27-24 |
| 07 | openPass 010 · Recover access and limit device exposure | 245 | 245 | 0 | P33-10 |
| 08 | openPass 011 · Manage membership, succession and recovery | 0 | 26 | 0 | P38-16 |
| 09 | openPass 012 · Review and fix security findings | 14 | 112 | 7 | P22-26 |
| 10 | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/delivery-evidence-readiness.md) | 80 | 123 | 0 | W02-11 |
| 11 | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/delivery-evidence-readiness.md) | 54 | 60 | 0 | W04-13 |
| 12 | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/delivery-evidence-readiness.md) | 56 | 105 | 0 | W10-11 |
| 13 | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/delivery-evidence-readiness.md) | 93 | 129 | 0 | W12-13 |
| 14 | openPass 013 · Connect passkey and agent sign-ins | 29 | 77 | 31 | X01-14 |

## Review files

| File | Local rows | Read with the approved plan |
| --- | --- | --- |
| [targets.csv](mobile-delivery-evidence-readiness/targets.csv) | 700 | Match scope and plan ID. Follow the task chain, other rows in the same case, decisions, incident overlap and required revisits. |
| [paths.csv](mobile-delivery-evidence-readiness/paths.csv) | 116 | Filter by scope and exact test path. Split selected and omitted tasks before considering the closing selector. |
| [rechecks.csv](mobile-delivery-evidence-readiness/rechecks.csv) | 16 | Join by review ID. Compare named inputs, the receiving task and downstream observations. Overlapping counts cannot be added. |
| [links.csv](mobile-delivery-evidence-readiness/links.csv) | 38 | Join by review ID and client. Look up the actual source, entry and receiver IDs in the original joint table. |
| [gates.csv](mobile-delivery-evidence-readiness/gates.csv) | 26 | Follow the source item and proposed reviewer role. The role is unassigned. Check timing before treating an obligation as a prerequisite. |

Use [the original evidence files](mobile-delivery-evidence.md#evidence-files) for authoritative criteria, selectors and evidence boundaries. Match the scope plus plan ID, exact path, review ID or source item as applicable. A joint record can refer to a target in the other product. Resolve that ID at its owning product.

## Reference check

Both cached assembly references and their four gitlinks, pin commitments and recomputed tree digests agree with the [approved baseline](mobile-delivery-baseline.md#reference-revisions). The comparison covered all 502 planned paths by name and any pinned blob. The wallet code comparison used the existing local openWallet-code repository containing the pinned object. No remote refresh, new checkout, pin change or delivery selection.

The independent incident code comparison from `1a7f8c79f97a` to `1f58cadb0583` covers 3 paths. Its planned overlap is `src/human-vault/server.ts`. If included, revisit the selected contributors starting at 004/T014. The independent spec comparison from `e75ba900d68a` to `e75ba900d68a` covers 0 paths. Retain the existing shared-page comparison and [B04](mobile-delivery-baseline.md#b04). No outside evidence was imported. Recheck the candidate before relying on any moving reference.

## Review fingerprint

**Approved evidence plan input** · `da638ca98f1dce030e98628e989519f917f6f5b6acd9c6960944e70f8d2b9b5b`

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `e7a884d588e39bd80dc19989b22b310178beba63a28491e0fc94dc4d8c3fac5e` |
| Approved on 2026-12-28 | `272eb4f95d09fd862aa9204117f7656d18011d6bd5647ee88d2d5103d9cd7c74` |

Both guides and all 14 feature assessments record the approval. The 10 readiness CSV files remain byte-for-byte unchanged. All 3,874 readiness records retain open evidence and deferred execution.

Hash the 14 feature readiness assessments in review order. Then for openPass followed by openWallet include the five readiness CSV files in filename order, followed by the guide through the newline after Reference check. Omit this fingerprint section and the catalogs.
