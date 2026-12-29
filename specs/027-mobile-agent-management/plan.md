# Implementation Plan — Register agents and delegate work

**openWallet · W04–W06 · Plan 11 of 14 · 2026-12-28**

**Plan approved by Brett · 2026-12-28 · Design and specification only** · Spec branch `define-mobile-wallet-workflows` · Provisional feature `027-mobile-agent-management`

[Planning review](../../requirements/mobile-speckit-planning.md) · [Handoff](spec.md) · [OpenSpec design](../../openspec/changes/define-mobile-agent-management/design.md) · [Coverage](../../openspec/changes/define-mobile-agent-management/coverage.md) · [Acceptance](acceptance.md)

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Summary

Register an accountable workload against its entire declared composition before considering grants. Calculate effective access from current grants, group restrictions and every ancestor. Give each child an independent holder identity.

Every agent needs an accountable holder and independently verifiable authority before delegation.

**Approved clarifications · 2026-12-28** · [A10](../../requirements/mobile-speckit-convergence.md#a10) · [Planned checks](quickstart.md#approved-clarification-checks)

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Technical Context

- **Platform and language** · Mobile wallet interactions with a wallet-owned service boundary. Use Python 3.12 and SQLite as the reference for offline service exercises. Keep the client and transport independent of that reference.
- **Primary dependencies** · Wallet core, current agent profile where applicable, holder verification and the authorities listed in [Research](research.md#evidence-and-dependencies).
- **Storage** · Wallet custody holds private keys. Persist authorized lifecycle records with the owning service. The client retains only the current permitted view.
- **Testing** · Offline fixture comparisons and contract tests under the existing Python test conventions. Obtain separate device and provider evidence later.
- **Performance and limits** · One creation per registration attempt. Bound delegation by the narrowest remaining depth and shared budget. Revalidate each ancestor at approval and use.
- **Scope** · 3 workflows, 3 requirements and 38 scenarios. The 54 original previews include 2 reused routes. Original tiers comprise 22 MVP, 9 Beta, 23 Future.

## Constitution Check

The assembly has no Spec Kit constitution. As in [017](../017-reference-custody/plan.md), apply the shared protocol and repository rules. The [spec leg instructions](../../AGENTS.md) record the Q7 contract placement exception.

| Check | Before research | After design |
| --- | --- | --- |
| Authority | Use the wallet’s current holder and grant semantics. | A missing comparison blocks use without asserting drift. A confirmed change invalidates affected authority and descendants. Require explicit human issuance before resuming under a changed composition. |
| Contract ownership | Preserve pinned identifiers and consumer meanings. | The interaction document defines behavior only. Core and profile schemas, corpus and validator stay together in the code leg. |
| Reproducibility | Require offline fixtures and a pinned validator. | The guide separates document checks from later product evidence. Release identity and pins remain with the assembly. |

No governance exception is proposed. A change to authority, custody or a governed contract requires separate review before delivery.

## Project Structure

### Documentation

This feature stays in `specs/027-mobile-agent-management/`. Phase 0 records [decisions and dependency evidence](research.md). Phase 1 defines the [logical records](data-model.md), [interaction contracts](contracts/interactions.md) and [validation guide](quickstart.md). The [approved specification](spec.md) and [acceptance map](acceptance.md) control behavior.

### Source boundaries

Use wallet-owned workload and registry adapters under the proposed `code/src/` boundary. Consume the existing `code/contracts/openxwallet-agent-profile/` and core definitions without duplicating them in a mobile directory. Place future fixture comparisons in `code/tests/`.

Keep implementation and tests in the code leg. These paths identify proposed owners only. No source change, feature branch, delivery task list or rollout is authorized.

## Review sequence

**Inputs** · [026-mobile-wallet-workflows](../026-mobile-wallet-workflows/plan.md).

**Wave two** · [W2-19](../../openspec/changes/define-mobile-agent-management/design.md#w2-19-agent-identity-changes) · [W2-20](../../openspec/changes/define-mobile-agent-management/design.md#w2-20-delegation-and-live-limits) · [W2-24](../../openspec/changes/define-mobile-agent-management/design.md#w2-24-independent-agent-sign-in-decisions)

| Story | Proposed interaction boundaries | Planned evidence |
| --- | --- | --- |
| 1. Register a verified agent once | [FR-001](contracts/interactions.md#fr-001) | [SC-001](quickstart.md#1-register-a-verified-agent-once) |
| 2. See the actual effect of a group change | [FR-002](contracts/interactions.md#fr-002) | [SC-002](quickstart.md#2-see-the-actual-effect-of-a-group-change) |
| 3. Delegate a narrower task | [FR-003](contracts/interactions.md#fr-003) | [SC-003](quickstart.md#3-delegate-a-narrower-task) |

## Proposed delivery sequence

1. Resolve workload and custodian before comparing the complete composition. Create one wallet under the registration reference and leave grants empty.
2. Combine membership restrictions and holds per holder, then walk every ancestor before a child assignment. A pending review defers use to the oversight decision.

### If a dependency fails

Suspend the affected operation on missing evidence. Maintain confirmed cascade revocations across refresh and allow reissue only through fresh human authorization.
