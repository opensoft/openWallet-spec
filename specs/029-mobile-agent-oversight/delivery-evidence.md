# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Evidence plan approved by Brett · 2026-12-28 · Design and specification only**

[Evidence guide](../../requirements/mobile-delivery-evidence.md) · [Approved scope](delivery-scope.md) · [Dependency decisions](delivery-dependencies.md) · [Examples](delivery-handoff.md) · [Criteria](acceptance.md) · [Tasks](tasks.md)

**Fictional setup** · Use a direct request, two keys for one holder, an eligible reviewer and an uncertain external outcome. Existing ancestry can illustrate refusal only.

**Sources to check** · Match the original request with holder, current allowance, policy and independent review records. Preserve admission and subsequent containment as separate events.

## Evidence by scope

| Review | Cases touched | Route and case rows | Behavior | Safeguards | Client observations |
| --- | --- | --- | --- | --- | --- |
| First | 30 | 93 | 71 | 22 | 93 |
| Through Next | 40 | 129 | 103 | 26 | 129 |

| Client | First | Next additions | Required distinction |
| --- | --- | --- | --- |
| REF | 93 | 36 | Use isolated reference state. No installed provider, mobile package or platform claim. |

## Story observations

Counts below use original route and case rows before separating clients. Each linked example illustrates one selected row. Follow every applicable condition in [cases.csv](../../requirements/mobile-delivery-evidence/cases.csv) within the exact [client boundary](../../requirements/mobile-delivery-evidence/observations.csv). The full story title can include excluded work.

### US1 · Decide one bounded request

**First** · 59 behavior · [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) on W12.11 and 17 limit · [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) on W11.5 · **Next additions** · 2 behavior · [W11-03](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-03-end-access) on W11.16

**Record** · Match the direct request, current holder and independent decisions to one bounded result. Count two keys of one holder once. **Interruption** · Change authority or expire the request at confirmation. No unapproved use or repeated debit. Use fictional child or broker cases for refusal only.

No child admission, live shared budget or broker sign-in. Review T006, T007, T008, T009, T010 for REF only where the row matches.

### US2 · Review grants without extending them

**First** · — · **Next additions** · 14 behavior · [W13-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) on W13.8 and 4 limit · [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) on W13.8

**Record** · Compare each manually reviewed grant with its current reviewer, deadline and disposition. **Interruption** · Remove reviewer eligibility or let one grant expire during confirmation. Preserve prior valid outcomes and isolate unresolved grants.

No automatic schedule, reassignment or extension. Review T012, T013, T014, T015 for REF only where the row matches.

### US3 · Reconstruct a task after an incident

**First** · 12 behavior · [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) on W14.11 and 5 limit · [W14-01](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-01-trace-a-delegated-task) on W14.1 · **Next additions** · 16 behavior · [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) on W14.9

**Record** · Match the original acting key alias, holder, authority and redacted result to one admission. Add incident follow-up separately in Next. **Interruption** · Withhold delivery evidence and add a later hold. Preserve original chronology and distinguish unknown delivery from a zero result.

No raw audit records or repeated delivery. Review T016, T017, T018, T019 for REF only where the row matches.

## Dependencies and returns

| From | Producer → entry → joint case | First / through Next | Required comparison |
| --- | --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-evidence.md) | W02-11 → W12-13 → W12-13 | Partial / Partial | Use two keys for the same fictional holder to reject a duplicate. Keep the Future subagent return separate. |
| [027](../027-mobile-agent-management/delivery-evidence.md) | W06-12 → W11-10 → W11-10 | Absent / Absent | Permit no new child delegation. Retain a negative parent check with fictional inputs only. No live shared-budget claim. |
| [028](../028-mobile-agent-protection/delivery-evidence.md) | W10-11 → W11-02 → W14-10 | Partial / Partial | Keep a held branch blocked. Separate the original bounded result from later provider follow-up. |

**Return records** · W06.7 → W12.1 (027 to 029), W06.9 → W12.14 (027 to 029), W08.10 → W13.1 (028 to 029), W12.3 → W05.2 (029 to 029), W12.5 → W05.3 (029 to 029), W12.9 → X02.3 (029 to 013). Check both the original and stale return. The originating product holds the plan.

Use [joint.csv](../../requirements/mobile-delivery-evidence/joint.csv) for separate entry, client and authority results. A local return leaves the joint outcome open. Revisit earlier records if permissions, operation or revision change.

## Required comparisons

| Review | Tasks | Distinct TS / browser / Python paths | Direct decisions | Earlier decisions to repeat | File transitions in scope |
| --- | --- | --- | --- | --- | --- |
| First | 15 | 0 / 0 / 10 | F029-T016, F029-T017 | — | 0 |
| Through Next | 20 | 0 / 0 / 14 | — | T016, T017 | 0 |

Trace each [task](../../requirements/mobile-delivery-evidence/checks.csv) to its retained predecessors and peer, including inherited restrictions. For each [recheck](../../requirements/mobile-delivery-evidence/rechecks.csv), compare the accepted input and receiving revision. Keep earlier results separate. A missing original result prevents credit for the dependent effect.

## Review status

| Open item | Timing | Proposed reviewer |
| --- | --- | --- |
| [3.1](../../openspec/changes/define-mobile-agent-oversight/tasks.md) | Scope review | Product and design reviewers |
| [3.2](../../openspec/changes/define-mobile-agent-oversight/tasks.md) | Before implementation | Delivery owner to be named |
| [3.3](../../openspec/changes/define-mobile-agent-oversight/tasks.md) | Before implementation | Product and security reviewers |

Brett approved this evidence plan on 2026-12-28 under [EP01–EP06](../../requirements/mobile-delivery-evidence.md#approved-decisions) for design and specification only. Preserve every [open obligation](../../requirements/mobile-delivery-evidence/reviews.csv). No candidate, owner or product result is recorded. Keep the [observation worksheet](../../requirements/mobile-delivery-evidence/observation.md) blank.

Previous [028](../028-mobile-agent-protection/delivery-evidence.md) · Next feature openPass 013
