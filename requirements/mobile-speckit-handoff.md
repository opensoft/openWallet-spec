# openWallet mobile Speckit handoff

**All 14 handoffs approved · 2026-12-28 · Design and specification only** · [14 approved plans](mobile-speckit-planning.md) · [Order](#order) · [Local files](#local-files) · [Joint decisions](#joint-decisions) · [Reused routes](#reused-routes) · [Adopted text](mobile-spec-adoption.md) · [Catalog](mobile-design-catalog.md) · [11 approved clarifications](mobile-speckit-convergence.md)

Brett approved the feature boundaries, dependency order, story priorities and planned acceptance checks for all 10 openPass and 4 openWallet features. This decision follows the formal adoption of the mobile OpenSpec changes on 2026-12-28. Implementation planning, product qualification and release remain separate.

This repository owns **4 features, 12 stories and 170 planned checks**. The combined set covers 56 workflows, 16 capabilities, 64 requirements, 45 stories and 778 scenarios. The companion index is `opensoft/openPass-spec/requirements/mobile-speckit-handoff.md`. Both indexes use the same order. Links open locally owned files.

## Order

Read the rows from top to bottom. A predecessor supplies a decision or record that the next feature relies on. A screen may also link forward to optional work. Follow that route only when its own checks are available. The two products start independently and meet in the last feature. The review order assigns no release date or tier.

| Order | Product and feature | Workflows | Direct predecessors | Checks |
| ---: | --- | --- | --- | ---: |
| 1 | openPass · 004 Sign in and open Personal | P01–P03 | Independent | 79 |
| 2 | openPass · 005 Save and use private items | P04–P10 | 004 | 83 |
| 3 | openPass · 006 Find, organize and recover items | P11–P16 | 004, 005 | 67 |
| 4 | openPass · 007 Share a login or a vault | P17–P20 | 004, 005 | 47 |
| 5 | openPass · 008 Move and back up Personal | P36–P37 | 004, 005, 006 | 31 |
| 6 | openPass · 009 Manage an account and its sessions | P27–P30 | 004, 007, 008 | 62 |
| 7 | openPass · 010 Recover access and limit device exposure | P31–P35 | 004, 005, 008, 009 | 64 |
| 8 | openPass · 011 Manage membership, succession and recovery | P38–P40 | 007, 009, 010 | 49 |
| 9 | openPass · 012 Review and fix security findings | P21–P26 | 005, 006, 009, 010 | 99 |
| 10 | openWallet · [026 Set up and recover a wallet](../specs/026-mobile-wallet-workflows/spec.md) | W01–W03 | Independent | 38 |
| 11 | openWallet · [027 Register agents and delegate work](../specs/027-mobile-agent-management/spec.md) | W04–W06 | 026 | 38 |
| 12 | openWallet · [028 Protect and contain agents](../specs/028-mobile-agent-protection/spec.md) | W07–W10 | 027 | 48 |
| 13 | openWallet · [029 Decide and audit agent requests](../specs/029-mobile-agent-oversight/spec.md) | W11–W14 | 026, 027, 028 | 46 |
| 14 | openPass · 013 Connect passkey and agent sign-ins | X01–X02 | 004, 005, 009, 026, 027, 028, 029 | 27 |

## Local files

| Feature | Source change | Stories | Review files |
| --- | --- | ---: | --- |
| [026-mobile-wallet-workflows](../specs/026-mobile-wallet-workflows/spec.md) | [define-mobile-wallet-workflows](../openspec/changes/define-mobile-wallet-workflows/proposal.md) | 3 | [Checks](../specs/026-mobile-wallet-workflows/acceptance.md) · [Quality](../specs/026-mobile-wallet-workflows/checklists/requirements.md) · [Decision](../openspec/changes/define-mobile-wallet-workflows/tasks.md#speckit-handoff) |
| [027-mobile-agent-management](../specs/027-mobile-agent-management/spec.md) | [define-mobile-agent-management](../openspec/changes/define-mobile-agent-management/proposal.md) | 3 | [Checks](../specs/027-mobile-agent-management/acceptance.md) · [Quality](../specs/027-mobile-agent-management/checklists/requirements.md) · [Decision](../openspec/changes/define-mobile-agent-management/tasks.md#speckit-handoff) |
| [028-mobile-agent-protection](../specs/028-mobile-agent-protection/spec.md) | [define-mobile-agent-protection](../openspec/changes/define-mobile-agent-protection/proposal.md) | 3 | [Checks](../specs/028-mobile-agent-protection/acceptance.md) · [Quality](../specs/028-mobile-agent-protection/checklists/requirements.md) · [Decision](../openspec/changes/define-mobile-agent-protection/tasks.md#speckit-handoff) |
| [029-mobile-agent-oversight](../specs/029-mobile-agent-oversight/spec.md) | [define-mobile-agent-oversight](../openspec/changes/define-mobile-agent-oversight/proposal.md) | 3 | [Checks](../specs/029-mobile-agent-oversight/acceptance.md) · [Quality](../specs/029-mobile-agent-oversight/checklists/requirements.md) · [Decision](../openspec/changes/define-mobile-agent-oversight/tasks.md#speckit-handoff) |

**Numbering** · The proposed folders follow a local check of existing spec directories, the last fetched main branches and local branch names across the projects. openPass starts at 004 after employee custody. openWallet starts at 026 to avoid existing assembly names through 025. The numbers are provisional until an authorized feature checkout confirms them.

**Working scope** · These approved specifications live in the current mobile spec worktrees. Each maps one adopted change to one feature. Brett separately approved all 14 plans on 2026-12-28 for design and specification only. No feature branch, paired code worktree, active feature selection or executable task list is part of this approval.

## Joint decisions

A return from another feature is evidence to verify. It cannot grant permission by itself. A missing dependency blocks the affected action while preserving unrelated access.

| Decision | Related cases | What the reviewer should see |
| --- | --- | --- |
| Delegation and review | [W06-12](../specs/027-mobile-agent-management/../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor) · [W08-12](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing) · [W11-10](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-13](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval) · [W13-11](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide) | Check the whole live chain, current terms and distinct reviewers. Neither a reminder nor reassignment creates another use. |
| Containment | [W04-13](../specs/027-mobile-agent-management/../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · [W05-12](../specs/027-mobile-agent-management/../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift) · [W07-12](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence) · [W09-13](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) · [W10-11](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · [W14-10](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes) | Distinguish a missing comparison from confirmed drift. Record which descendants and external actions still lack confirmation. A new key cannot restore a revoked grant. |
| Passkey sign-in | [W01-12](../specs/026-mobile-wallet-workflows/../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · [W03-15](../specs/026-mobile-wallet-workflows/../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference) · X01-13 · X01-14 | A login check lasts at most 60 seconds and cannot authorize linking or signing. openWallet keeps the key. A failed handoff preserves standalone openPass. |
| Agent sign-in | [W04-14](../specs/027-mobile-agent-management/../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision) · [W12-15](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · X02-12 · X02-13 | Both authorities must agree at admission. Earlier revocation prevents dispatch. Later revocation stops retries while the admitted outcome is reconciled once. |

## Reused routes

The source product lists each reused route once. The combined inventory has 621 previews, 574 distinct destinations and 47 reuses. Preserve the caller and the reviewed selection on return. Revalidate any authority that may have changed. A cancelled or expired request produces no new approval.

| From | Action | To | Destination feature | Return check |
| --- | --- | --- | --- | --- |
| [W01.13](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) | Link openPass | X01.1 | openPass · 013 Connect passkey and agent sign-ins | [W01-09](../specs/026-mobile-wallet-workflows/../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-09-link-one-intended-account) · A declined connection leaves wallet setup and standalone openPass available. |
| [W06.7](../openspec/changes/define-mobile-agent-management/coverage.md#w06) | Pending requests | [W12.1](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | openWallet · [029 Decide and audit agent requests](../specs/029-mobile-agent-oversight/spec.md) | [W06-08](../specs/027-mobile-agent-management/../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) · Show both holders and recheck current authority before a decision. |
| [W06.9](../openspec/changes/define-mobile-agent-management/coverage.md#w06) | Deny a request | [W12.14](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | openWallet · [029 Decide and audit agent requests](../specs/029-mobile-agent-oversight/spec.md) | [W06-08](../specs/027-mobile-agent-management/../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-08-decide-the-pending-task) · Denial closes the same request without issuing a child grant. |
| [W07.5](../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | Agent profile | [W05.3](../openspec/changes/define-mobile-agent-management/coverage.md#w05) | openWallet · [027 Register agents and delegate work](../specs/027-mobile-agent-management/spec.md) | [W07-06](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-06-inspect-the-right-wallet) · Use the exact wallet and organization when two names match. |
| [W07.10](../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | Expiring credentials | [W09.2](../openspec/changes/define-mobile-agent-protection/coverage.md#w09) | openWallet · [028 Protect and contain agents](../specs/028-mobile-agent-protection/spec.md) | [W07-09](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-09-follow-an-expiry-warning) · Keep the due credential attached to its wallet through rotation review. |
| [W07.11](../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | Renew a credential | [W09.6](../openspec/changes/define-mobile-agent-protection/coverage.md#w09) | openWallet · [028 Protect and contain agents](../specs/028-mobile-agent-protection/spec.md) | [W07-09](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-09-follow-an-expiry-warning) · Display only the verified renewal result for the selected credential. |
| [W07.14](../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | Suspend a branch | [W10.2](../openspec/changes/define-mobile-agent-protection/coverage.md#w10) | openWallet · [028 Protect and contain agents](../specs/028-mobile-agent-protection/spec.md) | [W07-10](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-10-investigate-before-containment) · Show the affected branch and wait for a separate suspension decision. |
| [W08.10](../openspec/changes/define-mobile-agent-protection/coverage.md#w08) | Review queue | [W13.1](../openspec/changes/define-mobile-agent-oversight/coverage.md#w13) | openWallet · [029 Decide and audit agent requests](../specs/029-mobile-agent-oversight/spec.md) | [W08-08](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) · Keep projected reviews distinct from existing assignments. |
| [W08.11](../openspec/changes/define-mobile-agent-protection/coverage.md#w08) | Rotation queue | [W09.1](../openspec/changes/define-mobile-agent-protection/coverage.md#w09) | openWallet · [028 Protect and contain agents](../specs/028-mobile-agent-protection/spec.md) | [W08-08](../specs/028-mobile-agent-protection/../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-08-inspect-proposed-work) · Previewing the queue cannot rotate a key. |
| [W12.3](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | All 200 agents | [W05.2](../openspec/changes/define-mobile-agent-management/coverage.md#w05) | openWallet · [027 Register agents and delegate work](../specs/027-mobile-agent-management/spec.md) | [W12-05](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) · Preserve distinct counts of agents and requests. |
| [W12.5](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | Agent profile | [W05.3](../openspec/changes/define-mobile-agent-management/coverage.md#w05) | openWallet · [027 Register agents and delegate work](../specs/027-mobile-agent-management/spec.md) | [W12-05](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-05-triage-without-changing-rights) · Opening the agent profile cannot alter authority. |
| [W12.9](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | Choose a login | X02.3 | openPass · 013 Connect passkey and agent sign-ins | [W12-15](../specs/029-mobile-agent-oversight/../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · Refuse admission after expiry. Display success only on the matching broker receipt. |

## Evidence and decision

For each feature, read its stories and edge cases, then follow each functional requirement into the planned checks. The linked OpenSpec case controls the complete outcome, including every additional condition. Use the original route map for tiers and review variants. W2-01 through W2-24 contribute 76 of the existing 778 checks.

Later qualification must distinguish verified, denied, interrupted and unknown outcomes. Exercise applicable paths with keyboard, enlarged text and a screen reader. Confirm named controls, text equivalents, focus on return, safe cancellation, redaction on lock and refusal of late replies. A missing provider or unqualified client remains an open dependency.

**Handoff decision** · Brett approved all 14 handoffs on 2026-12-28 without exclusions. “Approved all. Keep it design and spec only.” The [adopted requirement text](mobile-spec-adoption.md#reviewed-text) is unchanged. The quality checklists assess the documents only. No product results or delivery approvals follow from them.

## Reviewed drafts

openWallet passed all 13 strict checks. The pinned offline validator used temporary copies of the committed gate inputs after verifying that only line endings differed from the checkout. All 14 mobile changes also passed individual validation. The combined document review matched 778 distinct checks to 778 adopted scenarios and 47 returns to their original destinations. All 34 direct dependencies precede the features that use them. The OpenSpec fingerprint is unchanged.

The first SHA-256 identifies the 42 feature documents as reviewed. Read the features in the order above. For each, concatenate `spec.md`, `acceptance.md` and `checklists/requirements.md` as UTF-8 with LF line endings, retaining final newlines. Both indexes identify the same set.

**Reviewed set** · `f9507ee7bf34ef1addbb34484487ec6dfe293262e5977c7d4a8a879308556bba`

**Approval recorded** · `a27c21cd33ff7ab2bfc2791421e106356bee1dfe76997387adca1c6d7c6df762`

The second SHA-256 uses the same calculation after recording approval. Only the status line of each feature specification and the decision note in each quality checklist changed within this set. All 14 acceptance documents are unchanged.

### Approved clarification revision

The fingerprints above identify the original approval. Brett approved [A01–A11](mobile-speckit-convergence.md#decisions) on 2026-12-28 for design and specification only. The current handoff set uses the same file order.

**After A01–A11** · `2167bdfde086a885f1d26cdc15cdbc0b30c1e2ae70ce4312c40cca5e56bba78d`

### Readiness decision

[Approved readiness revision](mobile-speckit-readiness.md#approved-revision) · Brett approved R01–R07 for design and specification only on 2026-12-28. The current specifications retain the 64 requirements and 45 success criteria. The 004 decision rules make the browser retry explicit. The 008 success criterion includes unresolved rows and defines when import is complete.

**After R01–R07** · `8159b7584df77215f6dc411ab3e1e2e14c8ee3812c18b03c7cc7393ba9d3871a`
