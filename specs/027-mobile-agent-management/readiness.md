# 027 · Register agents and delegate work

**openWallet · 11 of 14 · Readiness design approved by Brett · 2026-12-28**

[Combined decision](../../requirements/mobile-speckit-readiness.md) · [Specification](spec.md) · [Plan](plan.md) · [Tasks](tasks.md) · [Acceptance](acceptance.md) · [Review checklist](checklists/readiness.md)

**Assessment** · Needs 026. The stories can be reviewed using supplied predecessor evidence. Integration depends on the actual owner results below. Implementation remains deferred.

**Before integration** · Until 029 owns a live task-use result, only an isolated decision is in scope. Missing or changed composition blocks use. A declined or unconfirmed request cannot count as a grant.

**Approved decisions** · [R01](../../requirements/mobile-speckit-readiness.md#r01) · [R03](../../requirements/mobile-speckit-readiness.md#r03) · [R05](../../requirements/mobile-speckit-readiness.md#r05) · [R06](../../requirements/mobile-speckit-readiness.md#r06) · [R07](../../requirements/mobile-speckit-readiness.md#r07)

**Approved clarifications** · [A10](../../requirements/mobile-speckit-convergence.md#a10)

**Original preview tiers** · 22 MVP · 9 Beta · 23 Future

## First bounded scope

Begin with one accountable holder and one known workload composition. Repeat the registration after a lost reply. Give a child narrower authority and independent proof.

Start with T001 and T002, then T003–T009 for US1. Keep T021 as the cross-cutting check after the stories. Use the approved task paths and require a reviewed change for any further revision. The first scope does not promote later tiers.

## Evidence from predecessors

| Required feature | Required input and response to missing evidence |
| --- | --- |
| [026 · Set up and recover a wallet](../026-mobile-wallet-workflows/readiness.md) | Verify the accountable holder and custody separately. A second key for one holder supplies no independent approval. |

Retain group constraints and the full live ancestor chain. A delegation check passes the original operation to 029. It cannot debit the shared allowance or reuse the parent session.

**If a dependency fails** · Suspend the affected operation on missing evidence. Maintain confirmed cascade revocations across refresh and allow reissue only through fresh human authorization.

**Later destinations** · W06.7 → W12.1 (029) · W06.9 → W12.14 (029). Use the [return rules](../../requirements/mobile-speckit-readiness.md#forward-routes) before treating a result as authoritative.

## Story checkpoints

The two examples per story identify the independent check. The full [acceptance map](tasks.md#acceptance-coverage) remains binding. Only the named pairs have disjoint file scopes within their own story. Each pair waits for its documented predecessor and rejoins before integration.

### US1 · Register a verified agent once

P1 · T003–T009 · 14 primary cases · [FR-001](contracts/interactions.md#fr-001)

**Independent check** · Use a fictional agent with a complete declaration. Repeat confirmation and compare missing proof with a changed tool. [W04-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) → T005 · [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) → T007

**SC-001** · One registration produces one wallet and zero implicit permissions. No affected descendant can continue after confirmed drift.

**Order** · After T004, T005 and T006 may proceed together. Finish with T009.

### US2 · See the actual effect of a group change

P2 · T010–T014 · 12 primary cases · [FR-002](contracts/interactions.md#fr-002)

**Independent check** · Place one agent in two groups, suspend it and change its composition before resuming the group. [W05-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) → T011 · [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) → T013

**SC-002** · Group resumption restores zero grants for a changed composition. Unaffected members retain their own results.

**Order** · After T010, T011 and T012 may proceed together. Finish with T014.

### US3 · Delegate a narrower task

P3 · T015–T020 · 12 primary cases · [FR-003](contracts/interactions.md#fr-003)

**Independent check** · Use the final permitted delegation level and then make the parent unavailable before the child acts. [W06-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) → T016 · [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) → T018

**SC-003** · No child exceeds any ancestor’s limit. One remaining level permits at most one additional level of delegation.

**Order** · After T015, T016 and T017 may proceed together. Finish with T020.

## Evidence boundary

Record composition version, proof verdict, accountable holder alias, grant lineage and shared remaining use. Keep raw prompts, keys and live workload credentials outside evidence.

The [quickstart](quickstart.md) defines the planned walkthrough. Associate future results with the exact revision, scenario, supported client, expected and observed disposition, and any missing evidence. Separate synthetic checks from platform and physical evidence. A pending reply remains unknown until the original owner resolves it.

### Reference boundary

Keep private fixtures and the mobile presentation model independent of an installed native client. [R03](../../requirements/mobile-speckit-readiness.md#r03) defines the source-only namespace `src.mobile_wallet` and unique test-module names for both feature and full-suite collection.

## File review

Compared with the local openWallet code reference `6fb72ed4c820`. Present means a path exists in that snapshot. Proposed means it is absent there. Neither establishes behavior.

**22 source paths** · 0 present · 22 proposed · 0 shared across features. **15 planned test files** · 4 used by several tasks. No listed test path exists in this reference.

The final selector covers the planned filenames on paper. Preserve the individual checks and separate build requirements. No command was run against product code.

| Code-relative source | Reference | Tasks | Feature order |
| --- | --- | --- | --- |
| `src/mobile_wallet/agent_management/registration_context.py` | Proposed | T001 | 027 |
| `src/mobile_wallet/agent_management/eligibility.py` | Proposed | T002 | 027 |
| `src/mobile_wallet/agent_management/agent_wallet.py` | Proposed | T003 | 027 |
| `src/mobile_wallet/agent_management/composition_review.py` | Proposed | T004 | 027 |
| `src/mobile_wallet/agent_management/workload.py` | Proposed | T005 | 027 |
| `src/mobile_wallet/agent_management/registration_view.py` | Proposed | T006 | 027 |
| `src/mobile_wallet/agent_management/drift.py` | Proposed | T007 | 027 |
| `src/mobile_wallet/agent_management/limited_access.py` | Proposed | T008 | 027 |
| `src/mobile_wallet/agent_management/registration_flow.py` | Proposed | T009 | 027 |
| `src/mobile_wallet/agent_management/group_membership.py` | Proposed | T010 | 027 |
| `src/mobile_wallet/agent_management/roster.py` | Proposed | T011 | 027 |
| `src/mobile_wallet/agent_management/directory_view.py` | Proposed | T012 | 027 |
| `src/mobile_wallet/agent_management/group_hold.py` | Proposed | T013 | 027 |
| `src/mobile_wallet/agent_management/directory_flow.py` | Proposed | T014 | 027 |
| `src/mobile_wallet/agent_management/delegation.py` | Proposed | T015 | 027 |
| `src/mobile_wallet/agent_management/assignment.py` | Proposed | T016 | 027 |
| `src/mobile_wallet/agent_management/delegation_view.py` | Proposed | T017 | 027 |
| `src/mobile_wallet/agent_management/exercise.py` | Proposed | T018 | 027 |
| `src/mobile_wallet/agent_management/withdrawal.py` | Proposed | T019 | 027 |
| `src/mobile_wallet/agent_management/delegation_flow.py` | Proposed | T020 | 027 |
| `src/mobile_wallet/agent_management/privacy.py` | Proposed | T021 | 027 |
| `src/mobile_wallet/agent_management/directory_state.py` | Proposed | T021 | 027 |

### Planned test ownership

| Approved R03 test path | Tasks | Primary cases |
| --- | --- | --- |
| `tests/mobile_wallet/agent_management/test_027_setup.py` | T001 | 0 |
| `tests/mobile_wallet/agent_management/test_027_foundation.py` | T002 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us1_records.py` | T003, T004 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us1_rules.py` | T005, T007, T008 | 14 |
| `tests/mobile_wallet/agent_management/test_027_us1_view.py` | T006 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us1_flow.py` | T009 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us2_records.py` | T010 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us2_rules.py` | T011, T013 | 12 |
| `tests/mobile_wallet/agent_management/test_027_us2_view.py` | T012 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us2_flow.py` | T014 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us3_records.py` | T015 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us3_rules.py` | T016, T018, T019 | 12 |
| `tests/mobile_wallet/agent_management/test_027_us3_view.py` | T017 | 0 |
| `tests/mobile_wallet/agent_management/test_027_us3_flow.py` | T020 | 0 |
| `tests/mobile_wallet/agent_management/test_027_finish.py` | T021 | 0 |

A zero identifies supporting work such as a record, view or integration check. It does not waive the linked story outcome. The primary case column counts scenario assignments, not completed tests.
