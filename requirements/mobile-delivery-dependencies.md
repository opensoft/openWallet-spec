# openWallet mobile delivery dependencies

**Brett approved DR01–DR06 for all 14 features · Design and specification only · 2026-12-28**

[Approved decisions](#approved-decisions) · [Review order](#review-order) · [Review files](#review-files) · [Approved scope](mobile-delivery-scope.md#approved-decisions) · [Design catalog](mobile-design-catalog.md)

**Approved approach** · Keep the approved scope and full task order. Use narrower comparisons for independent behavior. Where identity, permission, compatibility or the original result cannot be established, hold the dependent action. Never use a nearby task as evidence for an omitted one.

**Combined approval** · On 2026-12-28 Brett approved DR01–DR06, all 49 comparisons across 40 tasks and the retained holds for all 14 features. “Approved all. Keep it design and spec only.” This decision covers the written design and specifications only. It grants no authority to implement, test or release. All 302 implementation tasks, 43 mobile OpenSpec items and joint evidence remain open.

<a id="decisions"></a>

## Approved decisions

### DR01

**Keep First and cumulative Next separate.** Revisit all 14 features in the same order for each review. The 754 First selections, 597 additions and 904 deferred rows stay unchanged. Through Next includes the First safeguards. No Future behavior enters either review. A selected task can contain excluded branches.

| Measure | First | Through Next |
| --- | --- | --- |
| Referenced tasks out of 302 | 161 | 250 |
| Tasks missing inputs | 30 | 17 |
| Missing references, including absent partners | 33 | 18 |
| Tasks affected only by file order | 2 | 0 |
| Direct decisions | 32 | 17 |
| Other tasks downstream of a decision in the task order | 102 | 159 |
| Changed file comparisons | 13 | 8 |
| Complete task pairs / lone members | 18 / 4 | 36 / 1 |

There are **49 comparisons across 40 different tasks**. Of the 32 First comparisons, 23 regain their original inputs or file order and must be repeated. Nine still need an explicit comparison. Eight more arise in Next. A returned reference can still carry a limit. For example, 005/T020 returns for the P08-12 restriction alone. Checkout stays out.

### DR02

**Choose a narrower check or retain the hold for each direct comparison.** Review the named input, alternative and exclusion together. If the comparison is rejected, missing or stale, hold the affected branch and every dependent effect until the original requirement is met or a revised comparison is approved.

| Approved treatment | First | Through Next | Meaning |
| --- | --- | --- | --- |
| Narrow | 24 | 15 | Compare only the named retained behavior against its own prerequisites. |
| Guard | 6 | 1 | Review only refusal, privacy, cancellation or a safe return. |
| Compare | 2 | 0 | Repeat the earlier file check at a different receiving point. No new behavior. |
| Hold | 0 | 1 | Model the interruption. Withhold positive X01 pending independent provider and caller evidence. |

Follow the approved predecessors. At an omitted predecessor, trace each earlier path back to its first retained task. Include the latest retained contributor to every shared file. In the feature tables, “Compare after” shows the nearest of these references, omitting ones already required through another listed task. The full comparison remains in the order table. Ordering does not establish authority.

Review a lone member sequentially. In First these are 006/T006, 006/T018, 026/T018 and 028/T006. Through Next only 008/T013 is alone. Retain both inputs to each complete pair and require both results before the next common dependent. Never infer completion from a missing peer. Preserve setup, foundation and final regression obligations even for a single selected story.

### DR03

**Serialize shared files and repeat earlier checks.** Compare all 71 full-plan transitions in each scope. First retains 23 unchanged and 13 changed transitions, leaving 35 outside. Through Next retains 55 unchanged and eight changed, leaving eight outside. A change can move the contributor, receiver or both. Require the exact accepted revision and repeat both checks after any later edit. A support or limit task may have no actual edit. In that case trace back to the last evidenced contributor and reopen the comparison. Never infer an accepted revision from a proposed path.

For example, compare 005/T011 with 006/T009 on `server.ts` in First. Through Next the order again names 005/T020. Repeat the login check because the newly included restriction cannot establish the endpoint behavior. On `store.ts` compare 005/T010 in First and 005/T014 through Next before 006/T002. Neither substitutes for omitted address handling at 005/T018.

### DR04

**Separate route coverage, client coverage and evidence.** Keep the original producer, entry example and joint example. A change to any side reopens its comparisons. Check the current subject, original operation, revision, authority, caller and result on each applicable client. Require the entry refusal independently from the joint outcome.

| Original coverage | Paired | Partial | Limit | Absent | All example rows on at least one common client |
| --- | --- | --- | --- | --- | --- |
| Dependencies in First | 4 | 5 | 2 | 23 | 4 |
| Dependencies through Next | 15 | 4 | 4 | 11 | 13 |
| Returns in First | 20 | 3 | 5 | 23 | 20 |
| Returns through Next | 31 | 5 | 3 | 12 | 31 |

Two paired Next examples need split evidence.

- **005 → 012** · The web subset of P06-03 uses P06.1, P06.3 and P06.4. P06.2 belongs to Android Autofill. Compare the browser change with P21-04 and P22-04. Preserve the separate native invalidation check.
- **005 → 013** · P06-05 belongs to Android Autofill. X01-07 and X01-14 use browser and Android Vault returns. No single client covers both sides. Require separate caller checks, including origin for web and current package and signer for the app. Never deliver a fallback password after caller drift.

A paired example permits comparison only. For Partial, isolate selected rows. For Limit, keep the refusal or safe return. For Absent, withhold the joint effect. Never transfer a result between clients. Keep Android evidence separate from browser checks and the wallet reference separate from any installed provider.

### DR05

**Recheck all 47 reused routes and four additional acceptance surfaces.** Keep both tiers, including the ten tier changes. Revisit eleven later destinations and the four same-surface checks at their receiving feature. They add no new prerequisites to the forward task order. Treat a simulated return as provisional. Match the original operation after interruption, discard stale results and preserve an unknown outcome without a duplicate write.

P02.11 is one 004 preview with one 005-owned case. Recheck P04-03 against P04.1 without inventing a second case. For P30.1, P30.4 and P30.11 compare the 009 entry rows with the 012 incident rows. A read or dismissal cannot confirm mitigation. A household transfer cannot satisfy company coverage, account closure, assisted recovery or emergency access.

### DR06

**Keep 013 last and preserve separate authority.** Require all seven incoming comparisons. First covers only stale status, unavailability and standalone exit. Through Next, model the X01 flow with passkeys in openWallet. Require a current connection, compatible lookup and provider versions, matching fixtures, verified original caller, separate consent and an expiry of at most 60 seconds. Keep wallet lookup 3.1, openPass consumer 1.1 and the 13 provider actions open. An unsupported lookup establishes no absence. Keep replacement, removal and every X02 operation deferred. No new child delegation, broker dispatch or repeated debit.

No delivery owner, build, checkout, implementation, product or physical test, release or publication is selected. Preserve the QA vault, draft store listing and closed pilot. Use fictional inputs only. Leave the [handoff record](mobile-delivery-handoff/record.md) blank.

## Review order

F means First and N means Through Next. Both columns use cumulative totals for the named review. Follow the links for this product. The companion records are under `opensoft/openPass-spec/requirements/mobile-delivery-dependencies.md`.

| Step | Feature | Tasks F / N | Comparisons F / N | Decision to preserve |
| --- | --- | --- | --- | --- |
| 01 | openPass 004 · Sign in and open Personal | 21 / 22 | 1 / 0 | Resume without a file. Require a matching receipt for import. |
| 02 | openPass 005 · Save and use private items | 12 / 19 | 1 / 1 | Keep login fill separate from the import restriction. |
| 03 | openPass 006 · Find, organize and recover items | 12 / 20 | 8 / 2 | Restore trash without granting history access. |
| 04 | openPass 007 · Share a login or a vault | 0 / 21 | 0 / 0 | Treat direct vault roles separately from groups. |
| 05 | openPass 008 · Move and back up Personal | 0 / 19 | 0 / 3 | Manual backup and isolated restore only. |
| 06 | openPass 009 · Manage an account and its sessions | 21 / 21 | 4 / 0 | Keep account closure blocked on missing information. |
| 07 | openPass 010 · Recover access and limit device exposure | 15 / 15 | 4 / 1 | Separate online containment from unknown offline exposure. |
| 08 | openPass 011 · Manage membership, succession and recovery | 0 / 13 | 0 / 2 | Preserve the owner until verified household acceptance. |
| 09 | openPass 012 · Review and fix security findings | 8 / 16 | 4 / 4 | Use private alerts first and owner-led changes later. |
| 10 | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/delivery-dependencies.md) | 20 / 21 | 2 / 0 | Keep recovery independent of device transfer. |
| 11 | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/delivery-dependencies.md) | 15 / 15 | 1 / 1 | Keep child delegation unavailable. |
| 12 | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/delivery-dependencies.md) | 14 / 15 | 3 / 1 | Allow manual containment without a policy change. |
| 13 | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/delivery-dependencies.md) | 15 / 20 | 2 / 0 | Separate direct decisions from later manual review. |
| 14 | openPass 013 · Connect passkey and agent sign-ins | 8 / 13 | 2 / 2 | Keep standalone exit available. Hold positive X01 and all X02. |

## Review files

Filter by step and scope. The original `proposal` columns preserve the approved design choices. They report no observed outcomes. Each product owns its local task decisions, incoming dependencies and outgoing returns. The tables retain open evidence and deferred execution. Each decision ID begins with F or N, then the feature and task.

- [Task order](mobile-delivery-dependencies/order.csv) includes all tasks twice, including those outside scope. Read retained predecessors, earlier inputs reached through omissions, file contributors and the combined order together. Inherited IDs identify earlier comparisons in that order. A dependency or return can impose additional holds.
- [Decisions](mobile-delivery-dependencies/decisions.csv) records the missing input or file comparison, the affected clients, the approved check and what stays on hold. Revisit the [full work order](mobile-delivery-planning/work-order.csv) before any further decision.
- [Connections](mobile-delivery-dependencies/connections.csv) compares producer, entry and joint receiver in that order. [Returns](mobile-delivery-dependencies/returns.csv) compares source and destination. Client columns list positive row IDs on each side separated by a slash. A dash means no positive row. Join each ID to its owning [scope table](mobile-delivery-scope/selection.csv). Read excluded and limit rows separately. P02.11 uses the same case on each side to represent the same surface.
- The 71 cross-feature source file transitions belong to openPass. The wallet reference has no cross-feature file transfer in the approved plan.

## Reference check

The local cached assembly references and their code and spec pins match the [approved baseline](mobile-delivery-baseline.md#reference-revisions). The later wallet leg heads remain separate. No network refresh, branch integration or reference change was made.

The independent incident comparison from `3abb8290f82a` to `d470d50a69e6` covers 7 paths with no additional overlap with the planned source or check paths. The spec difference from `70b408effa7b` to `e75ba900d68a` concerns the separate incident task record only. Preserve the earlier `shared-page.mjs` comparison at 007/T017 and T021 before 011/T009 and the [B04 distinction](mobile-delivery-baseline.md#b04). Import no incident results. Recheck moving references before use.

## Review fingerprint

**Approved input** · `76d17d28f5db534c8c84712a02410f9561317b33b8e41fc3b9ee86b21c47c842`

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `b35e39b1dbb8d56302e19946d0f1c32cd3bdeebc40245718ae12b7c4ee05962f` |
| Approved on 2026-12-28 | `442986d77a629436aae3cd7284e1a12e310748e52849bd31045d41e25e3a8223` |

Both guides and the 14 feature records now reflect the decision. The nine dependency CSV files are unchanged.

Hash the 14 feature dependency records in review order. Then for openPass followed by openWallet, include each dependency CSV in filename order and its guide through the newline after Reference check. Omit this fingerprint section and the catalog navigation.
