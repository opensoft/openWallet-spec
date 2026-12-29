# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Scope approved by Brett · 2026-12-28 · Design and specification only**

[Scope guide](../../requirements/mobile-delivery-scope.md) · [Approved handoff](delivery-handoff.md) · [Open decisions](delivery-readiness.md#open-decisions) · [Contracts](contracts/interactions.md) · [Task list](tasks.md)

Model one holder and independently recoverable credentials. Use fictional endpoint records at the wallet service boundary, with no dependency on openPass.

**Review boundary** · Verify issuer, purpose, holder, endpoint independence and per-credential eligibility. The source-only service cannot establish installed provider support. Cross-product consent stays conditional on 013.

**Interruption to preserve** · Compare two aliases of one phone with an independent tablet. Only credentials actually protected at two eligible endpoints count.

<a id="proposed-scope"></a>

## Approved scope

Counts are preview and case combinations. Clients overlap. First and Next are separate sets of rows. A limit covers only a restraint, refusal or safe return. Defer keeps the original requirement outside both groups.

| Group | Behavior | Limit | Out | Clients and applicable rows |
| --- | --- | --- | --- | --- |
| First | 73 | 7 | 0 | Wallet reference 80 |
| Next | 35 | 8 | 0 | Wallet reference 43 |
| Defer | 0 | 0 | 33 | None |

[Rows](../../requirements/mobile-delivery-scope/selection.csv) · [Cases](../../requirements/mobile-delivery-scope/cases.csv) · [Task effects](../../requirements/mobile-delivery-scope/tasks.csv) · [Dependencies](../../requirements/mobile-delivery-scope/dependencies.csv) · [Returns](../../requirements/mobile-delivery-scope/returns.csv)

Filter the selection table by case feature `026-mobile-wallet-workflows`. The lists below identify source previews. A preview can occur in several groups because different actions at the same surface have different scope. Use the row ID to identify the exact decision.

## Story decisions

### [US1 · Recognize the wallet and prepare a second device](delivery-handoff.md#us1)

Choose standalone setup and device comparison. Hold managed identity. First limits link responses. Next models consent with the exact selected account.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 37 | W01.1–W01.3, W01.5–W01.18 |
| Next | 7 | W01.13–W01.15, W01.17 |
| Defer | 3 | W01.4–W01.5 |

**Limits only on the indicated rows** · [W01-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response)

**Example** · First · [W01-01 Create or return](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-01-create-or-return) · W01.1 MVP · rule T007, view T008, flow T011, close T021. Model one holder, distinct recovery endpoints and existing evidence. Keep custody and continuing use separate.

### [US2 · Choose what an app can learn or do](delivery-handoff.md#us2)

Inspect current authority and refusal paths first. Add a credential offer and a one-time minimized presentation in Next. Exclude organization cards and new delegation.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 14 | W02.1–W02.3, W02.7–W02.8, W02.16–W02.17 |
| Next | 15 | W02.4, W02.9–W02.12 |
| Defer | 14 | W02.5–W02.6, W02.13–W02.18 |

**Limits only on the indicated rows** · [W02-01](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-01-accept-a-credential)

**Example** · First · [W02-02 Inspect authority](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-02-inspect-authority) · W02.7 MVP · rule T013, view T014, flow T016, close T021. Model one holder, distinct recovery endpoints and existing evidence. Keep custody and continuing use separate.

### [US3 · Move eligible passkeys without losing a working login](delivery-handoff.md#us3)

Keep loss and recovery status in First. Add an eligible device move in Next. Exclude recipient sharing. Never retire a working original based on a copied record.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 29 | W03.11–W03.18 |
| Next | 21 | W03.1–W03.2, W03.7–W03.10, W03.15–W03.18 |
| Defer | 16 | W03.1–W03.6 |

**Limits only on the indicated rows** · [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility), [W03-15](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference)

**Example** · First · [W03-03 Recover after loss](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-03-recover-after-loss) · W03.11 MVP · rule T019, view T018, flow T020, close T021. Model one holder, distinct recovery endpoints and existing evidence. Keep custody and continuing use separate.

## Dependencies

Independent starting point. Holder recovery needs no openPass account or broker operation.

**Later consumers** · 027 via W02-11, 029 via W02-11, 013 via W01-12. Only a matching confirmed result can satisfy the receiving check.

**Joint checks** · Verify the original route and return on compatible revisions. An additional check can belong to a different case owner on the same surface.

| Source | Destination | Last feature | Required result |
| --- | --- | --- | --- |
| W01.13 | X01.1 | 013 | Account confirmation cannot link a credential or sign in. |

## Task impact

The selected rows touch the tasks below. A task can contain out-of-scope work. Include only the named branches and their safeguards. Preserve the approved task order and review any gap before implementation. A close task is a regression obligation.

| Group | Task references | Affected |
| --- | --- | --- |
| First | T001–T016, T018–T021 | 20 |
| Next additions and repeats | T001–T006, T008, T010–T014, T016–T021 | 18 |
| Outside both | — | 0 |

**Reconcile before use** · The nearest local tasks are comparison points. They do not replace a required input. Confirm a narrower check for each gap or hold the affected result. A missing partner cannot run in parallel.

| Scope | At | Outside scope | Nearest local tasks | File to compare or action |
| --- | --- | --- | --- | --- |
| First | T018 | 026/T017 | 026/T016 | Check omitted input |
| First | T019 | 026/T017 | 026/T016 026/T018 | Check omitted input |

## Decision status

Brett approved this scope on 2026-12-28 as part of [DS01–DS06](../../requirements/mobile-delivery-scope.md#approved-decisions) for design and specification only. No person, build or delivery revision is assigned. [3.1](../../openspec/changes/define-mobile-wallet-workflows/tasks.md), [3.2](../../openspec/changes/define-mobile-wallet-workflows/tasks.md), [3.3](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) remain open. Keep the [decision template](../../requirements/mobile-delivery-handoff/record.md) blank until a separate authorized review. Implementation, product testing and release remain on hold.
