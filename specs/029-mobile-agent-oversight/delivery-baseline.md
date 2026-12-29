# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Delivery baseline approved by Brett · 2026-12-28 · Design and specification only**

[Combined approval](../../requirements/mobile-delivery-baseline.md) · [Readiness](readiness.md) · [Adopted design](../../openspec/changes/define-mobile-agent-oversight/design.md) · [Plan](plan.md) · [Task coverage](tasks.md#acceptance-coverage)

**Predecessors** · [026](../026-mobile-wallet-workflows/delivery-baseline.md), [027](../027-mobile-agent-management/delivery-baseline.md), [028](../028-mobile-agent-protection/delivery-baseline.md)

**Approved decisions** · [B01](../../requirements/mobile-delivery-baseline.md#b01) · [B05](../../requirements/mobile-delivery-baseline.md#b05) · [B06](../../requirements/mobile-delivery-baseline.md#b06)

## Check current authority again at use

The wallet core attributes each exercise to the acting key. Count distinct holders separately from their keys. Recheck the reviewer, grant chain, expiry, live balance and containment from 028. A pending broker choice, signed approval or audit record alone cannot admit an operation.

Two keys held by one person satisfy only one holder slot. Competing requests can spend the last shared use once. On reassignment extend no grant. Record the bounded result, chain and outstanding downstream outcomes separately. Pass only the exact admitted operation and current evidence to 013.

## Comparison sources

`openWallet 8be8a2a6af12` · `code 6fb72ed4c820` · `spec 878293fb3ed8`

| Role | Revision | Document and line | Rule |
| --- | --- | --- | --- |
| Spec pin | `openWallet-spec@878293fb3e` | `openspec/specs/openxwallet/spec.md#L137` | Every exercise is key-attributed |
| Spec pin | `openWallet-spec@878293fb3e` | `openspec/specs/openxwallet/spec.md#L204` | Distinct-holder constraints are expressible |
| Spec pin | `openWallet-spec@878293fb3e` | `openspec/specs/openxwallet/spec.md#L78` | Use requires proof of possession, not presentation |

Line numbers refer to the recorded Git objects. The [reference table](../../requirements/mobile-delivery-baseline.md#reference-revisions) distinguishes pinned material, later proposals and separate branches.

## Acceptance impact

| Case | Review point | Contract | Story | Task |
| --- | --- | --- | --- | --- |
| [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) | Spend a shared limit once | [FR-001](contracts/interactions.md#fr-001) | US1 | [T006](tasks.md#acceptance-coverage) |
| [W12-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-07-separate-assignment-from-authority) | Separate assignment from authority | [FR-002](contracts/interactions.md#fr-002) | US1 | [T008](tasks.md#acceptance-coverage) |
| [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) | Prevent duplicate holder approval | [FR-002](contracts/interactions.md#fr-002) | US1 | [T009](tasks.md#acceptance-coverage) |
| [W12-15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) | Show the result from both authorities | [FR-002](contracts/interactions.md#fr-002) | US1 | [T009](tasks.md#acceptance-coverage) |
| [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) | Retain independent outcomes | [FR-004](contracts/interactions.md#fr-004) | US3 | [T016](tasks.md#acceptance-coverage) |

These examples identify where the comparison matters. The [full case list](../../requirements/mobile-delivery/cases.csv) retains all 46 cases for 029-mobile-agent-oversight in their approved stories. All 20 tasks remain open, including the two initial tasks and the final cross-cutting check.

| Story | Scope | Tasks | Cases |
| --- | --- | --- | --- |
| US1 | Decide one bounded request | T003–T010 | 25 |
| US2 | Review grants without extending them | T011–T015 | 11 |
| US3 | Reconstruct a task after an incident | T016–T019 | 10 |

## Planned files

The code pin contains 0 of 21 proposed source paths. The remaining 21 source paths and all 14 test paths are absent. Other mobile features also name 0 of these source paths. The [file list](../../requirements/mobile-delivery/paths.csv) records every task and shared path in order.

No planned path coincides with a change on the Android provider branch. Wallet-local examples and the debug build supply no mobile packaging or platform acceptance. Keep the feature-numbered tests in the approved order.

A matching path calls for comparing the eventual file contents before editing. It provides no evidence that a story has shipped or a check has run. Retain the [approved conditions](readiness.md#evidence-from-predecessors) and review any changed input before delivery.
