# Implementation Plan — Set up and recover a wallet

**openWallet · W01–W03 · Plan 10 of 14 · 2026-12-28**

**Plan approved by Brett · 2026-12-28 · Design and specification only** · Spec branch `define-mobile-wallet-workflows` · Provisional feature `026-mobile-wallet-workflows`

[Planning review](../../requirements/mobile-speckit-planning.md) · [Handoff](spec.md) · [OpenSpec design](../../openspec/changes/define-mobile-wallet-workflows/design.md) · [Coverage](../../openspec/changes/define-mobile-wallet-workflows/coverage.md) · [Acceptance](acceptance.md)

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Summary

Resolve the holder’s existing wallet before creation. Prove custody separately on every device and represent each credential’s recovery coverage explicitly. Separate disclosure, delegated use, lookup, linking and platform sign-in.

The holder must distinguish device custody, identity claims, delegated authority and recovery eligibility.

**Approved clarifications · 2026-12-28** · [A01](../../requirements/mobile-speckit-convergence.md#a01) · [Planned checks](quickstart.md#approved-clarification-checks)

[R03](../../requirements/mobile-speckit-readiness.md#r03) · Use the repository root for the offline reference. Resolve the source-only modules through `src.mobile_wallet`. Keep the distribution package finder and Q7 files unchanged. Each planned test module has a feature-specific basename. Later evidence must cover collection in this feature and across the full suite.

## Technical Context

- **Platform and language** · Mobile wallet interactions with a wallet-owned service boundary. Use Python 3.12 and SQLite as the reference for offline service exercises. Keep the client and transport independent of that reference.
- **Primary dependencies** · Wallet core, current agent profile where applicable, holder verification and the authorities listed in [Research](research.md#evidence-and-dependencies).
- **Storage** · Wallet custody holds private keys. Persist authorized lifecycle records with the owning service. The client retains only the current permitted view.
- **Testing** · Offline fixture comparisons and contract tests under the existing Python test conventions. Obtain separate device and provider evidence later.
- **Performance and limits** · Resolve one wallet per resumed creation. Verify each endpoint once per request and report one outcome per credential. A lookup result is current for at most 60 seconds.
- **Scope** · 3 workflows, 3 requirements and 38 scenarios. The 54 original previews include 1 reused route. Original tiers comprise 34 MVP, 16 Beta, 4 Future.

## Constitution Check

The assembly has no Spec Kit constitution. As in [017](../017-reference-custody/plan.md), apply the shared protocol and repository rules. The [spec leg instructions](../../AGENTS.md) record the Q7 contract placement exception.

| Check | Before research | After design |
| --- | --- | --- |
| Authority | Use the wallet’s current holder and grant semantics. | A key proof alone cannot establish human presence, a verified claim or ongoing authority. Never move a device-bound credential. Keep the source until verified destination use and a separate removal choice. |
| Contract ownership | Preserve pinned identifiers and consumer meanings. | The interaction document defines behavior only. Core and profile schemas, corpus and validator stay together in the code leg. |
| Reproducibility | Require offline fixtures and a pinned validator. | The guide separates document checks from later product evidence. Release identity and pins remain with the assembly. |

No governance exception is proposed. A change to authority, custody or a governed contract requires separate review before delivery.

## Project Structure

### Documentation

This feature stays in `specs/026-mobile-wallet-workflows/`. Phase 0 records [decisions and dependency evidence](research.md). Phase 1 defines the [logical records](data-model.md), [interaction contracts](contracts/interactions.md) and [validation guide](quickstart.md). The [approved specification](spec.md) and [acceptance map](acceptance.md) control behavior.

### Source boundaries

Keep the wallet-owned service and provider interfaces separate from the mobile views. Use `code/src/` for future adapters and `code/tests/` for fixtures. Treat `code/contracts/openxwallet/` as a governed input. The device interface is proposed.

Keep implementation and tests in the code leg. These paths identify proposed owners only. No source change, feature branch, delivery task list or rollout is authorized.

## Review sequence

**Inputs** · Independent entry point.

**Wave two** · [W2-17](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-17-wallet-custody-and-recovery-readiness) · [W2-18](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-18-passkey-transfer-eligibility) · [W2-23](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-23-verified-passkey-handoff)

| Story | Proposed interaction boundaries | Planned evidence |
| --- | --- | --- |
| 1. Recognize the wallet and prepare a second device | [FR-001](contracts/interactions.md#fr-001) | [SC-001](quickstart.md#1-recognize-the-wallet-and-prepare-a-second-device) |
| 2. Choose what an app can learn or do | [FR-002](contracts/interactions.md#fr-002) | [SC-002](quickstart.md#2-choose-what-an-app-can-learn-or-do) |
| 3. Move eligible passkeys without losing a working login | [FR-003](contracts/interactions.md#fr-003) | [SC-003](quickstart.md#3-move-eligible-passkeys-without-losing-a-working-login) |

## Proposed delivery sequence

1. Resolve the holder and compare independent endpoint proofs before issuing a coverage list. Recheck withdrawal immediately before accepting a recovery decision.
2. Minimize disclosure by audience. Require a distinct grant for continued use. Offer transfer only for covered eligible credentials and confirm destination use per site.

### If a dependency fails

Disable an unsupported integration independently. Retain working originals, show unresolved site exposure and direct device-bound cases to site enrollment.
