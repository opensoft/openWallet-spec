# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Evidence plan approved by Brett · 2026-12-28 · Design and specification only**

[Evidence guide](../../requirements/mobile-delivery-evidence.md) · [Approved scope](delivery-scope.md) · [Dependency decisions](delivery-dependencies.md) · [Examples](delivery-handoff.md) · [Criteria](acceptance.md) · [Tasks](tasks.md)

**Fictional setup** · Use an existing wallet, two aliases of the same phone and an independently confirmed tablet. Compare an eligible credential with one bound to the original device.

**Sources to check** · Wallet holder, enrollment service, credential issuer and intended destination. Match service, holder and endpoint evidence for each credential. Do not infer a second device from another account label or continuing access from a one-time disclosure.

## Evidence by scope

| Review | Cases touched | Route and case rows | Behavior | Safeguards | Client observations |
| --- | --- | --- | --- | --- | --- |
| First | 22 | 80 | 73 | 7 | 80 |
| Through Next | 31 | 123 | 108 | 15 | 123 |

| Client | First | Next additions | Required distinction |
| --- | --- | --- | --- |
| REF | 80 | 43 | Use isolated reference state. No installed provider, mobile package or platform claim. |

**Separate qualification** · Preserve the independent lookup and provider obligations in [reviews.csv](../../requirements/mobile-delivery-evidence/reviews.csv). A reference result cannot qualify a consumer build or sign-in.

## Story observations

Counts below use original route and case rows before separating clients. Each linked example illustrates one selected row. Follow every applicable condition in [cases.csv](../../requirements/mobile-delivery-evidence/cases.csv) within the exact [client boundary](../../requirements/mobile-delivery-evidence/observations.csv). The full story title can include excluded work.

### US1 · Recognize the wallet and prepare a second device

**First** · 33 behavior · [W01-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) on W01.1 and 4 limit · [W01-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) on W01.13 · **Next additions** · 7 behavior · [W01-04](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-04-link-optionally) on W01.13

**Record** · Resolve repeated creation to one fictional wallet. Compare distinct endpoint aliases and holder evidence. In Next distinguish account consent from sign-in. **Interruption** · Present the same device twice or an unsupported lookup version. Require no increase in independent coverage and no credential association.

No production provider or installed client claim. Review T007, T008, T009, T010, T011 for REF only where the row matches.

### US2 · Choose what an app can learn or do

**First** · 11 behavior · [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) on W02.3 and 3 limit · [W02-01](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-01-accept-a-credential) on W02.1 · **Next additions** · 15 behavior · [W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) on W02.9

**Record** · First distinguish possession from identity or ongoing permission. In Next identify requested, omitted and explicitly approved claim categories. **Interruption** · Replay a one-time presentation as continuing authority. Require a refusal with no new grant or extra disclosure.

No raw claims, proof bytes or organization cards. Review T013, T014, T015, T016 for REF only where the row matches.

### US3 · Move eligible passkeys without losing a working login

**First** · 29 behavior · [W03-03](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-03-recover-after-loss) on W03.11 · **Next additions** · 13 behavior · [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) on W03.7 and 8 limit · [W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) on W03.1

**Record** · First compare lost endpoint withdrawal and remaining recovery routes. In Next separate each eligible target exchange from verification of actual use. **Interruption** · Withhold one target result. Preserve the working original and record the outstanding site exposure separately.

No recipient sharing, silent retirement or deletion of the original. Review T017, T018, T019, T020 for REF only where the row matches.

## Dependencies and returns

Independent start. Record local authority and interruption behavior without relying on any later integration.

**Return records** · W01.13 → X01.1 (026 to 013). Check both the original and stale return. The originating product holds the plan.

Use [joint.csv](../../requirements/mobile-delivery-evidence/joint.csv) for separate entry, client and authority results. A local return leaves the joint outcome open. Revisit earlier records if permissions, operation or revision change.

## Required comparisons

| Review | Tasks | Distinct TS / browser / Python paths | Direct decisions | Earlier decisions to repeat | File transitions in scope |
| --- | --- | --- | --- | --- | --- |
| First | 20 | 0 / 0 / 14 | F026-T018, F026-T019 | — | 0 |
| Through Next | 21 | 0 / 0 / 14 | — | T018, T019 | 0 |

Trace each [task](../../requirements/mobile-delivery-evidence/checks.csv) to its retained predecessors and peer, including inherited restrictions. For each [recheck](../../requirements/mobile-delivery-evidence/rechecks.csv), compare the accepted input and receiving revision. Keep earlier results separate. A missing original result prevents credit for the dependent effect.

## Review status

| Open item | Timing | Proposed reviewer |
| --- | --- | --- |
| [3.1](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) | Scope review | Product and design reviewers |
| [3.2](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) | Before implementation | Delivery owner to be named |
| [3.3](../../openspec/changes/define-mobile-wallet-workflows/tasks.md) | Before implementation | Product and security reviewers |

Brett approved this evidence plan on 2026-12-28 under [EP01–EP06](../../requirements/mobile-delivery-evidence.md#approved-decisions) for design and specification only. Preserve every [open obligation](../../requirements/mobile-delivery-evidence/reviews.csv). No candidate, owner or product result is recorded. Keep the [observation worksheet](../../requirements/mobile-delivery-evidence/observation.md) blank.

Previous openPass 012 · Next feature [027](../027-mobile-agent-management/delivery-evidence.md)
