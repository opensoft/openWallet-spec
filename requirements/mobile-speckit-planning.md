# openWallet mobile Spec Kit planning

**All 14 plans approved · 2026-12-28 · Design and specification only**

[14 approved task lists](mobile-speckit-tasks.md) · [Order](#dependency-order) · [Local packages](#local-packages) · [Joint review](#joint-review) · [Decision](#decision) · [Approved handoffs](mobile-speckit-handoff.md) · [OpenSpec adoption](mobile-spec-adoption.md) · [Design catalog](mobile-design-catalog.md) · [11 approved clarifications](mobile-speckit-convergence.md)

Brett approved the 10 openPass and 4 openWallet plans together. They cover 56 workflows, 45 stories, 64 requirements and 778 planned acceptance cases. This repository owns **4 plans, 20 planning documents and 170 planned cases**. Open `opensoft/openPass-spec/requirements/mobile-speckit-planning.md` for the companion packages.

## Dependency order

Each row consumes only earlier prerequisites. A later screen can be an optional destination. Its absence must leave the affected action unavailable without granting access on return. Rows without links belong to the companion project.

| Order | Feature | Workflows | Requires | Design boundary to review |
| ---: | --- | --- | --- | --- |
| 1 | 004 · Sign in and open Personal | P01–P03 | Independent | A verified phone alone opens no vault. On backgrounding, lock immediately and recheck elapsed time before presenting readiness. |
| 2 | 005 · Save and use private items | P04–P10 | 004 | Recheck field eligibility and the verified caller immediately before delivery. A changed destination gets no previously approved value. |
| 3 | 006 · Find, organize and recover items | P11–P16 | 004, 005 | Invalidate results and shortcuts on access loss. Recheck the source login, factor and time window before revealing or delivering a code. |
| 4 | 007 · Share a login or a vault | P17–P20 | 004, 005 | Never charge a view for status. Require a named eligible recipient and the complete link for delivery. Only the vault owner may change vault grants. |
| 5 | 008 · Move and back up Personal | P36–P37 | 004, 005, 006 | Bind output to the current Personal revision and destination. Withhold a receipt on an incomplete write. Never substitute readable output for an unavailable encrypted export. |
| 6 | 009 · Manage an account and its sessions | P27–P30 | 004, 007, 008 | An unknown obligation blocks voluntary closure. Recheck coverage, policy version and proof before committing. Mandatory company removal remains independent. |
| 7 | 010 · Recover access and limit device exposure | P31–P35 | 004, 005, 008, 009 | A missing required proof stops recovery. Apply known exclusions before access or upload. A remote receipt cannot prove deletion from a disconnected device. |
| 8 | 011 · Manage membership, succession and recovery | P38–P40 | 007, 009, 010 | Membership, admin status and domain proof grant no Personal data or recovery power. Preserve the current owner until the intended successor separately verifies and accepts. |
| 9 | 012 · Review and fix security findings | P21–P26 | 005, 006, 009, 010 | The owner controls sign-in, challenges, website submission and vault save. The assistant receives no candidate or protected input. A dismissed alert supplies no mitigation evidence. |
| 10 | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/plan.md) | W01–W03 | Independent | A key proof alone cannot establish human presence, a verified claim or ongoing authority. Never move a device-bound credential. Keep the source until verified destination use and a separate removal choice. |
| 11 | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/plan.md) | W04–W06 | 026 | A missing comparison blocks use without asserting drift. A confirmed change invalidates affected authority and descendants. Require explicit human issuance before resuming under a changed composition. |
| 12 | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/plan.md) | W07–W10 | 027 | A local hold does not prove provider sign-out or retirement. Keep the affected branch held until required evidence exists and review each eligible restoration separately. |
| 13 | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/plan.md) | W11–W14 | 026, 027, 028 | Recheck authority at use. Only a matching broker receipt can establish broker completion. Separate admission, bounded delivery, later hold and any outstanding provider action. |
| 14 | 013 · Connect passkey and agent sign-ins | X01–X02 | 004, 005, 009, 026, 027, 028, 029 | Leave standalone password use available by explicit choice. A wallet match cannot sign in, and a wallet decision alone cannot admit an agent. Refuse mismatches before credential retrieval or upstream contact. |

## Local packages

Worktree branch `define-mobile-wallet-workflows`. Feature numbers remain provisional until a delivery checkout is authorized. The planning review did not select a feature for implementation. Brett separately approved the 14 task lists on 2026-12-28 for design and specification only.

| Plan | Phase 0 | Phase 1 | Stories | Checks |
| --- | --- | --- | ---: | ---: |
| [026-mobile-wallet-workflows](../specs/026-mobile-wallet-workflows/plan.md) | [Research](../specs/026-mobile-wallet-workflows/research.md) | [Model](../specs/026-mobile-wallet-workflows/data-model.md) · [Interactions](../specs/026-mobile-wallet-workflows/contracts/interactions.md) · [Quickstart](../specs/026-mobile-wallet-workflows/quickstart.md) | 3 | [38](../specs/026-mobile-wallet-workflows/acceptance.md) |
| [027-mobile-agent-management](../specs/027-mobile-agent-management/plan.md) | [Research](../specs/027-mobile-agent-management/research.md) | [Model](../specs/027-mobile-agent-management/data-model.md) · [Interactions](../specs/027-mobile-agent-management/contracts/interactions.md) · [Quickstart](../specs/027-mobile-agent-management/quickstart.md) | 3 | [38](../specs/027-mobile-agent-management/acceptance.md) |
| [028-mobile-agent-protection](../specs/028-mobile-agent-protection/plan.md) | [Research](../specs/028-mobile-agent-protection/research.md) | [Model](../specs/028-mobile-agent-protection/data-model.md) · [Interactions](../specs/028-mobile-agent-protection/contracts/interactions.md) · [Quickstart](../specs/028-mobile-agent-protection/quickstart.md) | 3 | [48](../specs/028-mobile-agent-protection/acceptance.md) |
| [029-mobile-agent-oversight](../specs/029-mobile-agent-oversight/plan.md) | [Research](../specs/029-mobile-agent-oversight/research.md) | [Model](../specs/029-mobile-agent-oversight/data-model.md) · [Interactions](../specs/029-mobile-agent-oversight/contracts/interactions.md) · [Quickstart](../specs/029-mobile-agent-oversight/quickstart.md) | 3 | [46](../specs/029-mobile-agent-oversight/acceptance.md) |

## Joint review

Review each proposed sequence against the [eight shared decisions](mobile-speckit-handoff.md#joint-decisions) and the [original route map](mobile-speckit-handoff.md#reused-routes). The links below open local source cases. The companion index links the other side.

| Interface | Check together | Expected boundary |
| --- | --- | --- |
| Custody and passkeys | [W01-12](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · [W03-15](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference) · X01-13 · X01-14 | Keep separate account check, linking and sign-in decisions. A changed caller gets no result. openWallet retains the private key. |
| Delegation and limits | [W04-13](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · [W06-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [W08-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [W11-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-14](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) | Recheck composition, chain and policy at use. A missing term blocks the affected decision. A shared last use is consumed once. |
| Agent admission | [W04-14](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision) · [W10-11](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · [W12-15](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · [W14-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) · X02-12 · X02-13 | No matching broker decision means no dispatch. An admitted operation can yield one bounded outcome after a hold. External sign-out still needs evidence. |

## Review basis

The openPass plans use draft constitution 0.1.0 and the locally cached assembly reference named in Research. The openWallet assembly has no Spec Kit constitution. Its plans follow existing repository guidance, the Q7 contract placement decision and the 017 reference precedent. Its Python and SQLite baseline is for service design exercises. No native wallet framework or live provider is selected.

Both assemblies supplied their own plan template. Each setup used a temporary Spec Kit selection pointing to the existing spec folder. The optional Git commit hooks were skipped. Working checkouts, selected features and assembly pins remain separate from these plans.

The 70 documents comprise 14 plans, 14 research records, 14 data models, 14 interaction contracts and 14 quickstarts. Together they describe 58 logical records, 64 requirement interfaces and 44 fictional walkthrough steps. The quickstarts compare the acceptance maps with OpenSpec. Their walkthroughs describe expected behavior for later qualification.

## Validation results

Local document checks on 2026-12-28 confirmed all 34 predecessor relationships, 45 story outcomes, 64 requirement mappings and 778 distinct scenario IDs. All 14 quickstart commands passed. The combined link check resolved 13,071 local references, including anchors. The original 621 previews still map to 574 distinct destinations and 47 reused routes.

Strict OpenSpec validation passed for each of the 14 mobile changes and for the full sets of 16 openPass and 13 openWallet items. The pinned openWallet check ran offline against the worktree with temporary copies of the committed validator inputs after verifying that only line endings differed. Its five informational length notices concern existing wallet requirements.

The 16 adopted OpenSpec files and 42 approved handoff documents matched their recorded fingerprints. The 43 remaining OpenSpec tasks stay open. No walkthrough, client behavior or product qualification is recorded as passed.

## Decision

**Brett approved all 14 plans without exclusions on 2026-12-28.** “Approved all. Keep it design and spec only.”

This decision covers the technical approach, dependency order, research decisions, data models, service boundaries, interaction contracts and validation guides. Existing design, OpenSpec and handoff approvals remain in effect. The separate task list approval leaves execution, product testing, live operations and release deferred.

### Reviewed files

Both indexes identify the same 70 approved planning documents. Compute SHA-256 over UTF-8 text with LF endings and final newlines retained. Follow the dependency order above. For each feature concatenate `plan.md`, `research.md`, `data-model.md`, `contracts/interactions.md` and `quickstart.md` in that order. Indexes and source specifications are excluded.

**As reviewed** · `f7e94d88cccbe566a01c62e2fbdf0f13adc523fc7dd6dea3ca8d91b073501211`

**With approval recorded** · `24e043ce358125afd37a1781e68f6ea97e1fab018eab54598ed0fb61ed52fc8d`

Within these 70 files only the status line of each `plan.md` changed. The remaining 56 documents are unchanged. Both fingerprints use the same calculation.

### Approved clarification revision

The fingerprints above identify the original approval. Brett approved [A01–A11](mobile-speckit-convergence.md#decisions) on 2026-12-28 for design and specification only. The current planning set uses the same file order.

**After A01–A11** · `9b997d7d365b11235bac3dc34644c0a89aff5e7f34a85d7cf7919452995a094d`

### Readiness decision

[Approved readiness revision](mobile-speckit-readiness.md#approved-revision) · Brett approved R01–R07 for design and specification only on 2026-12-28. The current planning documents apply the approved browser retry, native build evidence, source-only wallet convention, import accounting and separate integration boundaries.

**After R01–R07** · `0e228d6c075fcecea7f428173bb0c9e84b038da9109ea644bbfc55acdfcb353e`
