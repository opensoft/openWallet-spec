# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Evidence plan approved by Brett · 2026-12-28 · Design and specification only**

[Evidence guide](../../requirements/mobile-delivery-evidence.md) · [Approved scope](delivery-scope.md) · [Dependency decisions](delivery-dependencies.md) · [Examples](delivery-handoff.md) · [Criteria](acceptance.md) · [Tasks](tasks.md)

**Fictional setup** · Use an affected agent, a fictional held branch and an unaffected peer. Keep the existing policy read-only and identify credential versions by alias.

**Sources to check** · Containment service, current policy consumer and credential verifier. Record local suspension, descendant decisions, enforcement and remote retirement independently. A healthy replacement cannot establish rejection of the old key.

## Evidence by scope

| Review | Cases touched | Route and case rows | Behavior | Safeguards | Client observations |
| --- | --- | --- | --- | --- | --- |
| First | 20 | 56 | 56 | 0 | 56 |
| Through Next | 34 | 105 | 105 | 0 | 105 |

| Client | First | Next additions | Required distinction |
| --- | --- | --- | --- |
| REF | 56 | 49 | Use isolated reference state. No installed provider, mobile package or platform claim. |

## Story observations

Counts below use original route and case rows before separating clients. Each linked example illustrates one selected row. Follow every applicable condition in [cases.csv](../../requirements/mobile-delivery-evidence/cases.csv) within the exact [client boundary](../../requirements/mobile-delivery-evidence/observations.csv). The full story title can include excluded work.

### US1 · Contain the affected branch

**First** · 32 behavior · [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) on W10.2 · **Next additions** · 42 behavior · [W07-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) on W07.1

**Record** · Separate local branch containment, affected descendants and provider status. In Next compare one visible count per agent and reason. **Interruption** · Time out one provider and clear the parent independently. Preserve sibling state and never infer descendant recovery.

No global success or policy publication. Review T005, T006, T007, T008, T009 for REF only where the row matches.

### US2 · Preview a policy before enforcing it

**Deferred in both scopes** · Policy authoring and activation remain deferred. Current policy is an input to individual decisions. No manual result proves monitoring or enforcement changes. No new policy or automatic enforcement.

### US3 · Replace a credential without switching twice

**First** · 24 behavior · [W09-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) on W09.11 · **Next additions** · 7 behavior · [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) on W09.14

**Record** · Compare manual cutover and old credential retirement as independent effects. In Next retain deadline and escalation status separately. **Interruption** · Lose the retirement receipt and recheck the original operation. Confirm zero repeated switches and no inferred retirement.

No credential material, automatic switching or openPass key custody. Review T016, T017, T018, T019 for REF only where the row matches.

## Dependencies and returns

| From | Producer → entry → joint case | First / through Next | Required comparison |
| --- | --- | --- | --- |
| [027](../027-mobile-agent-management/delivery-evidence.md) | W04-13 → W10-11 → W10-11 | Partial / Paired | Verify drift before marking revocation. Distinguish unconfirmed provider effects from local containment. |

**Return records** · W07.5 → W05.3 (028 to 028), W07.10 → W09.2 (028 to 028), W07.11 → W09.6 (028 to 028), W07.14 → W10.2 (028 to 028), W08.10 → W13.1 (028 to 029), W08.11 → W09.1 (028 to 028). Check both the original and stale return. The originating product holds the plan.

Use [joint.csv](../../requirements/mobile-delivery-evidence/joint.csv) for separate entry, client and authority results. A local return leaves the joint outcome open. Revisit earlier records if permissions, operation or revision change.

## Required comparisons

| Review | Tasks | Distinct TS / browser / Python paths | Direct decisions | Earlier decisions to repeat | File transitions in scope |
| --- | --- | --- | --- | --- | --- |
| First | 14 | 0 / 0 / 11 | F028-T006, F028-T007, F028-T015 | — | 0 |
| Through Next | 15 | 0 / 0 / 11 | N028-T015 | T006, T007 | 0 |

Trace each [task](../../requirements/mobile-delivery-evidence/checks.csv) to its retained predecessors and peer, including inherited restrictions. For each [recheck](../../requirements/mobile-delivery-evidence/rechecks.csv), compare the accepted input and receiving revision. Keep earlier results separate. A missing original result prevents credit for the dependent effect.

## Review status

| Open item | Timing | Proposed reviewer |
| --- | --- | --- |
| [3.1](../../openspec/changes/define-mobile-agent-protection/tasks.md) | Scope review | Product and design reviewers |
| [3.2](../../openspec/changes/define-mobile-agent-protection/tasks.md) | Before implementation | Delivery owner to be named |
| [3.3](../../openspec/changes/define-mobile-agent-protection/tasks.md) | Before implementation | Product and security reviewers |

Brett approved this evidence plan on 2026-12-28 under [EP01–EP06](../../requirements/mobile-delivery-evidence.md#approved-decisions) for design and specification only. Preserve every [open obligation](../../requirements/mobile-delivery-evidence/reviews.csv). No candidate, owner or product result is recorded. Keep the [observation worksheet](../../requirements/mobile-delivery-evidence/observation.md) blank.

Previous [027](../027-mobile-agent-management/delivery-evidence.md) · Next feature [029](../029-mobile-agent-oversight/delivery-evidence.md)
