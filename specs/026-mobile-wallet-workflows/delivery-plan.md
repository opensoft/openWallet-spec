# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Delivery plan approved by Brett · 2026-12-28 · Design and specification only**

[Combined plan](../../requirements/mobile-delivery-plan.md#delivery-order) · [Approved baseline](delivery-baseline.md) · [Spec Kit plan](plan.md) · [Task order](tasks.md#dependencies-and-execution-order) · [Acceptance](acceptance.md) · [Walkthrough](quickstart.md#fictional-walkthrough)

**First outcome** · Resolve a wallet and show which credentials can actually be recovered on another endpoint.

21 open tasks · 3 story increments · 38 primary scenarios · 54 original previews (34 / 16 / 4 in MVP / Beta / Future order)

## Entry

Start independently of openPass with a fictional holder, issuer and two endpoint records. Keep the offline service demonstration separate from mobile enrollment and provider qualification.

Before implementation, identify the delivery owner and selected scope, record exclusions and obtain product and security review. The checks in [OpenSpec 3.1, 3.2, 3.3](../../openspec/changes/define-mobile-wallet-workflows/tasks.md#3-prepare-a-separate-implementation-handoff) remain open. A design example may use a fictional result. The corresponding integration stays unconfirmed until the owning service supplies current evidence.

## Delivery sequence

Start US1 with [T001](tasks.md#phase-1--setup) then [T002](tasks.md#phase-2--foundational-prerequisites). Bind every verification and consent to one holder, tenant, enrolled endpoint, purpose and request. Drop superseded callbacks and prove that control of a key cannot substitute for a claim, human presence or continuing authority.

### US1 · Recognize the wallet and prepare a second device

[T003–T011](tasks.md#phase-3--user-story-1--recognize-the-wallet-and-prepare-a-second-device-p1) · 12 primary cases · [FR-001](acceptance.md#fr-001)

Retry creation under the original holder. Compare independent enrolled endpoints and keep the optional openPass connection separate.

**Exit condition SC-001** · One resumed creation resolves to one wallet. A single device cannot count as two independent endpoints.

**Check together** · [W01-05 · Resolve the wallet before creation](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) · [W01-11 · Compare distinct recovery devices](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices)

### US2 · Choose what an app can learn or do

[T012–T016](tasks.md#phase-4--user-story-2--choose-what-an-app-can-learn-or-do-p2) · 11 primary cases · [FR-002](acceptance.md#fr-002)

Preview each requested claim and require a separate choice for continuing authority. Do not reuse a disclosure as a grant.

**Exit condition SC-002** · A one-time disclosure creates zero continuing grants. The holder can identify every included claim before approval.

**Check together** · [W02-08 · Minimize a disclosure](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) · [W02-11 · Keep custody evidence in scope](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope)

### US3 · Move eligible passkeys without losing a working login

[T017–T020](tasks.md#phase-5--user-story-3--move-eligible-passkeys-without-losing-a-working-login-p3) · 15 primary cases · [FR-003](acceptance.md#fr-003)

Check each credential and recipient endpoint. Require verified destination use and a separate retirement choice before removing the original.

**Exit condition SC-003** · Every selected credential has a separate outcome. Zero originals retire before verified destination use and an explicit removal choice.

**Check together** · [W03-12 · Respect original backup eligibility](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [W03-13 · Reconcile a partial transfer](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer)

## Work order

Follow the stories in order. The minimum inputs below apply to isolated exercises only. Each pair may overlap after its prerequisite. Both tasks must finish before the next task.

| Story | Minimum inputs | After | Eligible pair | Rejoin at | Route tiers |
| --- | --- | --- | --- | --- | --- |
| US1 | Foundation only | T006 | T007 + T008 | T009 | MVP |
| US2 | US1 | T012 | T013 + T014 | T015 | MVP / Beta |
| US3 | US1 | T016 | T017 + T018 | T019 | MVP / Beta / Future |

[Task sequence and checks](../../requirements/mobile-delivery-planning/work-order.csv) · [Original tiers and case owners](../../requirements/mobile-delivery-planning/routes.csv) · [Scope rules](../../requirements/mobile-delivery-plan.md#d03)

## Cross-feature returns

Revisit these surfaces when both sides are available. A simulated return leaves integrated acceptance open. The step numbers below identify where to perform that check.

| Route or surface | Recheck at | Required result |
| --- | --- | --- |
| [W01.13 → X01.1](../../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) | 14 · 013 | Account confirmation cannot link a credential or sign in. |

## Shared changes and checks

The 22 planned source paths are absent from the approved code pin and have no shared editing order across features. Keep the proposed Python reference scope and feature-numbered test names. A passing reference check would leave native client and provider evidence open. See the [approved file list](../../requirements/mobile-delivery/paths.csv).

## Feature close

After all stories, use [T021](tasks.md#phase-6--polish-and-cross-cutting-concerns) for the combined check. Recover two eligible copies and one device-bound example with an interrupted transfer. Compare holder consent, recovery coverage and site exposure independently. The offline reference cannot qualify an Android provider.

**If interrupted** · Keep working originals. Reconcile the per-credential outcomes before retrying and route ineligible credentials to separate site enrollment.

**Evidence to retain** · Record wallet and endpoint aliases, coverage by credential, exact disclosure purpose, expiry and transfer disposition. Never retain private keys, full claims or recovery material. Preserve the original where destination evidence is missing.

## Downstream use

These examples connect the receiving checks to this feature. They do not replace the full acceptance map.

| Receiver | Provide evidence for | Recheck with |
| --- | --- | --- |
| [027](../027-mobile-agent-management/delivery-plan.md) | [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · T013 | [W04-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-07-establish-accountability) · T005 |
| [029](../029-mobile-agent-oversight/delivery-plan.md) | [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · T013 | [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · T009 |
| openPass 013 | [W01-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · T010 | openPass X01-13 · T005 |
