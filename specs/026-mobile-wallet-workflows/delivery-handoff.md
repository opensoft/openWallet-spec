# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Delivery handoff approved by Brett · 2026-12-28 · Design and specification only**

[Handoff guide](../../requirements/mobile-delivery-handoff.md) · [Decision record](../../requirements/mobile-delivery-handoff/record.md) · [Scope rows](../../requirements/mobile-delivery-handoff/scope.csv) · [Approved plan](delivery-plan.md) · [Approved criteria](checklists/delivery-readiness.md) · [OpenSpec reviews](../../openspec/changes/define-mobile-wallet-workflows/tasks.md)

**Wallet setup, disclosure and credential transfer** · Resolve a wallet and show which credentials can actually be recovered on another endpoint.

No owner, delivery revision, client or tier has been selected. Implementation remains on hold. Compare the story examples independently. Record all applicable cases for any later scope.

## Prepare the review

**Fictional setup** · Use an existing wallet, two aliases of the same phone and an independently confirmed tablet. Compare an eligible credential with one bound to the original device.

**Sources to check** · Wallet holder, enrollment service, credential issuer and intended destination. Match service, holder and endpoint evidence for each credential. Do not infer a second device from another account label or continuing access from a one-time disclosure.

**Decide before relying on this scope** · Name the supported enrollment evidence, credential eligibility and purpose of the integration. Keep the reference service distinct from a supported mobile package or passkey provider.

**Open reviews** · 3.1 product and design reviewers (scope review) · 3.2 delivery owner to be named (before implementation) · 3.3 product and security reviewers (before implementation). See [required evidence](delivery-readiness.md#open-decisions) and the [reference revisions](delivery-baseline.md).

**Independent start** · Wallet setup needs no openPass delivery. Keep phone enrollment separate from credential recovery and the later optional link.

## Story sequence

Use [the work order](../../requirements/mobile-delivery-planning/work-order.csv) for all 21 tasks. Include setup and foundation once in US1. Only the indicated tasks may overlap, after their inputs are current. Rejoin before continuing. The final check is separate.

The two examples in each story link to an adopted case, its design reference and its interaction contract. Examples may use different tiers and separate fixtures. The quoted status and focus target are approved guidance for the indicated state. Keep protected details off locked surfaces.

### US1

**Recognize the wallet and prepare a second device** · [T001–T011](tasks.md) · 12 cases · MVP

After T006, pair T007 with T008. Rejoin at T009. Keep separate observations for the view at T008 and the flow at T011.

1. [W01-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) · [W01.2 Create a wallet](../../requirements/mobile-previews/W01-02.png) · MVP · [FR-001](contracts/interactions.md#fr-001) · T007 — Resume creation after the reply is lost. Resolve the verified account against the original service, reject an expired link and return to the existing wallet.
2. [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) · [W01.12 Recovery status](../../requirements/mobile-previews/W01-12.png) · MVP · [FR-001](contracts/interactions.md#fr-001) · T009 — Try two aliases of one device, then a distinct confirmed tablet. Show which credentials gain a second recovery endpoint. Keep the others visibly uncovered.

**Status example** · “These are the same device. Choose a different one.” **Focus** · Device comparison, then per-credential recovery status.

**Exit condition SC-001** · One resumed creation resolves to one wallet. A single device cannot count as two independent endpoints.

### US2

**Choose what an app can learn or do** · [T012–T016](tasks.md#phase-4--user-story-2--choose-what-an-app-can-learn-or-do-p2) · 11 cases · MVP / Beta

After T012, pair T013 with T014. Rejoin at T015. Keep separate observations for the view at T014 and the flow at T016.

1. [W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) · [W02.10 Choose what to share](../../requirements/mobile-previews/W02-10.png) · Beta · [FR-002](contracts/interactions.md#fr-002) · T013 — Review the requester, purpose, required and optional claims and any issuer disclosed. Remove an optional field. If minimization fails, stop for a fresh decision.
2. [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · [W02.7 Authorities](../../requirements/mobile-previews/W02-07.png) · MVP · [FR-002](contracts/interactions.md#fr-002) · T013 — Compare the one-time receipt with a later ongoing request. Refuse unsupported claims. Identify the missing grant without implying that a signature proves human presence.

**Status example** · “Shared once. No ongoing access granted.” **Focus** · Redacted receipt and a separate authority review.

**Exit condition SC-002** · A one-time disclosure creates zero continuing grants. The holder can identify every included claim before approval.

### US3

**Move eligible passkeys without losing a working login** · [T017–T020](tasks.md#phase-5--user-story-3--move-eligible-passkeys-without-losing-a-working-login-p3) · 15 cases · MVP / Beta / Future

After T016, pair T017 with T018. Rejoin at T019. Keep separate observations for the view at T018 and the flow at T020.

1. [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [W03.2 Choose a passkey](../../requirements/mobile-previews/W03-02.png) · Beta · [FR-003](contracts/interactions.md#fr-003) · T017 — Exclude a device-bound credential before exchange and offer site enrollment. Review only eligible entries with the intended recipient.
2. [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) · [W03.10 Check sign-in](../../requirements/mobile-previews/W03-10.png) · Beta · [FR-003](contracts/interactions.md#fr-003) · T017 — Interrupt a transfer with one confirmed and one unresolved result. Recheck just the latter. Keep originals until destination use is verified and removal is explicitly chosen.

**Status example** · “Transfer incomplete. Original credentials retained.” **Focus** · Per-credential outcomes and the unresolved entry.

**Exit condition SC-003** · Every selected credential has a separate outcome. Zero originals retire before verified destination use and an explicit removal choice.

## Reconcile and pass on

For these routes, an earlier mock result leaves the joint check open. At the later step use both sides on compatible revisions.

| From | Return or additional check | Recheck at | Required result |
| --- | --- | --- | --- |
| [W01.13](../../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) · MVP | openPass X01.1 · MVP | openPass 013 | Account confirmation cannot link a credential or sign in. |

Supply only the confirmed result to each receiver. Withhold it if stale or unresolved. The receiver must recheck its own scope.

| Result here | Receiving story | Interruption to check together |
| --- | --- | --- |
| US2 T013 [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) | [027](../027-mobile-agent-management/delivery-handoff.md#us1) US1 T005 [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) | Offer custody evidence for the wrong purpose. Refuse the assignment and show the missing accountable holder. |
| US2 T013 [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) | [029](../029-mobile-agent-oversight/delivery-handoff.md#us1) US1 T009 [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) | Present two keys belonging to one person. Count one holder and leave the second approval outstanding. |
| US1 T010 [W01-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) | openPass 013 US1 T005 X01-13 | Combine an unsupported lookup version with a valid wallet account. Report unavailability and forbid both a negative inference and automatic linking. |

**After the last story** · [T021](delivery-plan.md#feature-close) · pytest. Recover two eligible copies and one device-bound example with an interrupted transfer. Compare holder consent, recovery coverage and site exposure independently. The offline reference cannot qualify an Android provider.

**Evidence to request** · Record wallet and endpoint aliases, coverage by credential, exact disclosure purpose, expiry and transfer disposition. Never retain private keys, full claims or recovery material. Preserve the original where destination evidence is missing.

[Evidence limits](delivery-readiness.md#evidence-limits) · [Full acceptance map](acceptance.md) · [Proposed interactions](contracts/interactions.md) · [Tasks](tasks.md) · [Walkthrough](quickstart.md#fictional-walkthrough)
