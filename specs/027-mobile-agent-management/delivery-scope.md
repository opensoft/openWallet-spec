# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Scope approved by Brett · 2026-12-28 · Design and specification only**

[Scope guide](../../requirements/mobile-delivery-scope.md) · [Approved handoff](delivery-handoff.md) · [Open decisions](delivery-readiness.md#open-decisions) · [Contracts](contracts/interactions.md) · [Task list](tasks.md)

Model a single accountable agent with verified composition, explicit human issuance and no permissions at creation.

**Review boundary** · Require an eligible holder and current declaration. Keep issuer, custodian and broker distinct. A wallet alone cannot enable a human login or child grant.

**Interruption to preserve** · Withdraw composition evidence, then confirm drift. Deny use while unknown and invalidate the affected chain on confirmed change.

<a id="proposed-scope"></a>

## Approved scope

Counts are preview and case combinations. Clients overlap. First and Next are separate sets of rows. A limit covers only a restraint, refusal or safe return. Defer keeps the original requirement outside both groups.

| Group | Behavior | Limit | Out | Clients and applicable rows |
| --- | --- | --- | --- | --- |
| First | 46 | 8 | 0 | Wallet reference 54 |
| Next | 6 | 0 | 0 | Wallet reference 6 |
| Defer | 0 | 0 | 75 | None |

[Rows](../../requirements/mobile-delivery-scope/selection.csv) · [Cases](../../requirements/mobile-delivery-scope/cases.csv) · [Task effects](../../requirements/mobile-delivery-scope/tasks.csv) · [Dependencies](../../requirements/mobile-delivery-scope/dependencies.csv) · [Returns](../../requirements/mobile-delivery-scope/returns.csv)

Filter the selection table by case feature `027-mobile-agent-management`. The lists below identify source previews. A preview can occur in several groups because different actions at the same surface have different scope. Use the row ID to identify the exact decision.

## Story decisions

### [US1 · Register a verified agent once](delivery-handoff.md#us1)

Register once, review individual grants and stop on drift. Add verified stewardship transfer in Next. Only show the boundary of an unavailable broker.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 41 | W04.1–W04.6, W04.8–W04.13, W04.15, W04.17–W04.19 |
| Next | 6 | W04.7, W04.16–W04.18 |
| Defer | 3 | W04.14 |

**Limits only on the indicated rows** · [W04-10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-10-trace-a-linked-request), [W04-14](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision)

**Example** · First · [W04-01 Verify agent identity](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-01-verify-agent-identity) · W04.1 MVP · rule T005, view T006, flow T009, close T021. Verify one agent and holder. Issue a distinct bounded grant only after registration. Stop on drift.

### [US2 · See the actual effect of a group change](delivery-handoff.md#us2)

Keep the individual directory, effective restrictions and re-verification. No new groups, group edits or policy changes. An existing restriction cannot be bypassed.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 13 | W05.1–W05.3, W05.11–W05.12, W05.19 |
| Defer | 30 | W05.4–W05.10, W05.13–W05.18 |

**Limits only on the indicated rows** · [W05-04](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-04-suspend-selectively), [W05-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-08-compare-a-policy-revision), [W05-09](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-09-explain-a-refused-export), [W05-11](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-11-lift-a-hold-safely), [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift)

**Example** · First · [W05-01 Navigate a large directory](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-01-navigate-a-large-directory) · W05.1 MVP · rule T011, view T012, flow T014, close T021. Verify one agent and holder. Issue a distinct bounded grant only after registration. Stop on drift.

### [US3 · Delegate a narrower task](delivery-handoff.md#us3)

Defer all W06 subagent delegation, including the two routes to MVP approval views. Denial fixtures in 029 cannot create a child.

| Group | Rows | Source previews |
| --- | --- | --- |
| Defer | 42 | W06.1–W06.16 |

**Example** · Defer · [W06-01 Assign a child](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-01-assign-a-child) · W06.1 Future · rule T016, view T017, flow T020, close T021. Keep Future scope separate. No group policy change or child delegation.

## Dependencies

The labels compare the original producer and receiving examples across all their routes. The second comparison includes First and Next. Even a paired example still requires evidence.

| From | Examples | First | Through Next | Consequence |
| --- | --- | --- | --- | --- |
| 026 | W02-11 → W04-07 | Partial | Paired | First may reject custody evidence for the wrong purpose. Recheck offer and disclosure surfaces separately in Next. |

**Later consumers** · 028 via W04-13, 029 via W06-12, 013 via W04-14. Only a matching confirmed result can satisfy the receiving check.

**Joint checks** · Verify the original route and return on compatible revisions. An additional check can belong to a different case owner on the same surface.

| Source | Destination | Last feature | Required result |
| --- | --- | --- | --- |
| W06.7 | W12.1 | 029 | A pending request grants no child authority. |
| W06.9 | W12.14 | 029 | Only the matching reviewer decision can deny the request. |

## Task impact

The selected rows touch the tasks below. A task can contain out-of-scope work. Include only the named branches and their safeguards. Preserve the approved task order and review any gap before implementation. A close task is a regression obligation.

| Group | Task references | Affected |
| --- | --- | --- |
| First | T001–T014, T021 | 15 |
| Next additions and repeats | T001–T007, T009, T021 | 9 |
| Outside both | T015–T020 | 6 |

**Reconcile before use** · The nearest local tasks are comparison points. They do not replace a required input. Confirm a narrower check for each gap or hold the affected result. A missing partner cannot run in parallel.

| Scope | At | Outside scope | Nearest local tasks | File to compare or action |
| --- | --- | --- | --- | --- |
| First | T021 | 027/T020 | 027/T014 | Check omitted input |
| Through Next | T021 | 027/T020 | 027/T014 | Check omitted input |

## Decision status

Brett approved this scope on 2026-12-28 as part of [DS01–DS06](../../requirements/mobile-delivery-scope.md#approved-decisions) for design and specification only. No person, build or delivery revision is assigned. [3.1](../../openspec/changes/define-mobile-agent-management/tasks.md), [3.2](../../openspec/changes/define-mobile-agent-management/tasks.md), [3.3](../../openspec/changes/define-mobile-agent-management/tasks.md) remain open. Keep the [decision template](../../requirements/mobile-delivery-handoff/record.md) blank until a separate authorized review. Implementation, product testing and release remain on hold.
