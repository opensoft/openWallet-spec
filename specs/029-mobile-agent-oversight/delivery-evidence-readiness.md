# 029 · Decide and audit agent requests

**openWallet · Step 13 of 14 · Evidence readiness approved by Brett · 2026-12-28 · Design and specification only**

[Approved ER01–ER06](../../requirements/mobile-delivery-evidence-readiness.md#approved-decisions) · [Approved plan](delivery-evidence.md) · [Dependencies](delivery-dependencies.md) · [Open items](delivery-readiness.md#open-decisions) · [Criteria](acceptance.md)

**Collection on hold** · The written plan is traceable. A candidate, named reviewer, authorized environment, permission to collect and observed results remain outstanding.

## Scope and client checks

| Review | Targets | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- |
| First | 93 | 33 | 38 | 22 | 0 |
| Through Next | 129 | 69 | 34 | 26 | 0 |

| Client | First | Through Next | Additional evidence required before credit |
| --- | --- | --- | --- |
| REF | 93 | 129 | Match the isolated SQLite fixture, source and collected assertion. Exclude installed UI, transport and provider claims. |

## Do two keys represent two distinct holders?

Use [W12-13 · Prevent duplicate holder approval](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) as the review example. Start with `029-US1-W12-13-W12.11@REF` in First. Selected client and route combinations for this case · 3.

**Fictional inputs** · One fictional holder with two keys, a second eligible reviewer and one direct operation. Use a pre-existing chain only as a refusal fixture.

**Insufficient evidence** · Two signatures from one holder cannot meet a two-holder requirement. No positive delegated use follows from a refusal.

**Required comparison** · Require a rejected duplicate and outstanding independent approval. Compare acting key, holder and bounded result separately. Preserve any uncertain delivery. Do not admit a child or broker operation.

## Story coverage

| Story | First | Through Next | Additional review before credit |
| --- | --- | --- | --- |
| [US1](delivery-handoff.md#us1) | 76 | 78 | 26 · require clause separation<br>17 · require refusal or safe-return evidence |
| [US2](delivery-handoff.md#us2) | 0 | 18 | 4 · require refusal or safe-return evidence |
| [US3](delivery-handoff.md#us3) | 17 | 33 | 8 · require clause separation<br>5 · require refusal or safe-return evidence |

Look up the plan ID and review in [targets.csv](../../requirements/mobile-delivery-evidence-readiness/targets.csv). Separate omitted, other-client and guard rows. Use the original plan for the supported branch, including its interruption and privacy limits.

## Collection boundaries

| Scope | Selected paths | Exclude from close | Mixed paths | Returned inputs | File comparisons in scope |
| --- | --- | --- | --- | --- | --- |
| First | 10 | 4 | 0 | 0 | 0 |
| Through Next | 14 | 0 | 0 | 2 | 0 |

All 14 proposed test paths are absent at the compared code pin. Before relying on 029/T020, reconcile discovery against [paths.csv](../../requirements/mobile-delivery-evidence-readiness/paths.csv). A broad selector or an aggregate pass cannot establish coverage.

## Dependent results

**Return to earlier records** · 027/W06.7, 027/W06.9, 028/W08.10. Recheck at this step against the named source product. Do not create a second result by copying the earlier receipt.

[Joint reviews](../../requirements/mobile-delivery-evidence-readiness/links.csv) · Incoming dependencies 3 · Source returns 3. Match the review ID and client. Keep incomplete sides, safe exits and conditional results separate.

**First** · F029-T016, F029-T017. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Through Next** · N-repeat-F029-T016, N-repeat-F029-T017. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Open obligations** · 029/mobile/3.1, 029/mobile/3.2, 029/mobile/3.3. See [gates.csv](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for timing and proposed reviewer roles. Approval of this design records no delivery result.

Previous [028](../028-mobile-agent-protection/delivery-evidence-readiness.md) · Next feature openPass 013
