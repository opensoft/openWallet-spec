# Deferred Future decisions · openWallet

**Brett approved all 394 combinations · Design and specification only · 2026-12-29**

[Decisions](#decisions) · [Returning screens](#returning-screens) · [Cross-product checks](#cross-product-checks) · [Approval boundary](#approval-boundary) · [Local register](mobile-deferred-future.csv) · [Design catalog](mobile-design-catalog.md)

**Joint approval.** On 2026-12-29 Brett approved all 394 deferred Future combinations across openPass (228) and openWallet (166), including the recommended policies, outcomes, interruption behavior and dependencies. Each combination pairs one adopted acceptance scenario with one original preview. The approved decisions refine the previously approved screens. They add no route, client, task or delivery commitment.

openWallet owns **166 combinations across 61 scenarios and 65 previews**. Local feature links open the Spec Kit supplements and corresponding OpenSpec designs. The same guide in openPass-spec links the companion records. Both describe one joint revision.

## Decisions

Follow the [approved delivery order](mobile-delivery-scope.md#feature-order). Five steps carry dependencies only. The nine steps with Future rows contain the approved decisions below.

| Step | Product | Feature | Rows | Approved design decision |
| --- | --- | --- | ---: | --- |
| 01 | openPass | 004 · Set up an account and vault | 0 | Keep provider and vault context current. A verified device alone cannot establish management rights. |
| 02 | openPass | 005 · Open and edit items | 0 | Use authorized item identities and permitted fields. Never expose secret bodies to rule matching. |
| 03 | openPass | 006 · Smart collections | 12 | Preview All and Any on current items. Save only the rule. Distinguish zero matches from an unavailable reference. |
| 04 | openPass | 007 · Organization access | 5 | Show the direct and inherited paths. Revoke the last path immediately and pause writes through required key rotation. |
| 05 | openPass | 008 · Backup schedule and history | 33 | Start off. Offer one pending opportunity after missed runs. Protect the last verified copy and isolate restores. |
| 06 | openPass | 009 · Account and device controls | 0 | Check ownership before voluntary closure. Keep online revocation, device exposure and protected export independent. |
| 07 | openPass | 010 · Travel Mode | 68 | Review one phone. Block voluntary loss of edits. Confirm the effective restriction and cleanup separately. Return online to locked entries. |
| 08 | openPass | 011 · Company, assisted recovery and emergency access | 110 | Protect admin coverage. Helpers approve a request only. Beneficiaries get limited viewing after a separate wait. |
| 09 | openPass | 012 · Security findings | 0 | Keep a finding separate from a rule match. Website acceptance, a vault save and reassessment remain distinct. |
| 10 | openWallet | [026 · Passkey sharing](../specs/026-mobile-wallet-workflows/deferred-future.md) | 12 | Compare the intended wallet and site registration. Require both decisions and exclude device-bound entries before exchange. |
| 11 | openWallet | [027 · Groups and delegated tasks](../specs/027-mobile-agent-management/deferred-future.md) | 60 | Review individual effects. Constrain children by every ancestor. Keep the parent’s proof private and require fresh issuance after drift. |
| 12 | openWallet | [028 · Risk, policy and rotation](../specs/028-mobile-agent-protection/deferred-future.md) | 57 | Show proposed effects and monitored matches separately. An unknown consumer term blocks activation. Keep external outcomes independent. |
| 13 | openWallet | [029 · Requests, scheduled reviews and history](../specs/029-mobile-agent-oversight/deferred-future.md) | 37 | Recheck independent holders and the current reviewer. Preserve deadlines on reassignment. Distinguish runs and missing results. |
| 14 | openPass | 013 · Cross-product handoffs | 0 | A copy cannot prove replacement use. A wallet decision cannot authorize a broker sign-in. Keep both decisions independent. |
| | **Both** | **9 features with Future rows** | **394** | **142 scenarios · 120 original previews · 120 destinations** |

### Inspect a combination

1. Filter the [local register](mobile-deferred-future.csv) by feature, preview or scenario. The row ID identifies the [approved selection](mobile-delivery-scope/selection.csv) and [original handoff](mobile-delivery-handoff/scope.csv). The two line references count the header as line 1.
2. Open the screen section named in the review column. Use the combination link for the complete adopted trigger and the View link for the original artwork or catalog. Read its result with the interruption rule above the table.
3. Check the contract, story, criterion and four task references. These identify prior planning work. They record no test result. Use fictional accounts and simulated decisions only.

**Shared scenarios.** No Future source preview is selected for First or Next. However, 35 of these scenarios occur on separately selected previews. Sixteen overlap First and 21 overlap Next, with W09-01 and W14-10 in both counts. Use the complete row ID. Do not promote the rest of a scenario when one preview is selected.

**Criterion check.** For P37-09 at P37.12 and P37.13 keep 008 US2, T014 and SC-002 from the task, handoff and selection. Apply the additional SC-003 from acceptance when inspection leads to restore. Protect the last verified copy and independently check that a restore creates one private copy with no overwritten live record or restored grant. These are two rows with two checks each. The separate P37.14 selection stays intact.

**Accessible review.** Keep the source, decision, deadlines, role and outcome legible at narrow widths and large text. Label actions by affected person or scope. Provide a keyboard and touch path, announce status once and return focus to the same authorized row or a safe heading. Keep protected values out of external notices and history. On changed authority, close or redact unsupported views and recheck current state.

## Returning screens

382 combinations stay on their original destination. Five reuse a screen in the same feature and seven require a later feature. Recheck each receiving context in step order. The rows below remain Future even when the receiving screen is already selected.

| Source | Receiver | Rows | Recheck | Required behavior on return |
| --- | --- | ---: | --- | --- |
| W06.7 | W12.1 · First | 2 | 13 | Reopen only the named parent, child and task. Recheck reviewer and ancestry. Leaving an undecided sheet creates no grant. |
| W06.9 | W12.14 · First | 2 | 13 | Deny the same request once. Reopen its receipt after a repeat and return focus to that row. A changed request needs fresh review. |
| W07.14 | W10.2 · First | 3 | 12 | Confirm the named branch separately. Keep descendants contained while revocations or provider results remain unknown. |
| W08.10 | W13.1 · Next | 3 | 13 | Compare proposed reviews with current dates and original expiries. Return to the same policy comparison without scheduling work. |
| W08.11 | W09.1 · Next | 2 | 12 | Inspect projected credentials separately from existing work. No switch, key creation or retirement follows from opening the queue. |

## Cross-product checks

- **Sharing and departure.** At P20.10 compare both sources before changing either. At P38.9 Jamie keeps direct Editor when the Design team Viewer path ends. P38.10 supplies the roster check for the two earlier P38-22 Beta cases. After Taylor takes ownership, Alex cannot leave voluntarily if no other active admin remains. Mandatory offboarding ends company authority immediately. The Future design leaves the Beta delivery dependency in place.
- **Recovery and viewing.** For one scope require one accepted household helper or at least two distinct designated company approvers. Honor stricter policy and refuse unsupported thresholds. Expire the request after 24 hours or sooner by policy. The owner still needs current sign-in, active kit and vault-key proof. For emergency viewing, default to seven elapsed days and cap access at 24 hours after scheduled release. Required notice failure closes the attempt. Cancellation before release and revocation afterward are different results.
- **Passkeys.** Keep openPass standalone and custody in openWallet. Check the permitted site registration and verified destination separately. Neither a recipient copy, local unlink nor a status lookup authorizes retirement. Require distinct replacement use with the correct caller. Keep all 15 X01 obligations open.
- **Agents.** No category, group, child request or policy projection supplies an independent credential decision. Recheck every ancestor, current approval meaning, individual holder and live remaining use. A late completion keeps its original admission. Never repeat it to fill missing evidence. Require a separate openPass decision for the same eligible action. No X02 operation enters delivery.

## Approval boundary

Preserve the [approved MVP decisions](mobile-deferred-mvp.md), [approved Beta decisions](mobile-deferred-beta.md) and [delivery scope](mobile-delivery-scope.md). First retains 754 combinations and Next adds 597. All 904 deferred combinations remain outside delivery, including 21 MVP, 489 Beta and 394 Future. All four client selections remain Out for each Future row.

Brett’s approval completes the design decisions for all 904 deferred combinations across both products. All 904 remain deferred for delivery. Preserve 778 adopted scenarios, 302 unchecked Spec Kit tasks and [58 open obligations](mobile-delivery-evidence-closure.md#cl06). No implementation, operational approval, testing, credential exchange, domain or account change, evidence collection, publication or release is authorized. Keep the QA vault intact, store listing in draft and live pilot closed.

**Prior records.** Use the [recorded source revisions](mobile-deferred-mvp.md#source-revisions). To reproduce the approved Beta digest `8c09f6e1c6d206852e86f756826aefbe00cc71e72714dac142cad9648b022d97`, omit only the new deferred-future:start through deferred-future:end blocks in shared files, including the complete comment lines. For the earlier MVP digest `09755797ccb0281d51372f7324ae3c9cb5bbecc0172fbae7118767b06b2af410`, also omit the deferred-beta blocks as documented in the Beta guide. The original selections and registers are unchanged.

## Review fingerprint

**Reviewed before approval** · `c57ae17e7e86539c9780476419becf0c01665f06e85d9da1ef4ca5942e67f4c4`

**Approved on 2026-12-29** · `21bca93ce4a4ad12ab29c4ed4ae2b8b25ff7a5704f84937f2bffa602d191b0cf`

For SHA-256 use UTF-8 with LF and final newlines. For each step with Future combinations in the order above, include its full OpenSpec design and then the Spec Kit deferred-future.md. For openPass and then openWallet include the full design catalog, the local mobile-deferred-future.csv and this guide through the newline after Prior records. Omit the preceding blank line and this fingerprint section. The first digest identifies the reviewed proposal. The second includes Brett’s approval records. Both guides refer to the same joint decision. Neither digest supplies product evidence.
