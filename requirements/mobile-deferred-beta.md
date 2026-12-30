# Deferred Beta decisions · openWallet

**Brett approved all 489 combinations · Design and specification only · 2026-12-29**

[Decisions](#decisions) · [Screen returns](#screen-returns) · [Approval boundary](#approval-boundary) · [Local register](mobile-deferred-beta.csv) · [Design catalog](mobile-design-catalog.md)

**Joint approval.** On 2026-12-29 Brett approved the screen behavior, interruptions and dependencies for all 489 deferred Beta combinations across openPass (430) and openWallet (59). A combination is one adopted acceptance scenario at one original preview. The same screen can have several outcomes. These decisions add no destination, client or scenario to the approved delivery scope.

This product owns **59 combinations across 32 scenarios and 26 original previews**. Its feature links below open the local Spec Kit supplements and their OpenSpec designs. For the companion rows, use the guide at the same path in openPass-spec. Both guides share one review fingerprint.

## Decisions

Follow the approved feature order. Each numbered decision refers to that step in the existing plan. Steps 03 and 04 are dependency checks only. Their 60 search and 148 sharing Beta rows are already in Next and are excluded from the 489. No extra approval is needed for them.

| Step | Product | Feature | Rows | Approved design decision |
| --- | --- | --- | ---: | --- |
| 01 | openPass | 004 · Find the right account and vault | 6 | Verify work identity before entry. Resolve an existing Personal vault first. Offline inspection is read-only. |
| 02 | openPass | 005 · Cards, addresses and checkout | 37 | Separate card and address choices. Fill only the reviewed fields for the verified recipient. The owner places the order. |
| 03 | openPass | 006 · Search and history | 0 | Dependency check only. Keep results scoped to the current revision. The P08-13 refusal still limits P15-06 restore. |
| 04 | openPass | 007 · Sharing and grants | 0 | Dependency check only. Preserve owner controls, independent grants, final-view ordering and required key changes. |
| 05 | openPass | 008 · Move data without changing the live vault | 24 | Check file contents and versions. Keep readable export, private restore and live sync separate. |
| 06 | openPass | 009 · Account exit, offline exposure and private alerts | 22 | Block voluntary exit on incomplete coverage. Separate online revocation from device exposure. Keep public alerts generic. |
| 07 | openPass | 010 · Offline Personal and lost-device limits | 73 | Require explicit Personal selection and passphrase proof. Lock at the earliest deadline. Reconcile edits by original operation. |
| 08 | openPass | 011 · Ownership transfer and the last administrator | 2 | Withhold company exit until confirmed coverage. Mandatory removal still ends authority immediately. |
| 09 | openPass | 012 · Help the owner fix one finding at a time | 216 | Leave site changes with the owner. Count fixes only after the required confirmations. Keep factor and recovery results separate. |
| 10 | openWallet | [026 · Membership, delegated access and passkey sharing](../specs/026-mobile-wallet-workflows/deferred-beta.md) | 14 | Separate membership from authority. Preview narrower grants and require the intended wallet to accept an eligible copy. |
| 11 | openWallet | [027 · Review the agent, group and policy source](../specs/027-mobile-agent-management/deferred-beta.md) | 15 | Show each group’s actual effect. A directory entry cannot authorize sign-in or expand a grant. |
| 12 | openWallet | [028 · Keep replacement and retirement separate](../specs/028-mobile-agent-protection/deferred-beta.md) | 5 | Track each custodian and each version. Check the old credential after a lost retirement reply without switching twice. |
| 13 | openWallet | [029 · Review requests without changing authority](../specs/029-mobile-agent-oversight/deferred-beta.md) | 25 | Keep categories organizational. Recheck current authority and reviewer eligibility on every high-risk decision. |
| 14 | openPass | 013 · Replacement proof and independent sign-in decisions | 50 | Verify distinct replacement use. Require both decisions for the same enrolled action. Deny unknown scope before credential access. |
| | **Both** | **12 features with deferred Beta work** | **489** | **193 distinct scenarios · 117 original previews · 112 destinations** |

### Review one combination

Use the local register to filter by feature, source preview, scenario or destination. The full row ID joins the [approved selection](mobile-delivery-scope/selection.csv) to the [original handoff](mobile-delivery-handoff/scope.csv). The two line columns count the header as line 1. The review path identifies the screen section. The specification path gives the original trigger and full requirement. “View” opens the mapped artwork or catalog section, which may differ between scenarios on one screen.

1. Read the trigger and the selected account, client and authority. Keep the previous confirmed state visible only to the authorized person.
2. Check the suggested screen copy and the individual result. Apply the screen’s refusal or interruption instructions if the evidence is missing or changes. Keep successful steps separate from unresolved ones.
3. Follow the contract, story, criterion and four task references. The references describe the existing plan. They supply no execution or acceptance evidence.
4. On a reused route, return to the original caller and recheck its scope. A different caller gets no protected result. A status lookup does not repeat a write, a disclosure, a fill or an agent action.

**Accessible review.** Keep labels and status meaningful without color. Support keyboard and touch, text enlargement and a visible cancel or return action. Announce only material status changes, never a protected value. On interruption, return focus to the same authorized item or a safe heading.

**Shared previews.** Thirteen previews and 47 scenarios also have independently selected rows in First or Next. Keep the exact selection by combination. For example, P08-12 preserves the imported-field restriction at P08.1. It does not admit the other 12 card cases. The 216 step 09 combinations comprise 40 assisted-navigation, 30 reuse, 39 weakness, 48 second-factor and 59 recovery cases counted at their respective previews. Keep these five totals separate from the distinct login counts a user sees.

## Screen returns

457 combinations use their original destination, 27 reuse an existing destination and five return to a later feature. The eight routes below account for those 32 combinations. Always use the source tier. A receiving screen can have another tier or a separately approved decision.

| Original preview | Receiver | Combinations | What must be preserved |
| --- | --- | ---: | --- |
| P02.16 | P34.1 | 2 | 004 menu inspection and 010 enrollment review are distinct. No automatic download. |
| P22.7 | P21.1 | 4 | Return to the authorized finding. Starting assistance is a fresh decision. |
| P24.8 | P21.1 | 4 | Preserve weakness scope and any pending reassessment. |
| P25.6 | P13.4 | 6 | Use protected service-code review. Do not mark the factor confirmed from storage alone. |
| P25.9 | P21.1 | 6 | Keep external reports distinguishable from local enrollment. |
| P26.9 | P21.1 | 5 | Retain the independent recovery result and outstanding accounts. |
| W12.3 | W05.2 | 2 | The directory destination is MVP. These triage decisions stay Beta. |
| W12.9 | X02.3 | 3 | openWallet sends a scoped request. Only the holder in openPass sees eligible logins. Check again at step 14. |

**Criterion mapping.** Preserve the primary assignment from the approved task list and selection. For P37-02, P37-07 and P37-08 the eight rows retain 008 US2, T015 and SC-002. Include SC-003 from the acceptance table to check that restoring a private copy neither overwrites live data nor restores grants. Check sync and conflict outcomes directly in addition to both criteria. For the two X01.14 rows retain 013 US1, T007 and SC-001, with the SC-002 caller check for replacement use. The additional checks supply no extra rows, tasks or execution authority.

### Review across products

- **D1 and D2.** Company succession cannot authorize account deletion. Recheck coverage independently of a household transfer. Offline mode never releases recovery material or qualifies a print path.
- **D3 and D4.** A verified work identity supplies no group privilege. Membership, disclosure and continuing delegation require their respective sources. A withdrawn source stops dependent access without changing independent rights.
- **D5 and D6.** A transfer or copy of the original passkey is not a successful sign-in with a distinct replacement. A lookup cannot authorize linking, use or retirement. Keep a local unlink, wallet retirement and site deregistration separate. Maintain standalone openPass access and keep passkeys in openWallet.
- **Agent decisions.** A wallet grant, category, shared policy, risk label or login selection cannot supply independent openPass authorization. If authorization fails before admission, refuse before use. If withdrawal races an admitted operation, block new use, settle the original once within the original limits and show provider termination separately.

## Approval boundary

openWallet and openPass use the same [approved MVP decisions](mobile-deferred-mvp.md). This review preserves the [754 First rows and 597 Next additions](mobile-delivery-scope.md). All 904 deferred rows remain outside both scopes, including 21 MVP, 489 Beta and 394 Future. The two P38-22 combinations on company exit remain blocked by their Future company roster even though their transfer previews are Beta. Every reviewed combination stays out of mobile web, Android Vault, Android Autofill and wallet reference delivery.

All 778 adopted scenarios, 302 unchecked Spec Kit tasks and [58 open obligations](mobile-delivery-evidence-closure.md#cl06) retain their prior status, including all 15 X01 items. This approval covers the written designs only. Delivery remains deferred. No operational reviewer, candidate, implementation, product or physical test, evidence collection, real account action, invitation, deployment or release is authorized. Keep the QA vault intact, store listing in draft and live pilot closed.

**Prior records.** Both merged assembly and specification inputs are identified in the [D1–D6 record](mobile-deferred-mvp.md#source-revisions). The approved MVP digest is `09755797ccb0281d51372f7324ae3c9cb5bbecc0172fbae7118767b06b2af410`. Its inputs include both catalogs and four OpenSpec designs. To reproduce the original bytes from this review, omit the new blocks between the deferred-beta:start and deferred-beta:end HTML comments, including both complete comment lines. No other original bytes changed in those files.

## Review fingerprint

**Reviewed before approval** · `ee3cb772b2ea9027bbea42ba1f944f61908d8e72b8da21ac92a68a38a4afb1ab`

**Approved on 2026-12-29** · `8c09f6e1c6d206852e86f756826aefbe00cc71e72714dac142cad9648b022d97`

For SHA-256 use UTF-8 and LF, retaining final newlines. For each nonempty step in the table above, include the OpenSpec design and then the Spec Kit deferred-beta.md. For openPass and then openWallet include the full design catalog, the local mobile-deferred-beta.csv and the guide through the newline after Prior records. Omit this section and the preceding blank line. The first digest identifies the reviewed proposal. The second includes Brett’s approval records. Both guides refer to the same joint decision. Neither digest supplies product evidence.
