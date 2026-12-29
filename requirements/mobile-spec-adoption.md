# openWallet mobile OpenSpec adoption

**Formally adopted · 2026-12-28 · Design and specification only** · [Design catalog](mobile-design-catalog.md) · [Approved Speckit handoff](mobile-speckit-handoff.md) · [Changes in this repository](#changes-in-this-repository) · [Linked decisions](#linked-decisions) · [Reviewed text](#reviewed-text)

Brett formally approved all 14 mobile OpenSpec changes on 2026-12-28 without exclusions. The decision adopts 64 requirements and 778 acceptance scenarios as target behavior for P01–P40, W01–W14 and X01–X02, including both linked sign-ins and all 24 wave-two decisions. This repository owns 14 workflows and 170 scenarios. The companion record is in `opensoft/openPass-spec/requirements/mobile-spec-adoption.md`.

| Decision scope | Workflows | Changes | Capabilities | Requirements | Scenarios |
| --- | ---: | ---: | ---: | ---: | ---: |
| openPass · P01–P40 | 40 | 9 | 11 | 48 | 581 |
| openWallet · W01–W14 | 14 | 4 | 4 | 14 | 170 |
| openPass handoffs · X01–X02 | 2 | 1 | 1 | 2 | 27 |
| **Combined** | 56 | 14 | 16 | 64 | 778 |

**Decision record** · Brett confirmed “Approved all. Keep it design and spec only.” The decision applies to the [reviewed text](#reviewed-text) in both repositories. No workflow, requirement or scenario was held. Implementation, qualification and release remain outside this approval.

The [wave-one designs](mobile-design-catalog.md#batch-review) and [wave-two policy choices](mobile-design-catalog.md#dependencies-for-wave-two) are already approved. W2-01–W2-24 contribute 76 scenarios within the total. The 621 illustrated routes include 574 distinct destinations and 47 reuses. Their 250 MVP, 251 Beta and 120 Future labels preserve the original suggestions. Approval sets no shipping order or client availability.

## Changes in this repository

Each entry links the adopted requirements, the route map and the reasoning for the decision. The product named here owns its criteria. The review column explains which existing authority applies and what evidence a later test would need. A cross-reference does not adopt another change.

| IDs | Change | Scenarios | Review |
| --- | --- | ---: | --- |
| [W01–W03](#w01-w03) | [Wallet setup, identity and passkey continuity](../openspec/changes/define-mobile-wallet-workflows/proposal.md) | 38 | [Rules and checks](../openspec/changes/define-mobile-wallet-workflows/design.md#review-before-adoption) |
| [W04–W06](#w04-w06) | [Agent identities, groups and delegation](../openspec/changes/define-mobile-agent-management/proposal.md) | 38 | [Rules and checks](../openspec/changes/define-mobile-agent-management/design.md#review-before-adoption) |
| [W07–W10](#w07-w10) | [Agent risk, policies, rotation and response](../openspec/changes/define-mobile-agent-protection/proposal.md) | 48 | [Rules and checks](../openspec/changes/define-mobile-agent-protection/design.md#review-before-adoption) |
| [W11–W14](#w11-w14) | [Agent requests, approvals, reviews and audit](../openspec/changes/define-mobile-agent-oversight/proposal.md) | 46 | [Rules and checks](../openspec/changes/define-mobile-agent-oversight/design.md#review-before-adoption) |

## Linked decisions

The products share two boundaries. Each row names the cases on both sides. Links open the cases owned here. The other IDs resolve in the companion record.

| Handoff | Matching cases | Joint decision |
| --- | --- | --- |
| W01.13 → X01.1 | [W01-12](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · [W03-15](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference) · X01-13 · X01-14 | A check may return a bounded result for up to 60 seconds. A separate confirmation can create a check-only binding. Linking and signing each need their own approval. openWallet retains the keys. X01.5 and X01.18 return to P04.1 and P03.1 without automatic fallback. |
| W12.9 → X02.3 | [W04-14](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision) · [W12-15](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · X02-12 · X02-13 | Both products must authorize the same enrolled operation at admission. A prior refusal means no dispatch. A later revocation stops further use and leaves one bounded outcome to reconcile. The example report enables no connector. |

### Related wallet requirements

Keep the [wallet core](../openspec/specs/openxwallet/spec.md) and [agent profile](../openspec/specs/openxwallet-agent-profile/spec.md) in force. A key proves only what its custody evidence supports. Missing evidence blocks use. Confirmed drift revokes affected descendants and requires fresh human issuance. Key retirement, provider sign-out and restoration have separate outcomes. Provider, lookup, proof and drift proposals retain their own decisions.

## Acceptance boundaries

For every linked scenario, evaluate the stated precondition, action and observable outcome on each supported client. Preserve the initiating account and return destination. Check keyboard and screen-reader labels, readable states at larger text sizes and focus on cancellation. Cancelling before submission leaves confirmed state unchanged. Resolve an uncertain submission against its original receipt before retry. Lock or loss of access retires protected views and stale results. Retain only authorized recovery state.

The active changes hold the adopted mobile requirements. This approval leaves those changes open for later delivery. Current specifications, evidence and release controls stay as they are. Brett separately approved the [14 Speckit handoffs](mobile-speckit-handoff.md#evidence-and-decision) on 2026-12-28 for design and specification only. Implementation still requires its own authorization and product and security review. Record later results by scenario, client, version and observed outcome. Archive only after the corresponding work and assembly update have landed.

## Requirement ranges

<a id="w01-w03"></a>

### W01–W03 Wallet setup, identity and passkey continuity

[Route map](../openspec/changes/define-mobile-wallet-workflows/coverage.md) · [Decision checklist](../openspec/changes/define-mobile-wallet-workflows/tasks.md#formal-specification-decision) · [W2-17](../openspec/changes/define-mobile-wallet-workflows/design.md#w2-17-wallet-custody-and-recovery-readiness) · [W2-18](../openspec/changes/define-mobile-wallet-workflows/design.md#w2-18-passkey-transfer-eligibility) · [W2-23](../openspec/changes/define-mobile-wallet-workflows/design.md#w2-23-verified-passkey-handoff)

- [W01 Wallet onboarding](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding) · W01-01…W01-12 · 12 scenarios
- [W02 Identity and authorities](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities) · W02-01…W02-11 · 11 scenarios
- [W03 Passkey transfer and recovery](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery) · W03-01…W03-15 · 15 scenarios

<a id="w04-w06"></a>

### W04–W06 Agent identities, groups and delegation

[Route map](../openspec/changes/define-mobile-agent-management/coverage.md) · [Decision checklist](../openspec/changes/define-mobile-agent-management/tasks.md#formal-specification-decision) · [W2-19](../openspec/changes/define-mobile-agent-management/design.md#w2-19-agent-identity-changes) · [W2-20](../openspec/changes/define-mobile-agent-management/design.md#w2-20-delegation-and-live-limits) · [W2-24](../openspec/changes/define-mobile-agent-management/design.md#w2-24-independent-agent-sign-in-decisions)

- [W04 Agent registration](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w04-agent-registration) · W04-01…W04-14 · 14 scenarios
- [W05 Agent directory and groups](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups) · W05-01…W05-12 · 12 scenarios
- [W06 Subagent delegation](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation) · W06-01…W06-12 · 12 scenarios

<a id="w07-w10"></a>

### W07–W10 Agent risk, policies, rotation and response

[Route map](../openspec/changes/define-mobile-agent-protection/coverage.md) · [Decision checklist](../openspec/changes/define-mobile-agent-protection/tasks.md#formal-specification-decision) · [W2-19](../openspec/changes/define-mobile-agent-protection/design.md#w2-19-agent-identity-changes) · [W2-21](../openspec/changes/define-mobile-agent-protection/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../openspec/changes/define-mobile-agent-protection/design.md#w2-22-containment-and-external-confirmation)

- [W07 Agent security](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w07-agent-security) · W07-01…W07-12 · 12 scenarios
- [W08 Security policies](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w08-security-policies) · W08-01…W08-12 · 12 scenarios
- [W09 Credential rotation](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation) · W09-01…W09-13 · 13 scenarios
- [W10 Compromised agent](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent) · W10-01…W10-11 · 11 scenarios

<a id="w11-w14"></a>

### W11–W14 Agent requests, approvals, reviews and audit

[Route map](../openspec/changes/define-mobile-agent-oversight/coverage.md) · [Decision checklist](../openspec/changes/define-mobile-agent-oversight/tasks.md#formal-specification-decision) · [W2-20](../openspec/changes/define-mobile-agent-oversight/design.md#w2-20-delegation-and-live-limits) · [W2-21](../openspec/changes/define-mobile-agent-oversight/design.md#w2-21-approval-rules-and-reviewer-changes) · [W2-22](../openspec/changes/define-mobile-agent-oversight/design.md#w2-22-containment-and-external-confirmation) · [W2-24](../openspec/changes/define-mobile-agent-oversight/design.md#w2-24-independent-agent-sign-in-decisions)

- [W11 Agent access requests](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests) · W11-01…W11-10 · 10 scenarios
- [W12 Approval Center](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center) · W12-01…W12-15 · 15 scenarios
- [W13 Permission reviews](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews) · W13-01…W13-11 · 11 scenarios
- [W14 Agent activity and audit](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit) · W14-01…W14-10 · 10 scenarios

## Local validation

OpenSpec 1.12.0 passed strict validation for 4 mobile changes individually and all 13 local items. The offline wallet gate used the pinned package and a temporary copy of the committed validator inputs after checking that the checkout differed only by line endings. It validated this worktree without changing the lockfile.

The combined review matched all 621 original preview IDs, release suggestions and destinations to the source inventory. All 778 scenarios have a route or detailed review mapping. Both records match the same requirement text. This checks the documents only. Product, device and release evidence remain separate.

## Reviewed text

Both records identify the same approved text. Compute SHA-256 over the concatenated UTF-8 contents of the 16 mobile `spec.md` files using LF line endings, once per capability in P, W, X order. P01, P02 and P03 each have a file. Other groups each have one. Keep the final newline of each file. The individual rows below use the same rule within each group.

`ebd211cf85b9d9f46c5cdc46a0ca1bdef7e9865ee6a2a9d3a5ad7b8b4afa591a`

| Group | SHA-256 |
| --- | --- |
| W01–W03 | `fd8ec5c02ff2a5441cb29b22fc6e7e0781ec21cc06d3708ca8aef13844cf1068` |
| W04–W06 | `16b9b7ff383aaf3dc29009a09c83d8ab0f9ec9c583460cc059b2e35e2a3e48c8` |
| W07–W10 | `ed53990ae60f919f2df58e2e5392c8b5b2ae3e18a3b4dd61cac78f589e2c1d2f` |
| W11–W14 | `bfae09f12f44627e40d0e46832be07abf04ed4c8a56f9ffce2e2e46d72f6d82d` |
