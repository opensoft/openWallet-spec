# openWallet mobile delivery evidence plan

**Brett approved EP01–EP06 for all 14 features · Design and specification only · 2026-12-28**

[Approved decisions](#approved-decisions) · [Feature order](#feature-order) · [Evidence files](#evidence-files) · [Blank worksheet](mobile-delivery-evidence/observation.md) · [Approved dependencies](mobile-delivery-dependencies.md#approved-decisions) · [Catalog](mobile-design-catalog.md)

**Approved approach** · Plan one observation for each selected case, original route and client. Separate normal behavior, safeguards, interrupted attempts and authoritative results. An incomplete or uncertain outcome must remain visible.

**Combined approval** · On 2026-12-28 Brett approved EP01–EP06, all 14 evidence plans, the 1,755 planned client observations, both blank worksheets and all retained evidence requirements and holds. “Approved all. Keep it design and spec only.” Approval covers the written plan alone. Evidence collection, implementation, product testing and release remain deferred. No owner, candidate, collection activity or result has been assigned.

<a id="decisions"></a>

## Approved decisions

### EP01

**Keep the approved scope intact.** Use the [approved selection](mobile-delivery-scope.md#approved-decisions) as the ceiling for every claim. First targets 754 route and case combinations. Next adds 597. Leave 904 deferred. Each selected client needs its own evidence, even when the visual reference is shared. Observation counts describe planned comparisons, never test runs or passes.

| Combined inventory | First | Through Next |
| --- | --- | --- |
| Selected original combinations | 754 | 1,351 |
| Distinct cases touched | 303 | 527 |
| Cases with at least one route still outside | 85 | 85 |
| Active stories, including safeguards | 22 | 37 |
| Behavior observations | 1,017 | 1,610 |
| Safeguard observations | 124 | 145 |
| Total observation targets | 1,141 | 1,755 |

Through Next includes 614 additional targets. Reconsider the original 1,141 against the Next revision. Keep a fresh attempt record for any repeat. Across the full 778 cases, 251 are wholly deferred. Eight of 45 stories have no selected observation. Two more, 005/US3 and 009/US3, have only safeguards. Of 90 [handoff examples](mobile-delivery-handoff.md#h04), 25 are wholly deferred. Never substitute a convenient example for the applicable rows.

### EP02

**Separate eligibility from the full criterion.** Start at an observation ID, follow its case and contract to OpenSpec, then apply the approved scope boundary and dependency decision. Identify every applicable condition, including additional AND clauses. Record each excluded condition and reason. A missing applicable condition keeps the claim open. Resolve ambiguous scope before giving credit. Do not widen scope to satisfy a full case.

- A **Behavior** row can cover only the named interaction on the named client. That interaction can itself be a rejection. Require separate records for what was visible and what the responsible authority confirmed.
- A **Limit** row covers only the named refusal, privacy constraint or safe exit. Compare the prohibited effect count with the responsible service. Silence leaves the count unknown. Never claim its positive counterpart.
- A deferred or Out combination has no observation ID. Keep its source in the case inventory. A later route or an available task cannot promote it.

For example, `005-US3-P08-12-P08.1@WEB` is a Next import safeguard. Plan a fictional prohibited field in the CSV, compare only the omitted field category and check for zero stored or echoed values. This cannot demonstrate checkout. In 008/US2, P37-09 at P37.14 is the only selected row. The two scheduling examples in the original handoff remain deferred.

### EP03

**Require evidence at the client boundary.** Each target keeps the original row ID and a client suffix. Use the same ID for repeat comparisons and a new attempt alias for each observation. Treat the service, build and physical results as independent.

| Suffix | Client | First | Next additions | Through Next | Required record |
| --- | --- | --- | --- | --- | --- |
| WEB | Mobile browser | 423 | 458 | 881 | Browser version, verified origin when applicable, viewport, keyboard and return |
| VAULT | Android Vault | 416 | 22 | 438 | Exact Vault build, package, signer and authorized device behavior |
| FILL | Android Autofill | 19 | 0 | 19 | Distinct build and requesting app identity, approved fields and delivery count |
| REF | Wallet reference | 283 | 134 | 417 | Python source and collection identity, isolated SQLite state and reference effects |

The seven named build checks are 004/T010, T014, T022, 010/T022 and 013/T012 for Vault, plus 005/T009 and T011 for Autofill. Only six are in First. **208 of 438 Vault targets** have no directly named Vault build check in their task chain through Next. They comprise 29 in 005, 141 in 009, seven in 012 and 31 in 013. Associate each with a verified applicable build before a support claim. Do not infer that a build is missing or that one new build per target is needed. Every physical claim still needs its own authorized observation.

For each rendered state request the [approved presentation checks](mobile-delivery-handoff.md#presentation) including narrow and enlarged layouts, light and dark appearance, mixed-direction labels, accessible names, keyboard or assistive navigation, focus return, reduced motion and a single safe announcement. Verify protected labels disappear on loss of access. Record a redacted description or approved reference. A reference-only outcome cannot establish an installed interface, native provider or distribution.

### EP04

**Collect attributable results for every applicable task.** Retain setup, foundation, record, rule, rendered view, flow and feature close as separate checks. Compare the exact planned selector with future collection output. Identify the revision and per-case assertion when tasks share a path. A broad final selector may reach excluded work. Compare its collection with the authorized scope before use. A package-level summary cannot replace a missing result.

| Planned checks across both products | First | Through Next | Full inventory |
| --- | --- | --- | --- |
| Task references | 161 | 250 | 302 |
| Distinct TypeScript paths | 38 | 70 | 81 |
| Distinct browser paths | 33 | 64 | 76 |
| Distinct Python paths | 46 | 50 | 58 |

Use explicit browser evidence under [E05](mobile-delivery-readiness.md#e05). The compared default TypeScript pattern omits these browser paths. Record Python collection separately from package inclusion. The selectors are planned references. No product checks have been collected or run here.

Carry all 32 First and 17 cumulative Next comparisons. Revisit the 23 First comparisons whose original inputs or order return. Capture the precise accepted revision for each of 71 file transfers in both reviews. First has 36 in scope and through Next has 63. Preserve absent partners, the original order and outstanding holds. When a contributor made no applicable edit, trace to the actual prior accepted revision. Repeat both sides after change. Only transfer evidence across reviews with a documented unchanged scope, authority, build, inputs and revision. Otherwise require a new observation.

### EP05

**Keep local, entry and joint results distinct.** For all 34 dependencies, compare producer, first entry and receiving case separately. For all 47 reused routes and four additional surfaces, compare both tiers and recheck at the named receiver. Count P02.11 once even though the same 005 case appears on both sides. Require a current subject, permitted action, matching revisions, original operation and recipient decision. A valid local return can coexist with an unresolved joint result.

In First four paired dependencies share a complete client. Through Next 15 route sets are paired and 13 share a complete client. For 005 → 012, isolate the browser subset of P06-03 and keep P06.2 in Autofill. For 005 → 013, verify P06-05 in Autofill separately from the web and Vault callers. Neither client inherits the other’s result. Preserve all seven incoming checks for 013.

Keep openPass standalone and passkeys in openWallet. All 48 X01 behavior targets are conditional. Require compatible versions, released fixtures, the original verified caller and account, distinct consent and lookup lifetime at most 60 seconds. Preserve safe unavailability in First. A lookup cannot establish sign-in or absence after expiry. Keep replacement, removal, every X02 operation, new delegation and broker dispatch outside both groups.

### EP06

**Keep a record of uncertainty and protect private data.** Use a new [blank observation worksheet](mobile-delivery-evidence/observation.md) copy only after separate authorization. Link it to the [delivery decision](mobile-delivery-handoff/record.md). Keep the shared templates empty. Identify the exact assembly, both gitlinks and pins, digests, changes, candidate build, client, permissions, service versions and exclusions. Use fictional inputs and opaque aliases. Retain only redacted references in the authorized location. Never include personal data, credentials, vault contents, key material, tokens or raw replies.

| Future disposition | Required interpretation |
| --- | --- |
| Pass | Every applicable condition for the stated claim is confirmed on the same candidate. A safeguard pass covers the safeguard alone. |
| Fail | The observed effect contradicts an applicable condition. Identify what changed and which later comparisons to revisit. |
| Blocked | A missing prerequisite prevents observation. Identify its owner or proposed reviewer role and the evidence needed. |
| Skipped | An authorized check was deliberately omitted. Keep the reason and the resulting gap visible. |
| Unknown | The operation or its effect cannot be determined. Preserve confirmed partial results and reconcile the original alias before any retry. |

An unrun plan remains open with execution deferred. It has no disposition. Never convert missing evidence to success or replay a write, delivery, debit or dispatch to manufacture certainty. Preserve confirmed revocations and required write pauses. A changed principal, policy, file, contract, build or receipt invalidates reliance on affected observations. Preserve earlier history and reopen the related comparisons.

All 43 mobile OpenSpec obligations stay open, including 004 item 2.4. The additional 15 X01 obligations are separate. Keep product and security review independent. Implementation, product and physical testing, pilot, publication and release require separate authority. Preserve the QA vault, draft store listing and closed pilot.

## Feature order

Follow both scopes in this order. Columns count client observation targets. Safeguards are included in the cumulative total. The local product has **417** targets. Consult `opensoft/openPass-spec/requirements/mobile-delivery-evidence.md` for its companion records.

| Step | Feature | First | Next additions | Through Next | Safeguards included |
| --- | --- | --- | --- | --- | --- |
| 01 | openPass 004 · Sign in and open Personal | 181 | 12 | 193 | 8 |
| 02 | openPass 005 · Save and use private items | 96 | 13 | 109 | 1 |
| 03 | openPass 006 · Find, organize and recover items | 27 | 65 | 92 | 0 |
| 04 | openPass 007 · Share a login or a vault | 0 | 150 | 150 | 0 |
| 05 | openPass 008 · Move and back up Personal | 0 | 57 | 57 | 6 |
| 06 | openPass 009 · Manage an account and its sessions | 266 | 11 | 277 | 36 |
| 07 | openPass 010 · Recover access and limit device exposure | 245 | 0 | 245 | 0 |
| 08 | openPass 011 · Manage membership, succession and recovery | 0 | 26 | 26 | 0 |
| 09 | openPass 012 · Review and fix security findings | 14 | 98 | 112 | 16 |
| 10 | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/delivery-evidence.md) | 80 | 43 | 123 | 15 |
| 11 | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/delivery-evidence.md) | 54 | 6 | 60 | 8 |
| 12 | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/delivery-evidence.md) | 56 | 49 | 105 | 0 |
| 13 | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/delivery-evidence.md) | 93 | 36 | 129 | 26 |
| 14 | openPass 013 · Connect passkey and agent sign-ins | 29 | 48 | 77 | 29 |

## Evidence files

Use the files in this product together. The approved cross-product identifiers remain unchanged. Qualify every result by product, feature, scope, candidate and attempt.

| File | Local rows | How to use it |
| --- | --- | --- |
| [cases.csv](mobile-delivery-evidence/cases.csv) | 170 | Find the full case, conditions, interaction contract, original IDs, deferred rows and handoff example. Split means behavior shares the case with a limit or exclusion. |
| [observations.csv](mobile-delivery-evidence/observations.csv) | 417 | Filter by starting scope, client and claim. Match the case, plan ID, original tier, destination, exact boundary and supporting tasks. |
| [checks.csv](mobile-delivery-evidence/checks.csv) | 82 | Follow the applicable task order, partner, direct and inherited decisions. Use the named path and selector only as planning references. |
| [rechecks.csv](mobile-delivery-evidence/rechecks.csv) | 16 | Find direct decisions, returned inputs and shared files by review ID. F denotes First and N denotes cumulative Next. Preserve the full order when outside scope. |
| [joint.csv](mobile-delivery-evidence/joint.csv) | 38 | Group by review ID. Inspect all participating clients, including safeguards. The receiver owns a dependency and the source owns a route. An Outside row preserves a wholly absent review. |
| [reviews.csv](mobile-delivery-evidence/reviews.csv) | 26 | Check timing, proposed reviewer, task source and open proof requirement. X01 records stay with the product owning the obligation. |

For joint comparisons use only full applicable client rows. For separate clients or subsets retain local evidence independently. Guard only establishes the safeguard. Local only cannot confirm a missing side. Keep excluded reviews open. Distinguish safeguards from behavior by joining each ID to its observation in the owning product.

## Reference check

Local cached assembly references and pinned leg revisions agree with the [approved baseline](mobile-delivery-baseline.md#reference-revisions). The active delivery candidate remains unassigned. No remote refresh or integration was performed.

Compared with the independent incident snapshots in [DR03](mobile-delivery-dependencies.md#reference-check), code `d470d50a69e6` → `1a7f8c79f97a` has 3 changed paths. The planned overlap is `src/human-vault/server.ts`. The full task list names it 33 times, with 13 references in First and 27 through Next. If included later, compare the earlier accepted revision starting at 004/T014 and recheck affected consumers. The incident spec `e75ba900d68a` → `e75ba900d68a` has 0 changed paths and no planned code path overlap. Preserve the prior shared-page comparison and [B04](mobile-delivery-baseline.md#b04). No incident result qualifies a mobile observation.

## Review fingerprint

**Approved dependency input** · `442986d77a629436aae3cd7284e1a12e310748e52849bd31045d41e25e3a8223`

| Combined revision | SHA-256 |
| --- | --- |
| Reviewed before approval | `c19551150c2f1f593f4f016960431c5e1424d739c8c468d8c7f9e4637db99671` |
| Approved on 2026-12-28 | `da638ca98f1dce030e98628e989519f917f6f5b6acd9c6960944e70f8d2b9b5b` |

Both guides and all 14 feature plans record the approval. The 12 evidence CSV files and both blank worksheets remain byte-for-byte unchanged.

Hash the 14 feature evidence plans in review order. Then for openPass followed by openWallet include the six evidence CSV files and blank worksheet together in filename order, followed by the guide through the newline after Reference check. Omit this fingerprint section and the catalogs.
