# Implementation Plan — Decide and audit agent requests

**openWallet · W11–W14 · Plan 13 of 14 · 2026-12-28**

**Plan approved by Brett · 2026-12-28 · Design and specification only** · Spec branch `define-mobile-wallet-workflows` · Provisional feature `029-mobile-agent-oversight`

[Planning review](../../requirements/mobile-speckit-planning.md) · [Handoff](spec.md) · [OpenSpec design](../../openspec/changes/define-mobile-agent-oversight/design.md) · [Coverage](../../openspec/changes/define-mobile-agent-oversight/coverage.md) · [Acceptance](acceptance.md)

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Summary

Bind each proposed operation to one current assignment and one chain of live grants. Reserve the last shared use once at admission. Reconstruct the later timeline without treating a review reminder, receipt or category as new authority.

Reviewers need the live grant chain, current policy, remaining limits and independent containment outcomes.

**Approved clarifications · 2026-12-28** · [A10](../../requirements/mobile-speckit-convergence.md#a10) · [A11](../../requirements/mobile-speckit-convergence.md#a11) · [Planned checks](quickstart.md#approved-clarification-checks)

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Technical Context

- **Platform and language** · Mobile wallet interactions with a wallet-owned service boundary. Use Python 3.12 and SQLite as the reference for offline service exercises. Keep the client and transport independent of that reference.
- **Primary dependencies** · Wallet core, current agent profile where applicable, holder verification and the authorities listed in [Research](research.md#evidence-and-dependencies).
- **Storage** · Wallet custody holds private keys. Persist authorized lifecycle records with the owning service. The client retains only the current permitted view.
- **Testing** · Offline fixture comparisons and contract tests under the existing Python test conventions. Obtain separate device and provider evidence later.
- **Performance and limits** · One confirmed use of the last shared allowance. Count distinct holders across keys. Preserve one dated disposition per reviewed grant, including outstanding results.
- **Scope** · 4 workflows, 4 requirements and 46 scenarios. The 73 original previews include 3 reused routes. Original tiers comprise 34 MVP, 25 Beta, 14 Future.

## Constitution Check

The assembly has no Spec Kit constitution. As in [017](../017-reference-custody/plan.md), apply the shared protocol and repository rules. The [spec leg instructions](../../AGENTS.md) record the Q7 contract placement exception.

| Check | Before research | After design |
| --- | --- | --- |
| Authority | Use the wallet’s current holder and grant semantics. | Recheck authority at use. Only a matching broker receipt can establish broker completion. Separate admission, bounded delivery, later hold and any outstanding provider action. |
| Contract ownership | Preserve pinned identifiers and consumer meanings. | The interaction document defines behavior only. Core and profile schemas, corpus and validator stay together in the code leg. |
| Reproducibility | Require offline fixtures and a pinned validator. | The guide separates document checks from later product evidence. Release identity and pins remain with the assembly. |

No governance exception is proposed. A change to authority, custody or a governed contract requires separate review before delivery.

## Project Structure

### Documentation

This feature stays in `specs/029-mobile-agent-oversight/`. Phase 0 records [decisions and dependency evidence](research.md). Phase 1 defines the [logical records](data-model.md), [interaction contracts](contracts/interactions.md) and [validation guide](quickstart.md). The [approved specification](spec.md) and [acceptance map](acceptance.md) control behavior.

### Source boundaries

Keep review, admission and sanitized audit responsibilities separate under the proposed `code/src/` service boundary. Model competing requests and delayed provider results in `code/tests/`. Preserve core and agent profile identifiers and the consuming service’s vocabulary.

Keep implementation and tests in the code leg. These paths identify proposed owners only. No source change, feature branch, delivery task list or rollout is authorized.

## Review sequence

**Inputs** · [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/plan.md) · [027-mobile-agent-management](../027-mobile-agent-management/plan.md) · [028-mobile-agent-protection](../028-mobile-agent-protection/plan.md).

**Wave two** · [W2-20](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-20-delegation-and-live-limits) · [W2-21](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-22-containment-and-external-confirmation) · [W2-24](../../openspec/changes/define-mobile-agent-oversight/design.md#w2-24-independent-agent-sign-in-decisions)

| Story | Proposed interaction boundaries | Planned evidence |
| --- | --- | --- |
| 1. Decide one bounded request | [FR-001](contracts/interactions.md#fr-001) · [FR-002](contracts/interactions.md#fr-002) | [SC-001](quickstart.md#1-decide-one-bounded-request) |
| 2. Review grants without extending them | [FR-003](contracts/interactions.md#fr-003) | [SC-002](quickstart.md#2-review-grants-without-extending-them) |
| 3. Reconstruct a task after an incident | [FR-004](contracts/interactions.md#fr-004) | [SC-003](quickstart.md#3-reconstruct-a-task-after-an-incident) |

## Proposed delivery sequence

1. Resolve reviewer assignment, live terms and holder separation before accepting the request version. Revalidate the grant chain and account for a shared allowance once at admission.
2. Correlate the receipt with that admission and append later holds and responses. Calculate review due dates independently from the expiry of each grant.

### If a dependency fails

Leave stale requests undecided and recheck the original operation when delivery is unknown. Continue to show unresolved provider outcomes after a review closes.
