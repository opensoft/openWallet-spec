# 028 · Protect and contain agents

**openWallet · Step 12 of 14 · Evidence readiness approved by Brett · 2026-12-28 · Design and specification only**

[Approved ER01–ER06](../../requirements/mobile-delivery-evidence-readiness.md#approved-decisions) · [Approved plan](delivery-evidence.md) · [Dependencies](delivery-dependencies.md) · [Open items](delivery-readiness.md#open-decisions) · [Criteria](acceptance.md)

**Collection on hold** · The written plan is traceable. A candidate, named reviewer, authorized environment, permission to collect and observed results remain outstanding.

## Scope and client checks

| Review | Targets | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- |
| First | 56 | 20 | 36 | 0 | 0 |
| Through Next | 105 | 70 | 35 | 0 | 0 |

| Client | First | Through Next | Additional evidence required before credit |
| --- | --- | --- | --- |
| REF | 56 | 105 | Match the isolated SQLite fixture, source and collected assertion. Exclude installed UI, transport and provider claims. |

## Which containment effects remain uncertain?

Use [W10-11 · Hold an unresolved branch](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) as the review example. Start with `028-US1-W10-11-W10.2@REF` in First. Selected client and route combinations for this case · 10.

**Fictional inputs** · One held branch, an unaffected peer and a provider timeout. Use different aliases for suspension, revocation and external termination.

**Insufficient evidence** · A confirmed wallet suspension cannot prove the remote session ended. A valid replacement cannot prove retirement of an earlier credential.

**Required comparison** · Keep the branch contained and remote status unknown until independently confirmed. Require an explicit individual restoration decision. Reconcile a lost retirement receipt without a second cutover.

## Story coverage

| Story | First | Through Next | Additional review before credit |
| --- | --- | --- | --- |
| [US1](delivery-handoff.md#us1) | 32 | 74 | 22 · require clause separation |
| [US2](delivery-handoff.md#us2) | 0 | 0 | Deferred in both reviews. No observation or success claim. |
| [US3](delivery-handoff.md#us3) | 24 | 31 | 13 · require clause separation |

Look up the plan ID and review in [targets.csv](../../requirements/mobile-delivery-evidence-readiness/targets.csv). Separate omitted, other-client and guard rows. Use the original plan for the supported branch, including its interruption and privacy limits.

## Collection boundaries

| Scope | Selected paths | Exclude from close | Mixed paths | Returned inputs | File comparisons in scope |
| --- | --- | --- | --- | --- | --- |
| First | 11 | 4 | 1 | 0 | 0 |
| Through Next | 11 | 4 | 0 | 2 | 0 |

All 15 proposed test paths are absent at the compared code pin. Before relying on 028/T020, reconcile discovery against [paths.csv](../../requirements/mobile-delivery-evidence-readiness/paths.csv). A broad selector or an aggregate pass cannot establish coverage.

| Scope | Split within file | Retain | Exclude |
| --- | --- | --- | --- |
| First | `test_028_us1_rules.py` | T007, T008 | T005 |

## Dependent results

[Joint reviews](../../requirements/mobile-delivery-evidence-readiness/links.csv) · Incoming dependencies 1 · Source returns 6. Match the review ID and client. Keep incomplete sides, safe exits and conditional results separate.

**First** · F028-T006, F028-T007, F028-T015. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Through Next** · N028-T015, N-repeat-F028-T006, N-repeat-F028-T007. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Open obligations** · 028/mobile/3.1, 028/mobile/3.2, 028/mobile/3.3. See [gates.csv](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for timing and proposed reviewer roles. Approval of this design records no delivery result.

Previous [027](../027-mobile-agent-management/delivery-evidence-readiness.md) · Next feature [029](../029-mobile-agent-oversight/delivery-evidence-readiness.md)
