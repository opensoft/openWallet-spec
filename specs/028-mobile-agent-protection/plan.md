# Implementation Plan — Protect and contain agents

**openWallet · W07–W10 · Plan 12 of 14 · 2026-12-28**

**Plan approved by Brett · 2026-12-28 · Design and specification only** · Spec branch `define-mobile-wallet-workflows` · Provisional feature `028-mobile-agent-protection`

[Planning review](../../requirements/mobile-speckit-planning.md) · [Handoff](spec.md) · [OpenSpec design](../../openspec/changes/define-mobile-agent-protection/design.md) · [Coverage](../../openspec/changes/define-mobile-agent-protection/coverage.md) · [Acceptance](acceptance.md)

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Summary

Show the affected agent branch before intervention. Keep policy preview, monitoring and enforcement distinct. Track replacement, cutover, old-key retirement and provider sign-out as separately evidenced steps.

A risk or containment decision needs the current holder, its composition and the affected grant chain.

**Approved clarifications · 2026-12-28** · [A10](../../requirements/mobile-speckit-convergence.md#a10) · [Planned checks](quickstart.md#approved-clarification-checks)

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Technical Context

- **Platform and language** · Mobile wallet interactions with a wallet-owned service boundary. Use Python 3.12 and SQLite as the reference for offline service exercises. Keep the client and transport independent of that reference.
- **Primary dependencies** · Wallet core, current agent profile where applicable, holder verification and the authorities listed in [Research](research.md#evidence-and-dependencies).
- **Storage** · Wallet custody holds private keys. Persist authorized lifecycle records with the owning service. The client retains only the current permitted view.
- **Testing** · Offline fixture comparisons and contract tests under the existing Python test conventions. Obtain separate device and provider evidence later.
- **Performance and limits** · One visible risk count per agent. Monitoring makes zero enforcement changes. A cutover has at most one switch even after an uncertain retirement.
- **Scope** · 4 workflows, 4 requirements and 48 scenarios. The 67 original previews include 6 reused routes. Original tiers comprise 21 MVP, 22 Beta, 24 Future.

## Constitution Check

The assembly has no Spec Kit constitution. As in [017](../017-reference-custody/plan.md), apply the shared protocol and repository rules. The [spec leg instructions](../../AGENTS.md) record the Q7 contract placement exception.

| Check | Before research | After design |
| --- | --- | --- |
| Authority | Use the wallet’s current holder and grant semantics. | A local hold does not prove provider sign-out or retirement. Keep the affected branch held until required evidence exists and review each eligible restoration separately. |
| Contract ownership | Preserve pinned identifiers and consumer meanings. | The interaction document defines behavior only. Core and profile schemas, corpus and validator stay together in the code leg. |
| Reproducibility | Require offline fixtures and a pinned validator. | The guide separates document checks from later product evidence. Release identity and pins remain with the assembly. |

No governance exception is proposed. A change to authority, custody or a governed contract requires separate review before delivery.

## Project Structure

### Documentation

This feature stays in `specs/028-mobile-agent-protection/`. Phase 0 records [decisions and dependency evidence](research.md). Phase 1 defines the [logical records](data-model.md), [interaction contracts](contracts/interactions.md) and [validation guide](quickstart.md). The [approved specification](spec.md) and [acceptance map](acceptance.md) control behavior.

### Source boundaries

Use proposed wallet policy, custody and incident adapters in `code/src/` with simulated provider boundaries in `code/tests/`. Preserve the agent profile vocabulary references in `code/contracts/openxwallet-agent-profile/`. The consuming service supplies the approval terms.

Keep implementation and tests in the code leg. These paths identify proposed owners only. No source change, feature branch, delivery task list or rollout is authorized.

## Review sequence

**Inputs** · [027-mobile-agent-management](../027-mobile-agent-management/plan.md).

**Wave two** · [W2-19](../../openspec/changes/define-mobile-agent-protection/design.md#w2-19-agent-identity-changes) · [W2-21](../../openspec/changes/define-mobile-agent-protection/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../../openspec/changes/define-mobile-agent-protection/design.md#w2-22-containment-and-external-confirmation)

| Story | Proposed interaction boundaries | Planned evidence |
| --- | --- | --- |
| 1. Contain the affected branch | [FR-001](contracts/interactions.md#fr-001) · [FR-004](contracts/interactions.md#fr-004) | [SC-001](quickstart.md#1-contain-the-affected-branch) |
| 2. Preview a policy before enforcing it | [FR-002](contracts/interactions.md#fr-002) | [SC-002](quickstart.md#2-preview-a-policy-before-enforcing-it) |
| 3. Replace a credential without switching twice | [FR-003](contracts/interactions.md#fr-003) | [SC-003](quickstart.md#3-replace-a-credential-without-switching-twice) |

## Proposed delivery sequence

1. Preview the current target set and consumer terms first. Keep monitoring without effects and require the identical reviewed binding for enforcement.
2. Record replacement proof before switching. For incidents, contain the branch first, then reconcile each provider and old-key receipt before separate restoration decisions.

### If a dependency fails

Keep the previous policy if activation fails. Never switch back to a compromised key or lift a local hold just because a provider is unavailable.
