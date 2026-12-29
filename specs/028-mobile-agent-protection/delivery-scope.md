# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Scope approved by Brett · 2026-12-28 · Design and specification only**

[Scope guide](../../requirements/mobile-delivery-scope.md) · [Approved handoff](delivery-handoff.md) · [Open decisions](delivery-readiness.md#open-decisions) · [Contracts](contracts/interactions.md) · [Task list](tasks.md)

Contain a named agent and independently track old-key retirement. Prioritize stopping exposure over management automation.

**Review boundary** · Require a named affected branch, matching policy and live verifier. Keep linked credential approval and automatic policy activation out. Remote results remain unknown until confirmed.

**Interruption to preserve** · After a single successful switch, lose the retirement reply. Recheck only the old version and do not extend an expired key.

<a id="proposed-scope"></a>

## Approved scope

Counts are preview and case combinations. Clients overlap. First and Next are separate sets of rows. A limit covers only a restraint, refusal or safe return. Defer keeps the original requirement outside both groups.

| Group | Behavior | Limit | Out | Clients and applicable rows |
| --- | --- | --- | --- | --- |
| First | 56 | 0 | 0 | Wallet reference 56 |
| Next | 49 | 0 | 0 | Wallet reference 49 |
| Defer | 0 | 0 | 62 | None |

[Rows](../../requirements/mobile-delivery-scope/selection.csv) · [Cases](../../requirements/mobile-delivery-scope/cases.csv) · [Task effects](../../requirements/mobile-delivery-scope/tasks.csv) · [Dependencies](../../requirements/mobile-delivery-scope/dependencies.csv) · [Returns](../../requirements/mobile-delivery-scope/returns.csv)

Filter the selection table by case feature `028-mobile-agent-protection`. The lists below identify source previews. A preview can occur in several groups because different actions at the same surface have different scope. Use the row ID to identify the exact decision.

## Story decisions

### [US1 · Contain the affected branch](delivery-handoff.md#us1)

First handles containment, unresolved provider effects and individual recovery. Add risk triage and manual follow-up in Next. Count each visible agent once.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 32 | W10.1–W10.5, W10.7–W10.8, W10.10–W10.12, W10.14, W10.17 |
| Next | 42 | W07.1, W07.3–W07.12, W07.15–W07.16 · W10.6, W10.13, W10.15–W10.16 |
| Defer | 10 | W07.2, W07.13–W07.14 · W10.9 |

**Example** · First · [W10-01 Contain a branch](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-01-contain-a-branch) · W10.1 MVP · rule T007, view T006, flow T009, close T020. Contain a named agent and verify manual key cutover and retirement separately. Never auto-resume children.

### [US2 · Preview a policy before enforcing it](delivery-handoff.md#us2)

Defer policy authoring and enforcement. A manual decision still requires the existing current policy and its vocabulary.

| Group | Rows | Source previews |
| --- | --- | --- |
| Defer | 43 | W08.1–W08.18 |

**Example** · Defer · [W08-01 Draft a rule](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-01-draft-a-rule) · W08.1 Future · rule T011, view T012, flow T014, close T020. Keep Future scope separate. No policy activation or automatic rotation.

### [US3 · Replace a credential without switching twice](delivery-handoff.md#us3)

First selects manual wallet signing-key cutover and retirement. Next adds expiry review and escalation. No linked openPass custody or automatic switch.

| Group | Rows | Source previews |
| --- | --- | --- |
| First | 24 | W09.6–W09.7, W09.9–W09.13, W09.15–W09.16 |
| Next | 7 | W09.1–W09.2, W09.14 |
| Defer | 9 | W09.3–W09.5, W09.8 |

**Example** · First · [W09-01 Plan rotation](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-01-plan-rotation) · W09.6 MVP · rule T016, view T017, flow T019, close T020. Contain a named agent and verify manual key cutover and retirement separately. Never auto-resume children.

## Dependencies

The labels compare the original producer and receiving examples across all their routes. The second comparison includes First and Next. Even a paired example still requires evidence.

| From | Examples | First | Through Next | Consequence |
| --- | --- | --- | --- | --- |
| 027 | W04-13 → W10-11 | Partial | Paired | Verify drift before marking revocation. Distinguish unconfirmed provider effects from local containment. |

**Later consumers** · 029 via W10-11, 013 via W10-05. Only a matching confirmed result can satisfy the receiving check.

**Joint checks** · Verify the original route and return on compatible revisions. An additional check can belong to a different case owner on the same surface.

| Source | Destination | Last feature | Required result |
| --- | --- | --- | --- |
| W08.10 | W13.1 | 029 | Scheduling a review does not change grant validity. |

## Task impact

The selected rows touch the tasks below. A task can contain out-of-scope work. Include only the named branches and their safeguards. Preserve the approved task order and review any gap before implementation. A close task is a regression obligation.

| Group | Task references | Affected |
| --- | --- | --- |
| First | T001–T004, T006–T009, T015–T020 | 14 |
| Next additions and repeats | T001–T009, T015–T020 | 15 |
| Outside both | T010–T014 | 5 |

**Reconcile before use** · The nearest local tasks are comparison points. They do not replace a required input. Confirm a narrower check for each gap or hold the affected result. A missing partner cannot run in parallel.

| Scope | At | Outside scope | Nearest local tasks | File to compare or action |
| --- | --- | --- | --- | --- |
| First | T006 | 028/T005 | 028/T004 | Check omitted input |
| First | T007 | 028/T005 | 028/T004 028/T006 | Check omitted input |
| First | T015 | 028/T014 | 028/T009 | Check omitted input |
| Through Next | T015 | 028/T014 | 028/T009 | Check omitted input |

## Decision status

Brett approved this scope on 2026-12-28 as part of [DS01–DS06](../../requirements/mobile-delivery-scope.md#approved-decisions) for design and specification only. No person, build or delivery revision is assigned. [3.1](../../openspec/changes/define-mobile-agent-protection/tasks.md), [3.2](../../openspec/changes/define-mobile-agent-protection/tasks.md), [3.3](../../openspec/changes/define-mobile-agent-protection/tasks.md) remain open. Keep the [decision template](../../requirements/mobile-delivery-handoff/record.md) blank until a separate authorized review. Implementation, product testing and release remain on hold.
