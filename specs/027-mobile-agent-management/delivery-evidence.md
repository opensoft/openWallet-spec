# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Evidence plan approved by Brett · 2026-12-28 · Design and specification only**

[Evidence guide](../../requirements/mobile-delivery-evidence.md) · [Approved scope](delivery-scope.md) · [Dependency decisions](delivery-dependencies.md) · [Examples](delivery-handoff.md) · [Criteria](acceptance.md) · [Tasks](tasks.md)

**Fictional setup** · Give two individual agents distinct declarations and independent restrictions. Use an existing parent reference only to model refusal. Create no new child.

**Sources to check** · Composition verifier, registration service and human grant issuer. Compare the entire ancestry, current declaration and holder at issue and use. Keep missing evidence distinct from confirmed change and preserve unaffected siblings.

## Evidence by scope

| Review | Cases touched | Route and case rows | Behavior | Safeguards | Client observations |
| --- | --- | --- | --- | --- | --- |
| First | 20 | 54 | 46 | 8 | 54 |
| Through Next | 22 | 60 | 52 | 8 | 60 |

| Client | First | Next additions | Required distinction |
| --- | --- | --- | --- |
| REF | 54 | 6 | Use isolated reference state. No installed provider, mobile package or platform claim. |

## Story observations

Counts below use original route and case rows before separating clients. Each linked example illustrates one selected row. Follow every applicable condition in [cases.csv](../../requirements/mobile-delivery-evidence/cases.csv) within the exact [client boundary](../../requirements/mobile-delivery-evidence/observations.csv). The full story title can include excluded work.

### US1 · Register a verified agent once

**First** · 38 behavior · [W04-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) on W04.8 and 3 limit · [W04-10](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-10-trace-a-linked-request) on W04.15 · **Next additions** · 6 behavior · [W04-02](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-02-establish-custody) on W04.7

**Record** · Compare one registration with the verified composition and individual grant. In Next compare the accountable steward before and after acceptance. **Interruption** · Change composition mid-review. Require re-verification and no continuation on affected paths. Retire an old steward’s pending choice.

No implicit grant, child creation or broker approval. Review T005, T006, T007, T008, T009 for REF only where the row matches.

### US2 · See the actual effect of a group change

**First** · 8 behavior · [W05-01](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-01-navigate-a-large-directory) on W05.1 and 5 limit · [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) on W05.19 · **Next additions** · —

**Record** · Compare visible individual holders and effective restrictions under combined filters. **Interruption** · Change policy or remove one restriction during review. Re-evaluate the remaining restrictions and preserve unrelated holders.

No group changes, policy edits or restoration of a stale grant. Review T011, T012, T013, T014 for REF only where the row matches.

### US3 · Delegate a narrower task

**Deferred in both scopes** · New delegation remains deferred. A fictional ancestry refusal in 029 cannot establish creation or positive admission of a child. No new child or delegated use.

## Dependencies and returns

| From | Producer → entry → joint case | First / through Next | Required comparison |
| --- | --- | --- | --- |
| [026](../026-mobile-wallet-workflows/delivery-evidence.md) | W02-11 → W04-07 → W04-07 | Partial / Paired | First may reject custody evidence for the wrong purpose. Recheck offer and disclosure surfaces separately in Next. |

**Return records** · W06.7 → W12.1 (027 to 029), W06.9 → W12.14 (027 to 029). Check both the original and stale return. The originating product holds the plan.

Use [joint.csv](../../requirements/mobile-delivery-evidence/joint.csv) for separate entry, client and authority results. A local return leaves the joint outcome open. Revisit earlier records if permissions, operation or revision change.

## Required comparisons

| Review | Tasks | Distinct TS / browser / Python paths | Direct decisions | Earlier decisions to repeat | File transitions in scope |
| --- | --- | --- | --- | --- | --- |
| First | 15 | 0 / 0 / 11 | F027-T021 | — | 0 |
| Through Next | 15 | 0 / 0 / 11 | N027-T021 | — | 0 |

Trace each [task](../../requirements/mobile-delivery-evidence/checks.csv) to its retained predecessors and peer, including inherited restrictions. For each [recheck](../../requirements/mobile-delivery-evidence/rechecks.csv), compare the accepted input and receiving revision. Keep earlier results separate. A missing original result prevents credit for the dependent effect.

## Review status

| Open item | Timing | Proposed reviewer |
| --- | --- | --- |
| [3.1](../../openspec/changes/define-mobile-agent-management/tasks.md) | Scope review | Product and design reviewers |
| [3.2](../../openspec/changes/define-mobile-agent-management/tasks.md) | Before implementation | Delivery owner to be named |
| [3.3](../../openspec/changes/define-mobile-agent-management/tasks.md) | Before implementation | Product and security reviewers |

Brett approved this evidence plan on 2026-12-28 under [EP01–EP06](../../requirements/mobile-delivery-evidence.md#approved-decisions) for design and specification only. Preserve every [open obligation](../../requirements/mobile-delivery-evidence/reviews.csv). No candidate, owner or product result is recorded. Keep the [observation worksheet](../../requirements/mobile-delivery-evidence/observation.md) blank.

Previous [026](../026-mobile-wallet-workflows/delivery-evidence.md) · Next feature [028](../028-mobile-agent-protection/delivery-evidence.md)
