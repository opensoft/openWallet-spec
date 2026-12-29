# 026 · Set up and recover a wallet

**openWallet · Step 10 of 14 · Evidence readiness approved by Brett · 2026-12-28 · Design and specification only**

[Approved ER01–ER06](../../requirements/mobile-delivery-evidence-readiness.md#approved-decisions) · [Approved plan](delivery-evidence.md) · [Dependencies](delivery-dependencies.md) · [Open items](delivery-readiness.md#open-decisions) · [Criteria](acceptance.md)

**Collection on hold** · The written plan is traceable. A candidate, named reviewer, authorized environment, permission to collect and observed results remain outstanding.

## Scope and client checks

| Review | Targets | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- |
| First | 80 | 59 | 14 | 7 | 0 |
| Through Next | 123 | 98 | 10 | 15 | 0 |

| Client | First | Through Next | Additional evidence required before credit |
| --- | --- | --- | --- |
| REF | 80 | 123 | Match the isolated SQLite fixture, source and collected assertion. Exclude installed UI, transport and provider claims. |

## Can possession evidence be reused as continuing authority?

Use [W02-11 · Keep custody evidence in scope](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) as the review example. Start with `026-US2-W02-11-W02.3@REF` in First. Selected client and route combinations for this case · 7.

**Fictional inputs** · A fictional holder, two labels for one endpoint, an independent endpoint and an app requesting a claim beyond the available evidence.

**Insufficient evidence** · A signed response alone cannot establish identity, independent recovery coverage, human presence or continuing access.

**Required comparison** · Require separate issuer and authority dispositions. Record rejected overreach and zero continuing grants. In Next compare one-time consent separately from X01 compatibility and actual provider support.

## Story coverage

| Story | First | Through Next | Additional review before credit |
| --- | --- | --- | --- |
| [US1](delivery-handoff.md#us1) | 37 | 44 | 5 · require clause separation<br>4 · require refusal or safe-return evidence |
| [US2](delivery-handoff.md#us2) | 14 | 29 | 5 · require clause separation<br>3 · require refusal or safe-return evidence |
| [US3](delivery-handoff.md#us3) | 29 | 50 | 8 · require refusal or safe-return evidence |

Look up the plan ID and review in [targets.csv](../../requirements/mobile-delivery-evidence-readiness/targets.csv). Separate omitted, other-client and guard rows. Use the original plan for the supported branch, including its interruption and privacy limits.

## Collection boundaries

| Scope | Selected paths | Exclude from close | Mixed paths | Returned inputs | File comparisons in scope |
| --- | --- | --- | --- | --- | --- |
| First | 14 | 0 | 1 | 0 | 0 |
| Through Next | 14 | 0 | 0 | 2 | 0 |

All 14 proposed test paths are absent at the compared code pin. Before relying on 026/T021, reconcile discovery against [paths.csv](../../requirements/mobile-delivery-evidence-readiness/paths.csv). A broad selector or an aggregate pass cannot establish coverage.

| Scope | Split within file | Retain | Exclude |
| --- | --- | --- | --- |
| First | `test_026_us3_rules.py` | T019 | T017 |

## Dependent results

[Joint reviews](../../requirements/mobile-delivery-evidence-readiness/links.csv) · Incoming dependencies 0 · Source returns 1. Match the review ID and client. Keep incomplete sides, safe exits and conditional results separate.

**First** · F026-T018, F026-T019. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Through Next** · N-repeat-F026-T018, N-repeat-F026-T019. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Open obligations** · 026/mobile/3.1, 026/mobile/3.2, 026/mobile/3.3. See [gates.csv](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for timing and proposed reviewer roles. Review all 15 separate X01 items across both products for applicability. Approval of this design records no delivery result.

Previous openPass 012 · Next feature [027](../027-mobile-agent-management/delivery-evidence-readiness.md)
