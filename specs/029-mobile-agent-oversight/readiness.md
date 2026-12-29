# 029 · Decide and audit agent requests

**openWallet · 13 of 14 · Readiness design approved by Brett · 2026-12-28**

[Combined decision](../../requirements/mobile-speckit-readiness.md) · [Specification](spec.md) · [Plan](plan.md) · [Tasks](tasks.md) · [Acceptance](acceptance.md) · [Review checklist](checklists/readiness.md)

**Assessment** · Needs 026–028. The stories can be reviewed using supplied predecessor evidence. Integration depends on the actual owner results below. Implementation remains deferred.

**Before integration** · A missing live balance, obsolete reviewer assignment, hold or stale term precludes a new effect. A pending broker selection cannot authorize a substitute operation. An audit entry cannot resolve missing provider evidence.

**Approved decisions** · [R01](../../requirements/mobile-speckit-readiness.md#r01) · [R03](../../requirements/mobile-speckit-readiness.md#r03) · [R05](../../requirements/mobile-speckit-readiness.md#r05) · [R06](../../requirements/mobile-speckit-readiness.md#r06) · [R07](../../requirements/mobile-speckit-readiness.md#r07)

**Approved clarifications** · [A10](../../requirements/mobile-speckit-convergence.md#a10) · [A11](../../requirements/mobile-speckit-convergence.md#a11)

**Original preview tiers** · 34 MVP · 25 Beta · 14 Future

## First bounded scope

Start with two children contending for one remaining use and two keys held by one reviewer. Distinguish the acting key from the independent holder and the assigned reviewer.

Start with T001 and T002, then T003–T010 for US1. Keep T020 as the cross-cutting check after the stories. Use the approved task paths and require a reviewed change for any further revision. The first scope does not promote later tiers.

## Evidence from predecessors

| Required feature | Required input and response to missing evidence |
| --- | --- |
| [026 · Set up and recover a wallet](../026-mobile-wallet-workflows/readiness.md) | Resolve distinct holders, acting keys and current custody. A second key cannot supply the second person. |
| [027 · Register agents and delegate work](../027-mobile-agent-management/readiness.md) | Check the active grant chain, composition and shared budget. Stop if an ancestor cannot be validated or the last use was already spent. |
| [028 · Protect and contain agents](../028-mobile-agent-protection/readiness.md) | Read the current policy version, consumer terms and holds. Invalidate a stale review without extending its deadline. |

Coordinate one consuming-authority debit against the original operation. Preserve independent broker admission. Send only a review reference to 013 and wait for the same broker receipt before reporting success.

**If a dependency fails** · Leave stale requests undecided and recheck the original operation when delivery is unknown. Continue to show unresolved provider outcomes after a review closes.

**Later destinations** · W12.9 → X02.3 (013). Use the [return rules](../../requirements/mobile-speckit-readiness.md#forward-routes) before treating a result as authoritative.

## Story checkpoints

The two examples per story identify the independent check. The full [acceptance map](tasks.md#acceptance-coverage) remains binding. Only the named pairs have disjoint file scopes within their own story. Each pair waits for its documented predecessor and rejoins before integration.

### US1 · Decide one bounded request

P1 · T003–T010 · 25 primary cases · [FR-001](contracts/interactions.md#fr-001) · [FR-002](contracts/interactions.md#fr-002)

**Independent check** · Use two children sharing the last parent use. Present a second key for one holder where two people are required. [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) → T006 · [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) → T009

**SC-001** · A final shared use can be spent once. Two keys held by one holder count as one holder.

**Order** · After T005, T006 and T007 may proceed together. Finish with T010.

### US2 · Review grants without extending them

P2 · T011–T015 · 11 primary cases · [FR-003](contracts/interactions.md#fr-003)

**Independent check** · Reassign an open review and submit a mix of current and stale decisions. Compare deadlines and per-grant results. [W13-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) → T014 · [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) → T014

**SC-002** · Every reviewed grant has an identifiable disposition or outstanding status. Reassignment extends zero grants.

**Order** · After T011, T012 and T013 may proceed together. Finish with T015.

### US3 · Reconstruct a task after an incident

P3 · T016–T019 · 10 primary cases · [FR-004](contracts/interactions.md#fr-004)

**Independent check** · Follow one permitted read and two refused exports. Introduce a hold after admission but before the original response. [W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) → T016 · [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) → T016

**SC-003** · Each permitted action traces to its acting key and grant chain. The bounded result contains zero reusable credentials or raw records.

**Order** · After T015, T016 and T017 may proceed together. Finish with T019.

## Evidence boundary

Record the distinct holder count, policy version, operation alias, authoritative consumption result, broker receipt and any later hold. Preserve unknown delivery separately from denial. Never include raw records or reusable secrets.

The [quickstart](quickstart.md) defines the planned walkthrough. Associate future results with the exact revision, scenario, supported client, expected and observed disposition, and any missing evidence. Separate synthetic checks from platform and physical evidence. A pending reply remains unknown until the original owner resolves it.

### Reference boundary

Keep private fixtures and the mobile presentation model independent of an installed native client. [R03](../../requirements/mobile-speckit-readiness.md#r03) defines the source-only namespace `src.mobile_wallet` and unique test-module names for both feature and full-suite collection.

## File review

Compared with the local openWallet code reference `6fb72ed4c820`. Present means a path exists in that snapshot. Proposed means it is absent there. Neither establishes behavior.

**21 source paths** · 0 present · 21 proposed · 0 shared across features. **14 planned test files** · 4 used by several tasks. No listed test path exists in this reference.

The final selector covers the planned filenames on paper. Preserve the individual checks and separate build requirements. No command was run against product code.

| Code-relative source | Reference | Tasks | Feature order |
| --- | --- | --- | --- |
| `src/mobile_wallet/agent_oversight/oversight_context.py` | Proposed | T001 | 029 |
| `src/mobile_wallet/agent_oversight/live_authority.py` | Proposed | T002 | 029 |
| `src/mobile_wallet/agent_oversight/task_request.py` | Proposed | T003 | 029 |
| `src/mobile_wallet/agent_oversight/reviewer_decision.py` | Proposed | T004 | 029 |
| `src/mobile_wallet/agent_oversight/audit_event.py` | Proposed | T005 | 029 |
| `src/mobile_wallet/agent_oversight/task_use.py` | Proposed | T006 | 029 |
| `src/mobile_wallet/agent_oversight/approval_view.py` | Proposed | T007 | 029 |
| `src/mobile_wallet/agent_oversight/assignment.py` | Proposed | T008 | 029 |
| `src/mobile_wallet/agent_oversight/approval_binding.py` | Proposed | T009 | 029 |
| `src/mobile_wallet/agent_oversight/approval_flow.py` | Proposed | T010 | 029 |
| `src/mobile_wallet/agent_oversight/review_cycle.py` | Proposed | T011 | 029 |
| `src/mobile_wallet/agent_oversight/review_schedule.py` | Proposed | T012 | 029 |
| `src/mobile_wallet/agent_oversight/review_cycle_view.py` | Proposed | T013 | 029 |
| `src/mobile_wallet/agent_oversight/dispositions.py` | Proposed | T014 | 029 |
| `src/mobile_wallet/agent_oversight/review_flow.py` | Proposed | T015 | 029 |
| `src/mobile_wallet/agent_oversight/audit_trace.py` | Proposed | T016 | 029 |
| `src/mobile_wallet/agent_oversight/audit_view.py` | Proposed | T017 | 029 |
| `src/mobile_wallet/agent_oversight/investigation.py` | Proposed | T018 | 029 |
| `src/mobile_wallet/agent_oversight/audit_flow.py` | Proposed | T019 | 029 |
| `src/mobile_wallet/agent_oversight/evidence_access.py` | Proposed | T020 | 029 |
| `src/mobile_wallet/agent_oversight/privacy.py` | Proposed | T020 | 029 |

### Planned test ownership

| Approved R03 test path | Tasks | Primary cases |
| --- | --- | --- |
| `tests/mobile_wallet/agent_oversight/test_029_setup.py` | T001 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_foundation.py` | T002 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us1_records.py` | T003, T004, T005 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us1_rules.py` | T006, T008, T009 | 25 |
| `tests/mobile_wallet/agent_oversight/test_029_us1_view.py` | T007 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us1_flow.py` | T010 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us2_records.py` | T011 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us2_rules.py` | T012, T014 | 11 |
| `tests/mobile_wallet/agent_oversight/test_029_us2_view.py` | T013 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us2_flow.py` | T015 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us3_rules.py` | T016, T018 | 10 |
| `tests/mobile_wallet/agent_oversight/test_029_us3_view.py` | T017 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_us3_flow.py` | T019 | 0 |
| `tests/mobile_wallet/agent_oversight/test_029_finish.py` | T020 | 0 |

A zero identifies supporting work such as a record, view or integration check. It does not waive the linked story outcome. The primary case column counts scenario assignments, not completed tests.
