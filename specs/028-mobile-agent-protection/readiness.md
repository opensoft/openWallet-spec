# 028 · Protect and contain agents

**openWallet · 12 of 14 · Readiness design approved by Brett · 2026-12-28**

[Combined decision](../../requirements/mobile-speckit-readiness.md) · [Specification](spec.md) · [Plan](plan.md) · [Tasks](tasks.md) · [Acceptance](acceptance.md) · [Review checklist](checklists/readiness.md)

**Assessment** · Needs 027. The stories can be reviewed using supplied predecessor evidence. Integration depends on the actual owner results below. Implementation remains deferred.

**Before integration** · The policy preview depends on a current consuming-system vocabulary. A review queue can be illustrated before 029, but cannot lift a hold, create enforcement rights or resume a child.

**Approved decisions** · [R01](../../requirements/mobile-speckit-readiness.md#r01) · [R03](../../requirements/mobile-speckit-readiness.md#r03) · [R05](../../requirements/mobile-speckit-readiness.md#r05) · [R06](../../requirements/mobile-speckit-readiness.md#r06) · [R07](../../requirements/mobile-speckit-readiness.md#r07)

**Approved clarifications** · [A10](../../requirements/mobile-speckit-convergence.md#a10)

**Original preview tiers** · 21 MVP · 22 Beta · 24 Future

## First bounded scope

Begin with a parent, an affected child, an unaffected sibling and a provider that cannot confirm sign-out. Separate containment from investigation and recovery.

Start with T001 and T002, then T003–T009 for US1. Keep T020 as the cross-cutting check after the stories. Use the approved task paths and require a reviewed change for any further revision. The first scope does not promote later tiers.

## Evidence from predecessors

| Required feature | Required input and response to missing evidence |
| --- | --- |
| [027 · Register agents and delegate work](../027-mobile-agent-management/readiness.md) | Read current composition, stewardship, group holds and descendant grants. Missing evidence keeps the affected action blocked and the scope visibly incomplete. |

Apply the hold before new use. Preserve previous admissions and individual external results for 029. Restore each eligible subject explicitly. Rotation of one key does not prove retirement of its predecessor.

**If a dependency fails** · Keep the previous policy if activation fails. Never switch back to a compromised key or lift a local hold just because a provider is unavailable.

**Later destinations** · W08.10 → W13.1 (029). Use the [return rules](../../requirements/mobile-speckit-readiness.md#forward-routes) before treating a result as authoritative.

## Story checkpoints

The two examples per story identify the independent check. The full [acceptance map](tasks.md#acceptance-coverage) remains binding. Only the named pairs have disjoint file scopes within their own story. Each pair waits for its documented predecessor and rejoins before integration.

### US1 · Contain the affected branch

P1 · T003–T009 · 23 primary cases · [FR-001](contracts/interactions.md#fr-001) · [FR-004](contracts/interactions.md#fr-004)

**Independent check** · Use a branch with two children and incomplete provider evidence. Verify what the portfolio counts and which wallets can be restored. [W07-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) → T005 · [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) → T007

**SC-001** · There is one risk count per visible agent. No descendant resumes automatically after a parent is cleared.

**Order** · After T004, T005 and T006 may proceed together. Finish with T009.

### US2 · Preview a policy before enforcing it

P2 · T010–T014 · 12 primary cases · [FR-002](contracts/interactions.md#fr-002)

**Independent check** · Run a monitor-only comparison and then remove one required approval term before activation. [W08-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) → T011 · [W08-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) → T013

**SC-002** · Monitoring performs zero enforcement actions. Only a still-current reviewed version can be activated.

**Order** · After T010, T011 and T012 may proceed together. Finish with T014.

### US3 · Replace a credential without switching twice

P3 · T015–T019 · 13 primary cases · [FR-003](contracts/interactions.md#fr-003)

**Independent check** · Compare a failed verification before the switch with uncertain rejection of the old version afterward. [W09-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) → T018 · [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) → T018

**SC-003** · An interrupted retirement causes zero repeat switches. A replacement is never counted as proof of old-key rejection.

**Order** · After T015, T016 and T017 may proceed together. Finish with T019.

## Evidence boundary

Record policy revision, affected aliases, admission and hold order, cutover, retirement and external closure separately. Retain unknown outcomes. Exclude old and new key values and raw incident payloads.

The [quickstart](quickstart.md) defines the planned walkthrough. Associate future results with the exact revision, scenario, supported client, expected and observed disposition, and any missing evidence. Separate synthetic checks from platform and physical evidence. A pending reply remains unknown until the original owner resolves it.

### Reference boundary

Keep private fixtures and the mobile presentation model independent of an installed native client. [R03](../../requirements/mobile-speckit-readiness.md#r03) defines the source-only namespace `src.mobile_wallet` and unique test-module names for both feature and full-suite collection.

## File review

Compared with the local openWallet code reference `6fb72ed4c820`. Present means a path exists in that snapshot. Proposed means it is absent there. Neither establishes behavior.

**21 source paths** · 0 present · 21 proposed · 0 shared across features. **15 planned test files** · 4 used by several tasks. No listed test path exists in this reference.

The final selector covers the planned filenames on paper. Preserve the individual checks and separate build requirements. No command was run against product code.

| Code-relative source | Reference | Tasks | Feature order |
| --- | --- | --- | --- |
| `src/mobile_wallet/agent_protection/protection_context.py` | Proposed | T001 | 028 |
| `src/mobile_wallet/agent_protection/decision_scope.py` | Proposed | T002 | 028 |
| `src/mobile_wallet/agent_protection/risk_review.py` | Proposed | T003 | 028 |
| `src/mobile_wallet/agent_protection/incident.py` | Proposed | T004 | 028 |
| `src/mobile_wallet/agent_protection/portfolio.py` | Proposed | T005 | 028 |
| `src/mobile_wallet/agent_protection/incident_view.py` | Proposed | T006 | 028 |
| `src/mobile_wallet/agent_protection/containment.py` | Proposed | T007 | 028 |
| `src/mobile_wallet/agent_protection/restoration.py` | Proposed | T008 | 028 |
| `src/mobile_wallet/agent_protection/incident_flow.py` | Proposed | T009 | 028 |
| `src/mobile_wallet/agent_protection/policy_version.py` | Proposed | T010 | 028 |
| `src/mobile_wallet/agent_protection/policy_preview.py` | Proposed | T011 | 028 |
| `src/mobile_wallet/agent_protection/policy_view.py` | Proposed | T012 | 028 |
| `src/mobile_wallet/agent_protection/policy_activation.py` | Proposed | T013 | 028 |
| `src/mobile_wallet/agent_protection/policy_flow.py` | Proposed | T014 | 028 |
| `src/mobile_wallet/agent_protection/credential_change.py` | Proposed | T015 | 028 |
| `src/mobile_wallet/agent_protection/replacement.py` | Proposed | T016 | 028 |
| `src/mobile_wallet/agent_protection/rotation_view.py` | Proposed | T017 | 028 |
| `src/mobile_wallet/agent_protection/retirement.py` | Proposed | T018 | 028 |
| `src/mobile_wallet/agent_protection/rotation_flow.py` | Proposed | T019 | 028 |
| `src/mobile_wallet/agent_protection/protection_history.py` | Proposed | T020 | 028 |
| `src/mobile_wallet/agent_protection/privacy.py` | Proposed | T020 | 028 |

### Planned test ownership

| Approved R03 test path | Tasks | Primary cases |
| --- | --- | --- |
| `tests/mobile_wallet/agent_protection/test_028_setup.py` | T001 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_foundation.py` | T002 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us1_records.py` | T003, T004 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us1_rules.py` | T005, T007, T008 | 23 |
| `tests/mobile_wallet/agent_protection/test_028_us1_view.py` | T006 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us1_flow.py` | T009 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us2_records.py` | T010 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us2_rules.py` | T011, T013 | 12 |
| `tests/mobile_wallet/agent_protection/test_028_us2_view.py` | T012 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us2_flow.py` | T014 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us3_records.py` | T015 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us3_rules.py` | T016, T018 | 13 |
| `tests/mobile_wallet/agent_protection/test_028_us3_view.py` | T017 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_us3_flow.py` | T019 | 0 |
| `tests/mobile_wallet/agent_protection/test_028_finish.py` | T020 | 0 |

A zero identifies supporting work such as a record, view or integration check. It does not waive the linked story outcome. The primary case column counts scenario assignments, not completed tests.
