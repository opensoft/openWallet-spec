# 027 · Register agents and delegate work

**openWallet · Step 11 of 14 · Evidence readiness approved by Brett · 2026-12-28 · Design and specification only**

[Approved ER01–ER06](../../requirements/mobile-delivery-evidence-readiness.md#approved-decisions) · [Approved plan](delivery-evidence.md) · [Dependencies](delivery-dependencies.md) · [Open items](delivery-readiness.md#open-decisions) · [Criteria](acceptance.md)

**Collection on hold** · The written plan is traceable. A candidate, named reviewer, authorized environment, permission to collect and observed results remain outstanding.

## Scope and client checks

| Review | Targets | Behavior | Isolate branches | Guard only | Conditional X01 |
| --- | --- | --- | --- | --- | --- |
| First | 54 | 31 | 15 | 8 | 0 |
| Through Next | 60 | 43 | 9 | 8 | 0 |

| Client | First | Through Next | Additional evidence required before credit |
| --- | --- | --- | --- |
| REF | 54 | 60 | Match the isolated SQLite fixture, source and collected assertion. Exclude installed UI, transport and provider claims. |

## Does the record distinguish missing proof from confirmed drift?

Use [W04-13 · Distinguish missing proof from drift](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) as the review example. Start with `027-US1-W04-13-W04.3@REF` in First. Selected client and route combinations for this case · 9.

**Fictional inputs** · A named individual agent, a current composition, an incomplete declaration and a separately changed declaration. Keep a sibling unaffected.

**Insufficient evidence** · One generic denial cannot establish revocation, restoration or confirmed drift. A roster entry grants no authority.

**Required comparison** · Require distinct reasons and current authorization for each comparison. On confirmed drift trace invalidation of affected authority. Keep simulated ancestry separate from child creation.

## Story coverage

| Story | First | Through Next | Additional review before credit |
| --- | --- | --- | --- |
| [US1](delivery-handoff.md#us1) | 41 | 47 | 4 · require clause separation<br>3 · require refusal or safe-return evidence |
| [US2](delivery-handoff.md#us2) | 13 | 13 | 5 · require clause separation<br>5 · require refusal or safe-return evidence |
| [US3](delivery-handoff.md#us3) | 0 | 0 | Deferred in both reviews. No observation or success claim. |

Look up the plan ID and review in [targets.csv](../../requirements/mobile-delivery-evidence-readiness/targets.csv). Separate omitted, other-client and guard rows. Use the original plan for the supported branch, including its interruption and privacy limits.

## Collection boundaries

| Scope | Selected paths | Exclude from close | Mixed paths | Returned inputs | File comparisons in scope |
| --- | --- | --- | --- | --- | --- |
| First | 11 | 4 | 0 | 0 | 0 |
| Through Next | 11 | 4 | 0 | 0 | 0 |

All 15 proposed test paths are absent at the compared code pin. Before relying on 027/T021, reconcile discovery against [paths.csv](../../requirements/mobile-delivery-evidence-readiness/paths.csv). A broad selector or an aggregate pass cannot establish coverage.

## Dependent results

[Joint reviews](../../requirements/mobile-delivery-evidence-readiness/links.csv) · Incoming dependencies 1 · Source returns 2. Match the review ID and client. Keep incomplete sides, safe exits and conditional results separate.

**First** · F027-T021. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Through Next** · N027-T021. Follow [rechecks.csv](../../requirements/mobile-delivery-evidence-readiness/rechecks.csv) for original inputs, affected downstream targets and retained holds.

**Open obligations** · 027/mobile/3.1, 027/mobile/3.2, 027/mobile/3.3. See [gates.csv](../../requirements/mobile-delivery-evidence-readiness/gates.csv) for timing and proposed reviewer roles. Approval of this design records no delivery result.

Previous [026](../026-mobile-wallet-workflows/delivery-evidence-readiness.md) · Next feature [028](../028-mobile-agent-protection/delivery-evidence-readiness.md)
