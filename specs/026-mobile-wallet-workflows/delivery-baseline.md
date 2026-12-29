# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Delivery baseline approved by Brett · 2026-12-28 · Design and specification only**

[Combined approval](../../requirements/mobile-delivery-baseline.md) · [Readiness](readiness.md) · [Adopted design](../../openspec/changes/define-mobile-wallet-workflows/design.md) · [Plan](plan.md) · [Task coverage](tasks.md#acceptance-coverage)

**Predecessors** · Independent start

**Approved decisions** · [B01](../../requirements/mobile-delivery-baseline.md#b01) · [B05](../../requirements/mobile-delivery-baseline.md#b05) · [B06](../../requirements/mobile-delivery-baseline.md#b06)

## Separate wallet recovery, lookup and use

Retain 017 as an offline precedent. Keep both provider and lookup proposals on top of the wallet spec pin. A read-only lookup can require selection in openWallet. It cannot link, invoke, copy or retire a credential. A trusted openPass phone supplies no wallet enrollment. A one-time claim disclosure creates no continuing grant.

Count independent enrolled endpoints for each credential. A device-bound credential stays ineligible for transfer. On partial exchange preserve each result and the original until verified destination use and explicit removal. Without an authenticated current lookup, report unavailable or expired according to cause. Never infer a verified negative.

## Comparison sources

`openWallet 8be8a2a6af12` · `code 6fb72ed4c820` · `spec 878293fb3ed8`

| Role | Revision | Document and line | Rule |
| --- | --- | --- | --- |
| Wallet proposal | `openWallet-spec@f32c695d6c` | `openspec/changes/add-openwallet-passkey-provider/specs/openwallet-passkey-provider/spec.md#L36` | Holder-controlled sync, sharing, and transfer |
| Wallet proposal | `openWallet-spec@f32c695d6c` | `openspec/changes/add-openwallet-passkey-provider/specs/openwallet-passkey-provider/spec.md#L79` | Replace a passkey after a verified site sign-in |
| Wallet proposal | `openWallet-spec@f32c695d6c` | `openspec/changes/add-openwallet-passkey-lookup/specs/openwallet-passkey-lookup/spec.md#L7` | Scoped wallet passkey lookup |

Line numbers refer to the recorded Git objects. The [reference table](../../requirements/mobile-delivery-baseline.md#reference-revisions) distinguishes pinned material, later proposals and separate branches.

## Acceptance impact

| Case | Review point | Contract | Story | Task |
| --- | --- | --- | --- | --- |
| [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) | Compare distinct recovery devices | [FR-001](contracts/interactions.md#fr-001) | US1 | [T009](tasks.md#acceptance-coverage) |
| [W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) | Minimize a disclosure | [FR-002](contracts/interactions.md#fr-002) | US2 | [T013](tasks.md#acceptance-coverage) |
| [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) | Respect original backup eligibility | [FR-003](contracts/interactions.md#fr-003) | US3 | [T017](tasks.md#acceptance-coverage) |
| [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) | Reconcile a partial transfer | [FR-003](contracts/interactions.md#fr-003) | US3 | [T017](tasks.md#acceptance-coverage) |
| [W03-15](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference) | Retire a replaced reference | [FR-003](contracts/interactions.md#fr-003) | US3 | [T019](tasks.md#acceptance-coverage) |

These examples identify where the comparison matters. The [full case list](../../requirements/mobile-delivery/cases.csv) retains all 38 cases for 026-mobile-wallet-workflows in their approved stories. All 21 tasks remain open, including the two initial tasks and the final cross-cutting check.

| Story | Scope | Tasks | Cases |
| --- | --- | --- | --- |
| US1 | Recognize the wallet and prepare a second device | T003–T011 | 12 |
| US2 | Choose what an app can learn or do | T012–T016 | 11 |
| US3 | Move eligible passkeys without losing a working login | T017–T020 | 15 |

## Planned files

The code pin contains 0 of 22 proposed source paths. The remaining 22 source paths and all 14 test paths are absent. Other mobile features also name 0 of these source paths. The [file list](../../requirements/mobile-delivery/paths.csv) records every task and shared path in order.

No planned path coincides with a change on the Android provider branch. Wallet-local examples and the debug build supply no mobile packaging or platform acceptance. Keep the feature-numbered tests in the approved order.

A matching path calls for comparing the eventual file contents before editing. It provides no evidence that a story has shipped or a check has run. Retain the [approved conditions](readiness.md#evidence-from-predecessors) and review any changed input before delivery.
