# Deferred MVP decisions · openWallet

**Brett approved D1–D6 · Design and specification only · 2026-12-29**

[Decisions](#decisions) · [Passkeys](#passkeys) · [Open obligations](#open-obligations) · [Source revisions](#source-revisions) · [Design catalog](mobile-design-catalog.md)

**Joint approval** · On 2026-12-29 Brett approved all 21 combinations across openPass and openWallet, including the shared passkey requirements and the four feature supplements. “Approved all. Keep it design and spec only.” All 21 combinations remain deferred for delivery. First and Next are unchanged. Implementation, evidence collection, product testing and release remain outside this decision.

## Decisions

Read the four feature supplements in dependency order. The links below open this product’s documents. The companion guide is in **openPass-spec** at the same relative path. All examples are fictional.

| Order | Decision and screen | Approved design | Rows |
| --- | --- | --- | ---: |
| 06 · openPass 009 | D1 · Final review · P27.11 | Leave safely before submission. After sending, check the same decision. Report access loss and retained records separately. | 3 |
| 07 · openPass 010 | D2 · Emergency Kit · P31.3 | Require a private output route, readable copy and explicit activation. A printer response cannot switch kits. | 7 |
| 10 · openWallet 026 | [D3 · Work sign-in · W01.4–5](../specs/026-mobile-wallet-workflows/deferred-mvp.md#work-account) | Confirm the configured issuer and the original work request, then resolve the wallet before creating one. | 3 |
| 10 · openWallet 026 | [D4 · Continuing access · W02.15–17](../specs/026-mobile-wallet-workflows/deferred-mvp.md#continuing-access) | Separate a single disclosure from an ongoing grant. Show which access remains after withdrawal. | 4 |
| 14 · openPass 013 | D5 · Passkey details and removal · X01.13 and X01.15 | Separate local unlink, wallet retirement and site deregistration. Preserve access until a different credential works for the same account. | 4 |
| | **D6 · Shared passkey requirements** | Apply the distinctions below to D5 and its prerequisites. No additional rows. | 0 |
| | **Total** | **16 scenarios on nine screens** | **21** |

**What was counted.** Select only source tier MVP and proposal Defer in [selection.csv](mobile-delivery-scope/selection.csv). Join by the complete row ID to [handoff scope](mobile-delivery-handoff/scope.csv). Each combination is one scenario on one original preview. The 14 openPass rows and seven openWallet rows cover 16 distinct scenarios and nine screens in total. Each supplement names the exact source lines, original previews, criteria and unchecked tasks. An example on a shared screen cannot widen another branch on it.

**Scope still in force.** The [approved scope](mobile-delivery-scope.md) contains 754 First rows, 597 Next additions and 904 deferred rows across both products. The 21 remain within those 904 alongside 489 Beta and 394 Future rows. The 778 adopted scenarios have no new IDs. The [evidence closure](mobile-delivery-evidence-closure.md#cl06) still leaves 302 Spec Kit tasks and 58 obligations open. No new observation, product finding or delivery date follows from these examples.

## Passkeys

**D6 · The same account must survive every handoff.** The wallet owns passkeys and recovery material. openPass remains usable on its own. The site decides whether registration or sign-in succeeded. A lookup, a stored link, a wallet operation and a site response each answer a different question.

| Moment | What the user can see or decide | Where the decision stops |
| --- | --- | --- |
| Standalone login | Use ordinary vault actions. Check only an opted-in, selected, unlocked login on an authorized connection. | No background inventory or lookup in standalone mode. Never project bindings or references to sharing, exports or agents. |
| Identity | Verify the client, holder, wallet account, tenant, exact HTTPS origin and relying-party account. For a native return also require the original verified app association. | A work identity, grant, name, email match or possession of a reference authorizes no ceremony. |
| Check | Accept a versioned response for the matching request with a bounded status and applicable expiry. Honor the shorter provider validity and the 60-second ceiling. At expiry clear the current indication. | A confirmed negative alone permits “No matching passkey”. Selection required, unavailable, locked, invalid or expired never means absent. Expose no account list or candidate count. |
| Choose and link | Resolve ambiguity in openWallet. Check-only consent may issue an opaque account binding. Linking requires a separate current approval and a versioned reference with only permitted metadata. | Encrypt the association on this login. A match, account confirmation or registration never silently creates a link. The binding cannot sign. |
| Create or use | Require independent user verification, current scope, verified platform caller and site acceptance. Return once to the original request. | Change the caller, origin, account, login revision, lock state or request and discard the stale return. No fallback password delivery, automatic submission or agent use. |
| Capability changes | If the wallet withdraws support or denies the handoff, mark any saved link unconfirmed. Hide the dependent Continue action until a fresh match. | Cancellation alone preserves a still-current match. An independently supported legacy handoff may remain available. It cannot revive an unsupported lookup. |
| Transfer and recovery | Confirm intended recipient and per-credential eligibility. Verify destination use and require explicit source retirement. A nontransferable credential needs a separate site route. | Sync, recovery or copying the same credential is not distinct replacement use. Preserve failed entries. Device exclusion cannot prove a wipe, site action or session termination. |
| Replace or remove | Require verified sign-in with a distinct active replacement for the same wallet and relying-party account and fresh wallet approval before this flow retires the old entry. Recheck both at the decision. | Standalone wallet deletion is a separate holder action. A local unlink needs no wallet contact. Site deregistration and session termination need independent results. Block stale references, packet replay and automatic relinking. |
| Uncertain result | Preserve the last confirmed result for each authority. Look up the original operation after a lost reply. | Never retry a destructive action on an unknown result. A new link requires new consent even after confirmed replacement. |

**What changes in the interpretation.** For X01-04 and X01-11 the handoff, task and selection records use 013 US1, T007 and SC-001. The acceptance table also cites SC-002. Retain US1 for the association decision and apply US2, T010–T012 and SC-002 to the caller and proof of actual replacement use. Require the separate retirement and site outcomes in D5. This avoids treating lookup as a sign-in or a correct return as retirement. Keep 026 T010 / W01-12 and T019 / W03-15 as wallet inputs. The two X01.14 rows are Beta. W02.5 and W02.6 organization cards are also Beta. None is counted as a deferred MVP combination.

**First and Next.** At 013, First retains 29 planned safeguards. Next adds 48 conditional observations. Withhold positive X01 until compatible versions, released immutable fixtures, exact caller and platform evidence are available independently. Neither scope selects replacement or removal. All 28 cross-product comparisons still belong at step 14. X02 and broker dispatch stay deferred.

## Open obligations

The [local register](mobile-delivery-evidence-readiness/gates.csv) supplies the source and timing. The line numbers refer to the named product’s register. Each row remains open, unassigned and unobserved in this review. Design approval alone cannot certify a client.

| Obligation | Register line | What a future decision needs |
| --- | --- | --- |
| X01/Provider/1.1 | Wallet 6 | Supported interfaces, holder control, custody and recovery boundaries per platform. |
| X01/Provider/1.2 | Wallet 7 | Compatible versions, verified callers and bounded refusal states, including substituted accounts and origins. |
| X01/Provider/1.3 | Wallet 8 | Provider-neutral offline examples with identifiable release provenance. |
| X01/Provider/2.1 | Wallet 9 | Independent registration and assertion accepted by a verified site on a supported platform. |
| X01/Provider/2.2 | Wallet 10 | Challenge, account, tenant, origin, relying party and verification checks. Reject delegated and generic signing. |
| X01/Provider/2.3 | Wallet 11 | Separate inventory, local use after retirement and site deregistration outcomes. |
| X01/Provider/2.4 | Wallet 12 | Independent enrollment after loss and explicit treatment of a nontransferable key. |
| X01/Provider/3.1 | Wallet 13 | Eligible encrypted sync and recovery with the authorized destination. No automatic transfer rights. |
| X01/Provider/3.2 | Wallet 14 | Recipient approval, refusal and scope for sharing and transfer. |
| X01/Provider/3.3 | Wallet 15 | Per-entry receipts for partial transfer, interrupted retry, loss, removal and stale packets. |
| X01/Lookup/3.1 | Wallet 5 | Published immutable examples for matches, account selection, confirmed absence, unavailability, expiry, retirement and replacement. |
| X01/Consumer/1.1 | Pass 33 | Check exactly the published contract and example revision. Preserve standalone and independently supported handoff routes. |
| X01/Provider/4.1 | Wallet 16 | Match both sides of one registration or assertion and confirm no private material reaches a consumer or agent. |
| X01/Provider/4.2 | Wallet 17 | Verify independent vault use when disconnected or incompatible. |
| X01/Provider/4.3 | Wallet 18 | Name platform-specific conformance, residual gaps and exact assembly release. |

## Source revisions

These are the merged inputs to this decision. Earlier approved comparisons remain historical. The spec checkout used for drafting may predate a pin, so use the immutable references below for the three companion changes.

| Product | Assembly | Spec | Unchanged code pin |
| --- | --- | --- | --- |
| openPass | [`88a7c3a014eb`](https://github.com/opensoft/openPass/commit/88a7c3a014eb3b180c54bca908219aabc12fe0ec) | [`4745babe0502`](https://github.com/opensoft/openPass-spec/commit/4745babe050235cf96288d117d77e1ad3587589e) | [`c3ac81fc7463`](https://github.com/opensoft/openPass-code/commit/c3ac81fc74636b75d7a1d8fee90a23eded0c23ab) |
| openWallet | [`05f5f7ded7de`](https://github.com/opensoft/openWallet/commit/05f5f7ded7deb60f1a0972365cdb68429dd2668c) | [`8742ef7daf4a`](https://github.com/opensoft/openWallet-spec/commit/8742ef7daf4a75414d76c2296dbfddd3f1debe1b) | [`dc080049e2e8`](https://github.com/opensoft/openWallet-code/commit/dc080049e2e87ec02704b7eb97403987ad049ffa) |

The [earlier comparison](mobile-delivery-baseline.md#reference-revisions) used openWallet code `6fb72ed4c820`. Six commits since then cover local ceremonies, sync, exchange and recovery, retirement, lookup and the Android QA provider. The current code pin and the previously reviewed provider branch tip `487e4e21ab4d` have the same tree `304d13b4ac4d7a0171e4204c7e119b84da67b50e`. The assembly now includes that work. Identical contents provide no installed-provider, site or release qualification. The openPass code pin still matches its earlier comparison.

- [Consumer availability](https://github.com/opensoft/openPass-spec/blob/4745babe050235cf96288d117d77e1ad3587589e/openspec/changes/show-openwallet-passkey-availability/specs/openpass-login-passkey-availability/spec.md)
- [Wallet lookup](https://github.com/opensoft/openWallet-spec/blob/8742ef7daf4a75414d76c2296dbfddd3f1debe1b/openspec/changes/add-openwallet-passkey-lookup/specs/openwallet-passkey-lookup/spec.md)
- [Provider handoff](https://github.com/opensoft/openWallet-spec/blob/8742ef7daf4a75414d76c2296dbfddd3f1debe1b/openspec/changes/add-openwallet-passkey-provider/specs/openwallet-passkey-handoff-contract/spec.md)
- [Provider custody and lifecycle](https://github.com/opensoft/openWallet-spec/blob/8742ef7daf4a75414d76c2296dbfddd3f1debe1b/openspec/changes/add-openwallet-passkey-provider/specs/openwallet-passkey-provider/spec.md)

The 43 mobile obligations remain separate from the 15 X01 items. Preserve the approved OpenSpec scenario text, historical Spec Kit records, source selections, blank evidence forms and prior approvals. This approval changes no pins. No product or physical testing, reviewer assignment, live account activity or publication is part of the review.

## Review fingerprint

**Reviewed before approval** · `1ff86aba7eec3b0a50c247318a07b656cc20f91ef0f58467ffa87363ac862129`

**Approved on 2026-12-29** · `09755797ccb0281d51372f7324ae3c9cb5bbecc0172fbae7118767b06b2af410`

Use SHA-256 over the UTF-8 files with LF endings, including final newlines. For 009, 010, 026 and 013 in that order, include each OpenSpec design followed by the corresponding Spec Kit deferred-mvp.md. Then for openPass followed by openWallet include the catalog and this guide up to and including the newline after the source notes. Omit this fingerprint section and its preceding blank line. The first digest identifies the reviewed proposal. The second includes the approval records. Neither is evidence of product behavior.
