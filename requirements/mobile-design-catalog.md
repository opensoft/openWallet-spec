# openWallet mobile design catalog
<!-- deferred-future:start -->

[Deferred Future decisions](mobile-deferred-future.md) · [Combination register](mobile-deferred-future.csv) · **Design approved by Brett on 2026-12-29** · 166 local combinations across 65 previews. All 394 across both products remain deferred for delivery. The approved MVP and Beta decisions and delivery scope are unchanged.

<!-- deferred-future:end -->
<!-- deferred-beta:start -->

[Deferred Beta decisions](mobile-deferred-beta.md) · [Combination register](mobile-deferred-beta.csv) · **Design approved by Brett on 2026-12-29** · 59 local combinations across 26 previews. All 489 across both products remain deferred for delivery. The previous MVP decisions and approved scope are unchanged.

<!-- deferred-beta:end -->

[Deferred MVP decisions](mobile-deferred-mvp.md) · [Passkey decisions](mobile-deferred-mvp.md#passkeys) · **Design approved** · Seven openWallet combinations on five screens · 21 across both products. Brett approved D1–D6 on 2026-12-29 for design and specification only. All 21 remain deferred for delivery.

[Delivery evidence closure approved](mobile-delivery-evidence-closure.md) · [Delivery evidence reconciliation approved](mobile-delivery-evidence-reconciliation.md) · [Delivery evidence handoff approved](mobile-delivery-evidence-handoff.md) · [Delivery evidence readiness approved](mobile-delivery-evidence-readiness.md) · [Delivery evidence plan approved](mobile-delivery-evidence.md) · [Delivery dependencies approved](mobile-delivery-dependencies.md) · [Delivery scope approved](mobile-delivery-scope.md) · [Delivery handoff approved](mobile-delivery-handoff.md) · [Delivery readiness approved](mobile-delivery-readiness.md) · [Delivery plan approved](mobile-delivery-plan.md) · [Delivery baseline approved](mobile-delivery-baseline.md) · [Implementation readiness approved](mobile-speckit-readiness.md) · [11 approved clarifications](mobile-speckit-convergence.md) · [14 approved task lists](mobile-speckit-tasks.md) · [14 approved plans](mobile-speckit-planning.md) · [Approved Speckit handoff](mobile-speckit-handoff.md) · [Formal OpenSpec adoption](mobile-spec-adoption.md) · [Wave two approvals](#dependencies-for-wave-two) · [Wave one approvals](#batch-review) · [Proposals](#workflow-coverage) · [Review index](#workflow-index) · [Linked sign-ins](#linked-sign-ins)

This is the wallet companion to `opensoft/openPass-spec` → `requirements/mobile-design-catalog.md`. Use the same W identifiers in both repositories. The owner of a workflow maintains its criteria and mapping here. The [joint approval](mobile-spec-adoption.md) covers W01–W14 and the linked X01 and X02 requirements owned by openPass.

**W01–W14 designs approved in wave one · 8 wave-two decisions approved · Mobile OpenSpec adopted on 2026-12-28 · Spec Kit handoffs, plans and task lists for all 14 features approved on 2026-12-28 for design and specification only**

Brett approved [all 11 Spec Kit clarifications](mobile-speckit-convergence.md#decisions) on 2026-12-28 for design and specification only. They refine the existing workflows and checks.

Brett approved [all seven implementation readiness decisions](mobile-speckit-readiness.md#approved-decisions) on 2026-12-28. The 101 reviewer checks cover the written requirements only. All 302 implementation tasks remain open.

Brett approved [all six delivery baseline decisions](mobile-delivery-baseline.md#approved-decisions) for all 14 features on 2026-12-28. Approval covers design and specification only. Delivery selection and implementation remain deferred.

Brett approved [all six delivery planning decisions](mobile-delivery-plan.md#approved-decisions) for all 14 features on 2026-12-28. The approval covers delivery order, scope and evidence requirements for design and specification only. Implementation, product testing and release remain deferred.

Brett approved [all six delivery readiness decisions](mobile-delivery-readiness.md#approved-decisions) and all 70 written criteria across the 14 features on 2026-12-28 for design and specification only. All 43 mobile OpenSpec items and 302 implementation tasks remain open.

Brett approved [all six delivery handoff decisions](mobile-delivery-handoff.md#approved-decisions), the 14 handoffs, 90 interaction examples and both blank decision templates on 2026-12-28. Approval covers design and specification only. No delivery scope was selected.

Brett subsequently approved [DS01–DS06 and all 14 delivery scope selections](mobile-delivery-scope.md#approved-decisions) on 2026-12-28 for design and specification only. The 2,255 rows comprise 754 in First, 597 in Next and 904 deferred. Implementation and execution remain on hold.

Brett approved [DR01–DR06 and all 49 dependency decisions](mobile-delivery-dependencies.md#approved-decisions) across all 14 features on 2026-12-28 for design and specification only. The 32 First and 17 cumulative Next comparisons preserve the approved scope and all dependency holds. Implementation, product testing and release remain deferred.

Brett approved [EP01–EP06 and the delivery evidence plans](mobile-delivery-evidence.md#approved-decisions) for all 14 features on 2026-12-28 for design and specification only. The 1,755 planned observations include 1,141 in First and 614 additions in Next. Both worksheets remain blank. All evidence remains open and all execution holds remain in force.

Brett approved [CL01–CL06 and the delivery evidence closure specifications](mobile-delivery-evidence-closure.md#approved-decisions) for all 14 features and all six registers on 2026-12-29 for design and specification only. This completes the written evidence review for First and cumulative Next. All 1,755 planned observations remain unobserved. Evidence collection, transfer, implementation, testing and release remain on hold.

Brett approved [EC01–EC06 and the delivery evidence reconciliations](mobile-delivery-evidence-reconciliation.md#approved-decisions) for all 14 features on 2026-12-28 for design and specification only. The 1,755 expected plan IDs match the 39 client packets across First and cumulative Next. Evidence collection, transfer, implementation, product testing and release remain on hold.

Brett approved [EH01–EH06 and the delivery evidence handoffs](mobile-delivery-evidence-handoff.md#approved-decisions) for all 14 features on 2026-12-28 for design and specification only. The 39 client packets cover 1,755 planned observations across First and cumulative Next. Both transfer sheets remain blank. Evidence collection, implementation, product testing and release remain on hold.

Brett approved [ER01–ER06 and the delivery evidence readiness assessments](mobile-delivery-evidence-readiness.md#approved-decisions) for all 14 features on 2026-12-28 for design and specification only. First and cumulative Next retain all exclusions and evidence requirements. Evidence collection, implementation, product testing and release remain on hold.

[W01 Wallet onboarding](#w01-wallet-onboarding) · [W02 Identity and authorities](#w02-identity-and-authorities) · [W03 Passkey transfer and recovery](#w03-passkey-transfer-and-recovery)

[W04 Agent registration](#w04-agent-registration) · [W05 Agent directory and groups](#w05-agent-directory-and-groups) · [W06 Subagent delegation](#w06-subagent-delegation) · [W07 Agent security](#w07-agent-security) · [W08 Security policies](#w08-security-policies) · [W09 Credential rotation](#w09-credential-rotation) · [W10 Compromised agent](#w10-compromised-agent) · [W11 Agent access requests](#w11-agent-access-requests) · [W12 Approval Center](#w12-approval-center) · [W13 Permission reviews](#w13-permission-reviews) · [W14 Agent activity and audit](#w14-agent-activity-and-audit)

## Batch review

**All 14 wallet designs approved.** Brett approved groups D and E as part of the combined A–F review. Formal adoption is recorded separately. Implementation, testing and release remain open. Open a workflow for its original illustrations or a scenario range for the criteria. The written decisions govern any difference in the earlier artwork. Timers and organizations are examples.

| Group | Review | Approved design decision | Criteria |
| --- | --- | --- | --- |
| D · Wallet and identity | [W01 Wallet onboarding](#w01-wallet-onboarding) | Check identity, phone registration and independent recovery readiness separately. Keep linking optional. | [W01-01…W01-10](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding) |
| D · Wallet and identity | [W02 Identity and authorities](#w02-identity-and-authorities) | Distinguish proving identity, disclosing chosen claims and granting continuing authority. | [W02-01…W02-10](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities) |
| D · Wallet and identity | [W03 Passkey transfer and recovery](#w03-passkey-transfer-and-recovery) | Verify receiving devices and site access before retirement. Identify credentials requiring reenrollment. | [W03-01…W03-10](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery) |
| E · Agent controls | [W04 Agent registration](#w04-agent-registration) | Verify the declared composition and accountable owner before granting agent authority. | [W04-01…W04-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w04-agent-registration) |
| E · Agent controls | [W05 Agent directory and groups](#w05-agent-directory-and-groups) | Preview policy and group changes and preserve unrelated permissions. | [W05-01…W05-11](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups) |
| E · Agent controls | [W06 Subagent delegation](#w06-subagent-delegation) | Require a distinct child and a narrower grant. Invalidate dependent access when a parent loses authority. | [W06-01…W06-11](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation) |
| E · Agent controls | [W07 Agent security](#w07-agent-security) | Explain risk using evidence, freshness and uncertainty. Recalculate only on confirmed changes. | [W07-01…W07-11](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w07-agent-security) |
| E · Agent controls | [W08 Security policies](#w08-security-policies) | Preview a policy, monitor it or explicitly authorize enforcement. | [W08-01…W08-11](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w08-security-policies) |
| E · Agent controls | [W09 Credential rotation](#w09-credential-rotation) | Confirm replacement, cutover and retirement separately. Keep unresolved old keys visible. | [W09-01…W09-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation) |
| E · Agent controls | [W10 Compromised agent](#w10-compromised-agent) | Contain an affected branch and restore only a verified agent with newly approved access. | [W10-01…W10-10](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent) |
| E · Agent controls | [W11 Agent access requests](#w11-agent-access-requests) | Bind an action to a named task with time and use limits. A single read cannot extend those limits. | [W11-01…W11-09](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests) |
| E · Agent controls | [W12 Approval Center](#w12-approval-center) | Only an assigned reviewer may decide a current request. Alerts and categories convey no authority. | [W12-01…W12-12](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center) |
| E · Agent controls | [W13 Permission reviews](#w13-permission-reviews) | Keep review deadlines independent of grant expiry. Escalation changes the reviewer only. | [W13-01…W13-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews) |
| E · Agent controls | [W14 Agent activity and audit](#w14-agent-activity-and-audit) | Trace a task through its grants, results and responses without exposing private content. | [W14-01…W14-09](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit) |

### Dependencies for wave two

**All eight wallet decisions approved.** Brett approved W2-17 through W2-24 and their policy choices as part of the full wave-two review. W2-17 through W2-24 add 22 wallet scenarios to the 148 wave-one cases. W2-23 and W2-24 also have openPass criteria in the companion catalog. Both are approved across the two products. The scenarios below describe expected behavior, including what to show if a prerequisite is missing.

[Wallet custody and transfer](#wallet-custody-and-transfer) · [Agent decisions](#agent-decisions) · [Joint sign-in decisions](#joint-sign-in-decisions)

#### Wallet custody and transfer

##### W2-17 Wallet custody and recovery readiness

Require verified custody for each endpoint and independent approval before designating a recovery device. Show exactly which credentials it covers.

**“Recovery setup incomplete”** · [W01](#w01-wallet-onboarding), [W02](#w02-identity-and-authorities), [W03](#w03-passkey-transfer-and-recovery). Verify the distinct recovery device. Show the number of eligible credentials it protects.

**Before qualification** · Verified endpoint, holder and custody limits.

[Wallet setup, identity and passkey continuity](../openspec/changes/define-mobile-wallet-workflows/design.md#w2-17-wallet-custody-and-recovery-readiness) · [W01-11](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices) · [W02-11](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope) · [W03-11](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-11-withdraw-a-missing-endpoint)

##### W2-18 Passkey transfer eligibility

Keep device-bound credentials on their original device. Offer eligible transfer only between verified, compatible wallet endpoints.

**“Set up a new passkey at this site”** · [W03](#w03-passkey-transfer-and-recovery). Exclude device-bound entries. Verify each successful move before offering source removal.

**Before qualification** · Eligible registration, site and endpoint support.

[Wallet setup, identity and passkey continuity](../openspec/changes/define-mobile-wallet-workflows/design.md#w2-18-passkey-transfer-eligibility) · [W03-12](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [W03-13](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer) · [W03-14](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-14-describe-remaining-site-exposure)

#### Agent decisions

##### W2-19 Agent identity changes

Suspend unverifiable use and immediately revoke grants and descendants on any confirmed composition change. Require a fresh human issuance decision.

**“Agent changed · new approval required”** · [W04](#w04-agent-registration), [W05](#w05-agent-directory-and-groups), [W07](#w07-agent-security). Revoke the affected chain on confirmed change. Require a named human to issue fresh access.

**Before qualification** · Declared components, current attestation and revocation evidence.

[Agent identities, groups and delegation](../openspec/changes/define-mobile-agent-management/design.md#w2-19-agent-identity-changes) · [W04-13](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift) · [W05-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift)

[Agent risk, policies, rotation and response](../openspec/changes/define-mobile-agent-protection/design.md#w2-19-agent-identity-changes) · [W07-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-12-show-incomplete-containment-evidence)

##### W2-20 Delegation and live limits

Recheck the complete grant chain when approving and using a task. Make the last remaining use available only once across descendants.

**“Parent access could not be verified”** · [W06](#w06-subagent-delegation), [W11](#w11-agent-access-requests), [W12](#w12-approval-center). Stop the action. Check each ancestor, enforce distinct holders and consume the shared final use once.

**Before qualification** · Live chain and shared use limit.

[Agent requests, approvals, reviews and audit](../openspec/changes/define-mobile-agent-oversight/design.md#w2-20-delegation-and-live-limits) · [W11-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-13](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval)

[Agent identities, groups and delegation](../openspec/changes/define-mobile-agent-management/design.md#w2-20-delegation-and-live-limits) · [W06-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor)

##### W2-21 Approval rules and reviewer changes

Read approval terms from the consuming system’s one current vocabulary. Require renewed review when the binding, policy or assigned reviewer changes.

**“Approval rule unavailable”** · [W08](#w08-security-policies), [W12](#w12-approval-center), [W13](#w13-permission-reviews). Refresh the binding and reviewer. Reject unsupported terms without substituting local rules.

**Before qualification** · Consuming system’s current vocabulary and reviewer.

[Agent requests, approvals, reviews and audit](../openspec/changes/define-mobile-agent-oversight/design.md#w2-21-approval-rules-and-reviewer-changes) · [W12-14](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-14-refuse-an-unknown-approval-meaning) · [W13-11](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)

[Agent risk, policies, rotation and response](../openspec/changes/define-mobile-agent-protection/design.md#w2-21-approval-rules-and-reviewer-changes) · [W08-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing)

##### W2-22 Containment and external confirmation

Track wallet suspension, grant revocation, provider sign-out and old credential retirement independently. Keep incident recovery blocked on missing evidence.

**“Provider sign-out unconfirmed”** · [W09](#w09-credential-rotation), [W10](#w10-compromised-agent), [W14](#w14-agent-activity-and-audit). Check only the missing step. Preserve the incident hold while remote access or retired keys remain uncertain.

**Before qualification** · Independent external status and rejection of the old credential.

[Agent requests, approvals, reviews and audit](../openspec/changes/define-mobile-agent-oversight/design.md#w2-22-containment-and-external-confirmation) · [W14-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes)

[Agent risk, policies, rotation and response](../openspec/changes/define-mobile-agent-protection/design.md#w2-22-containment-and-external-confirmation) · [W09-13](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) · [W10-11](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)

#### Joint sign-in decisions

##### W2-23 Verified passkey handoff

Keep lookup, linking and sign-in separate. Offer a passkey only for the verified caller, account and relying party with a compatible provider.

**“Check in openWallet”** · 04, 11, 34, 48, [W01](#w01-wallet-onboarding), [W03](#w03-passkey-transfer-and-recovery). Distinguish unknown from no match. Keep unlink and independent passwords available.

**Before qualification** · Provider contract, account and verified site or app.

[Wallet setup, identity and passkey continuity](../openspec/changes/define-mobile-wallet-workflows/design.md#w2-23-verified-passkey-handoff) · [W01-12](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · [W03-15](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-15-retire-a-replaced-reference)

openPass · X01-13, X01-14

##### W2-24 Independent agent sign-in decisions

Allow one enrolled broker operation only when the wallet grant and an independent openPass decision still match. Keep the sign-in unavailable otherwise.

**“Agent sign-in unavailable”** · 49, [W04](#w04-agent-registration), [W06](#w06-subagent-delegation), [W11](#w11-agent-access-requests), [W12](#w12-approval-center), [W14](#w14-agent-activity-and-audit). Deny before reading credentials if either decision is missing. Record in-flight outcomes separately.

**Before qualification** · Enrolled workload, fresh proof, limited grant and permitted connector.

[Agent requests, approvals, reviews and audit](../openspec/changes/define-mobile-agent-oversight/design.md#w2-24-independent-agent-sign-in-decisions) · [W12-15](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities)

[Agent identities, groups and delegation](../openspec/changes/define-mobile-agent-management/design.md#w2-24-independent-agent-sign-in-decisions) · [W04-14](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-14-request-the-independent-broker-decision)

openPass · X02-12, X02-13

**Approval scope.** The approved designs retain the prerequisites listed above. A missing service, platform or policy keeps only its dependent action unavailable. A design decision does not close the qualification tasks. [Return to the approval record](#dependencies-for-wave-two).

## W01 Wallet onboarding

**Design approved** · [D3 · Work sign-in · W01.4–5](../specs/026-mobile-wallet-workflows/deferred-mvp.md#work-account) · [Joint decisions](mobile-deferred-mvp.md#decisions)

**Wave two approvals** · [W2-17](#w2-17-wallet-custody-and-recovery-readiness) · [W2-23](#w2-23-verified-passkey-handoff)

**Design approved · 18 MVP** · [Workflow](../openspec/changes/define-mobile-wallet-workflows/design.md#wallet-w01-wallet-onboarding) · [Preview mapping](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) · [Adopted criteria W01-01 to W01-12](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding)

Start with an existing account or creation, confirm the wallet identity and separately qualify this phone. Return home after recovery setup or optional linking, preserving incomplete steps.

| [W01.1 · First launch](mobile-previews/W01-01.png) | [W01.2 · Create a wallet](mobile-previews/W01-02.png) | [W01.3 · Confirm email](mobile-previews/W01-03.png) |
| --- | --- | --- |
| ![First launch — Resolve the wallet before creation](mobile-previews/W01-01.png) | ![Create a wallet — Resolve the wallet before creation](mobile-previews/W01-02.png) | ![Confirm email — Resolve the wallet before creation](mobile-previews/W01-03.png) |

| [W01.4 · Work account](mobile-previews/W01-04.png) | [W01.5 · Verify identity](mobile-previews/W01-05.png) | [W01.6 · Check this phone](mobile-previews/W01-06.png) |
| --- | --- | --- |
| ![Work account — Validate a managed identity](mobile-previews/W01-04.png) | ![Verify identity — Validate a managed identity](mobile-previews/W01-05.png) | ![Check this phone — Register this exact phone](mobile-previews/W01-06.png) |

| [W01.7 · Register trusted phone](mobile-previews/W01-07.png) | [W01.8 · Wallet ready](mobile-previews/W01-08.png) | [W01.9 · Recovery setup](mobile-previews/W01-09.png) |
| --- | --- | --- |
| ![Register trusted phone — Register this exact phone](mobile-previews/W01-07.png) | ![Wallet ready — Register this exact phone](mobile-previews/W01-08.png) | ![Recovery setup — Check an independent recovery device](mobile-previews/W01-09.png) |

| [W01.10 · Match devices](mobile-previews/W01-10.png) | [W01.11 · Approve on tablet](mobile-previews/W01-11.png) | [W01.12 · Recovery status](mobile-previews/W01-12.png) |
| --- | --- | --- |
| ![Match devices — Check an independent recovery device](mobile-previews/W01-10.png) | ![Approve on tablet — Check an independent recovery device](mobile-previews/W01-11.png) | ![Recovery status — Check an independent recovery device](mobile-previews/W01-12.png) |

| [W01.13 · Link openPass](mobile-previews/W01-13.png) | [W01.14 · Choose openPass account](mobile-previews/W01-14.png) | [W01.15 · Review permissions](mobile-previews/W01-15.png) |
| --- | --- | --- |
| ![Link openPass — Link one intended account](mobile-previews/W01-13.png) | ![Choose openPass account — Link one intended account](mobile-previews/W01-14.png) | ![Review permissions — Link one intended account](mobile-previews/W01-15.png) |

| [W01.16 · Phone settings](mobile-previews/W01-16.png) | [W01.17 · Wallet home](mobile-previews/W01-17.png) | [W01.18 · Returning user](mobile-previews/W01-18.png) |
| --- | --- | --- |
| ![Phone settings — Resume a returning wallet](mobile-previews/W01-16.png) | ![Wallet home — Resume a returning wallet](mobile-previews/W01-17.png) | ![Returning user — Resume a returning wallet](mobile-previews/W01-18.png) |

**Review boundary.** The recovery endpoint must be independently verified. X01 owns the openPass-side link. Neither product requires the other for standalone use.

## W02 Identity and authorities
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [026 · 10 combinations](../specs/026-mobile-wallet-workflows/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Design approved** · [D4 · Continuing access · W02.15–17](../specs/026-mobile-wallet-workflows/deferred-mvp.md#continuing-access) · [Joint decisions](mobile-deferred-mvp.md#decisions)

**Wave two approvals** · [W2-17](#w2-17-wallet-custody-and-recovery-readiness)

**Design approved · 8 MVP · 10 Beta** · [Workflow](../openspec/changes/define-mobile-wallet-workflows/design.md#wallet-w02-identity-and-authorities) · [Preview mapping](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w02) · [Adopted criteria W02-01 to W02-11](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities)

Open My identity to inspect a credential, organization or authority. Follow an app request to a disclosure preview or a grant, then return through the receipt and activity.

| [W02.1 · My identity](mobile-previews/W02-01.png) | [W02.2 · Credentials](mobile-previews/W02-02.png) | [W02.3 · Credential details](mobile-previews/W02-03.png) |
| --- | --- | --- |
| ![My identity — Review presented evidence](mobile-previews/W02-01.png) | ![Credentials — Review presented evidence](mobile-previews/W02-02.png) | ![Credential details — Review presented evidence](mobile-previews/W02-03.png) |

| [W02.4 · Accept a credential](mobile-previews/W02-04.png) | [W02.5 · Organizations](mobile-previews/W02-05.png) | [W02.6 · Member card](mobile-previews/W02-06.png) |
| --- | --- | --- |
| ![Accept a credential — Review presented evidence](mobile-previews/W02-04.png) | ![Organizations — Distinguish a membership card](mobile-previews/W02-05.png) | ![Member card — Distinguish a membership card](mobile-previews/W02-06.png) |

| [W02.7 · Authorities](mobile-previews/W02-07.png) | [W02.8 · What I can delegate](mobile-previews/W02-08.png) | [W02.9 · App request](mobile-previews/W02-09.png) |
| --- | --- | --- |
| ![Authorities — Explain usable authority](mobile-previews/W02-07.png) | ![What I can delegate — Explain usable authority](mobile-previews/W02-08.png) | ![App request — Minimize a disclosure](mobile-previews/W02-09.png) |

| [W02.10 · Choose what to share](mobile-previews/W02-10.png) | [W02.11 · What the app will see](mobile-previews/W02-11.png) | [W02.12 · Sharing receipt](mobile-previews/W02-12.png) |
| --- | --- | --- |
| ![Choose what to share — Minimize a disclosure](mobile-previews/W02-10.png) | ![What the app will see — Minimize a disclosure](mobile-previews/W02-11.png) | ![Sharing receipt — Minimize a disclosure](mobile-previews/W02-12.png) |

| [W02.13 · Delegate access](mobile-previews/W02-13.png) | [W02.14 · Approve an authority](mobile-previews/W02-14.png) | [W02.15 · Manage a grant](mobile-previews/W02-15.png) |
| --- | --- | --- |
| ![Delegate access — Delegate within the source grant](mobile-previews/W02-13.png) | ![Approve an authority — Delegate within the source grant](mobile-previews/W02-14.png) | ![Manage a grant — Delegate within the source grant](mobile-previews/W02-15.png) |

| [W02.16 · App access](mobile-previews/W02-16.png) | [W02.17 · Activity](mobile-previews/W02-17.png) | [W02.18 · Membership ended](mobile-previews/W02-18.png) |
| --- | --- | --- |
| ![App access — Withdraw dependent access](mobile-previews/W02-16.png) | ![Activity — Withdraw dependent access](mobile-previews/W02-17.png) | ![Membership ended — Withdraw dependent access](mobile-previews/W02-18.png) |

**Review boundary.** An identity claim identifies a subject. Delegable authority needs an eligible source grant. Ending membership invalidates only the rights that depend on it.

## W03 Passkey transfer and recovery
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [026 · 12 combinations](../specs/026-mobile-wallet-workflows/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [026 · 4 combinations](../specs/026-mobile-wallet-workflows/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Wave two approvals** · [W2-17](#w2-17-wallet-custody-and-recovery-readiness) · [W2-18](#w2-18-passkey-transfer-eligibility) · [W2-23](#w2-23-verified-passkey-handoff)

**Design approved · 8 MVP · 6 Beta · 4 Future** · [Workflow](../openspec/changes/define-mobile-wallet-workflows/design.md#wallet-w03-passkey-transfer-and-recovery) · [Preview mapping](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w03) · [Adopted criteria W03-01 to W03-15](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery)

Choose sharing, moving devices or loss recovery from Passkey tools. Review each credential’s eligibility and return through the wallet receipt with unresolved site actions visible.

| [W03.1 · Passkey tools](mobile-previews/W03-01.png) | [W03.2 · Choose a passkey](mobile-previews/W03-02.png) | [W03.3 · Choose a recipient](mobile-previews/W03-03.png) |
| --- | --- | --- |
| ![Passkey tools — Review whether a copy is possible](mobile-previews/W03-01.png) | ![Choose a passkey — Review whether a copy is possible](mobile-previews/W03-02.png) | ![Choose a recipient — Review whether a copy is possible](mobile-previews/W03-03.png) |

| [W03.4 · Sharing consent](mobile-previews/W03-04.png) | [W03.5 · Accept a share](mobile-previews/W03-05.png) | [W03.6 · Sharing receipt](mobile-previews/W03-06.png) |
| --- | --- | --- |
| ![Sharing consent — Review whether a copy is possible](mobile-previews/W03-04.png) | ![Accept a share — Check the receiving endpoint](mobile-previews/W03-05.png) | ![Sharing receipt — Check the receiving endpoint](mobile-previews/W03-06.png) |

| [W03.7 · Move to a new phone](mobile-previews/W03-07.png) | [W03.8 · Check both phones](mobile-previews/W03-08.png) | [W03.9 · Select passkeys](mobile-previews/W03-09.png) |
| --- | --- | --- |
| ![Move to a new phone — Move without prematurely deleting](mobile-previews/W03-07.png) | ![Check both phones — Move without prematurely deleting](mobile-previews/W03-08.png) | ![Select passkeys — Move without prematurely deleting](mobile-previews/W03-09.png) |

| [W03.10 · Check sign-in](mobile-previews/W03-10.png) | [W03.11 · Set up recovery](mobile-previews/W03-11.png) | [W03.12 · Lost phone](mobile-previews/W03-12.png) |
| --- | --- | --- |
| ![Check sign-in — Move without prematurely deleting](mobile-previews/W03-10.png) | ![Set up recovery — Prove recovery readiness](mobile-previews/W03-11.png) | ![Lost phone — Prove recovery readiness](mobile-previews/W03-12.png) |

| [W03.13 · Recovery approval](mobile-previews/W03-13.png) | [W03.14 · Block lost phone](mobile-previews/W03-14.png) | [W03.15 · Restore passkeys](mobile-previews/W03-15.png) |
| --- | --- | --- |
| ![Recovery approval — Prove recovery readiness](mobile-previews/W03-13.png) | ![Block lost phone — Separate containment from site security](mobile-previews/W03-14.png) | ![Restore passkeys — Separate containment from site security](mobile-previews/W03-15.png) |

| [W03.16 · Secure accounts](mobile-previews/W03-16.png) | [W03.17 · No recovery device](mobile-previews/W03-17.png) | [W03.18 · Activity](mobile-previews/W03-18.png) |
| --- | --- | --- |
| ![Secure accounts — Separate containment from site security](mobile-previews/W03-16.png) | ![No recovery device — Continue without a recovery device](mobile-previews/W03-17.png) | ![Activity — Continue without a recovery device](mobile-previews/W03-18.png) |

**Review boundary.** Only eligible wallet endpoints handle protected material. Device-bound credentials require site enrollment. The openPass Emergency Kit and an app link cannot restore wallet keys.

## W04 Agent registration
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [027 · 3 combinations](../specs/027-mobile-agent-management/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Wave two approvals** · [W2-19](#w2-19-agent-identity-changes) · [W2-24](#w2-24-independent-agent-sign-in-decisions)

**Design approved · 16 MVP · 3 Beta** · [Workflow](../openspec/changes/define-mobile-agent-management/design.md#wallet-w04-agent-registration) · [Preview mapping](../openspec/changes/define-mobile-agent-management/coverage.md#w04) · [Adopted criteria W04-01 to W04-14](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w04-agent-registration)

Start in Agents and choose Register an agent for a named organization. Return to the directory with the wallet status, named owner and next permitted step.

| [W04.1 · Agent wallets](mobile-previews/W04-01.png) | [W04.2 · Register an agent](mobile-previews/W04-02.png) | [W04.3 · Verify identity](mobile-previews/W04-03.png) |
| --- | --- | --- |
| ![Agent wallets — Identify a registered workload](mobile-previews/W04-01.png) | ![Register an agent — Identify a registered workload](mobile-previews/W04-02.png) | ![Verify identity — Compare the full declared composition](mobile-previews/W04-03.png) |

| [W04.4 · Identity verified](mobile-previews/W04-04.png) | [W04.5 · Identity mismatch](mobile-previews/W04-05.png) | [W04.6 · Assign an owner](mobile-previews/W04-06.png) |
| --- | --- | --- |
| ![Identity verified — Compare the full declared composition](mobile-previews/W04-04.png) | ![Identity mismatch — Compare the full declared composition](mobile-previews/W04-05.png) | ![Assign an owner — Establish accountability](mobile-previews/W04-06.png) |

| [W04.7 · Owner invitation](mobile-previews/W04-07.png) | [W04.8 · Create wallet](mobile-previews/W04-08.png) | [W04.9 · New wallet](mobile-previews/W04-09.png) |
| --- | --- | --- |
| ![Owner invitation — Establish accountability](mobile-previews/W04-07.png) | ![Create wallet — Create exactly one wallet](mobile-previews/W04-08.png) | ![New wallet — Create exactly one wallet](mobile-previews/W04-09.png) |

| [W04.10 · Wallet credentials](mobile-previews/W04-10.png) | [W04.11 · Manage permissions](mobile-previews/W04-11.png) | [W04.12 · Set limits](mobile-previews/W04-12.png) |
| --- | --- | --- |
| ![Wallet credentials — Create exactly one wallet](mobile-previews/W04-10.png) | ![Manage permissions — Review a limited grant](mobile-previews/W04-11.png) | ![Set limits — Review a limited grant](mobile-previews/W04-12.png) |

| [W04.13 · Review a grant](mobile-previews/W04-13.png) | [W04.14 · openPass sign-in](mobile-previews/W04-14.png) | [W04.15 · Activity](mobile-previews/W04-15.png) |
| --- | --- | --- |
| ![Review a grant — Review a limited grant](mobile-previews/W04-13.png) | ![openPass sign-in — Trace a linked request](mobile-previews/W04-14.png) | ![Activity — Trace a linked request](mobile-previews/W04-15.png) |

| [W04.16 · Transfer ownership](mobile-previews/W04-16.png) | [W04.17 · Revoke permission](mobile-previews/W04-17.png) | [W04.18 · Suspended wallet](mobile-previews/W04-18.png) |
| --- | --- | --- |
| ![Transfer ownership — Change the accountable owner](mobile-previews/W04-16.png) | ![Revoke permission — Explain loss of authority](mobile-previews/W04-17.png) | ![Suspended wallet — Explain loss of authority](mobile-previews/W04-18.png) |

[W04.19 · Agent’s view](mobile-previews/W04-19.png)

![Agent’s view — Explain loss of authority](mobile-previews/W04-19.png)

**Review boundary.** Use the existing agent profile and its runtime vocabulary binding. Issuer evidence, workload key control and accountable owner acceptance are prerequisites. W06 covers descendants and X02 covers a separate sign-in decision.

## W05 Agent directory and groups
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [027 · 18 combinations](../specs/027-mobile-agent-management/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [027 · 12 combinations](../specs/027-mobile-agent-management/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Wave two approvals** · [W2-19](#w2-19-agent-identity-changes)

**Design approved · 6 MVP · 6 Beta · 7 Future** · [Workflow](../openspec/changes/define-mobile-agent-management/design.md#wallet-w05-agent-directory-and-groups) · [Preview mapping](../openspec/changes/define-mobile-agent-management/coverage.md#w05) · [Adopted criteria W05-01 to W05-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups)

Browse Agents by organization, category, status or group and return from a detail view to the same filtered list. Follow a policy change through impact review, action history and recovery.

| [W05.1 · Agent overview](mobile-previews/W05-01.png) | [W05.2 · All agents](mobile-previews/W05-02.png) | [W05.3 · Agent details](mobile-previews/W05-03.png) |
| --- | --- | --- |
| ![Agent overview — Find a specific agent](mobile-previews/W05-01.png) | ![All agents — Find a specific agent](mobile-previews/W05-02.png) | ![Agent details — Find a specific agent](mobile-previews/W05-03.png) |

| [W05.4 · Agent groups](mobile-previews/W05-04.png) | [W05.5 · Group details](mobile-previews/W05-05.png) | [W05.6 · New group](mobile-previews/W05-06.png) |
| --- | --- | --- |
| ![Agent groups — Inspect overlapping groups](mobile-previews/W05-04.png) | ![Group details — Inspect overlapping groups](mobile-previews/W05-05.png) | ![New group — Preview roster changes](mobile-previews/W05-06.png) |

| [W05.7 · Choose members](mobile-previews/W05-07.png) | [W05.8 · Membership impact](mobile-previews/W05-08.png) | [W05.9 · Shared policies](mobile-previews/W05-09.png) |
| --- | --- | --- |
| ![Choose members — Preview roster changes](mobile-previews/W05-07.png) | ![Membership impact — Preview roster changes](mobile-previews/W05-08.png) | ![Shared policies — Compare a policy revision](mobile-previews/W05-09.png) |

| [W05.10 · Edit a policy](mobile-previews/W05-10.png) | [W05.11 · Policy impact](mobile-previews/W05-11.png) | [W05.12 · Effective permissions](mobile-previews/W05-12.png) |
| --- | --- | --- |
| ![Edit a policy — Compare a policy revision](mobile-previews/W05-10.png) | ![Policy impact — Compare a policy revision](mobile-previews/W05-11.png) | ![Effective permissions — Explain a refused export](mobile-previews/W05-12.png) |

| [W05.13 · Activity feed](mobile-previews/W05-13.png) | [W05.14 · Blocked export](mobile-previews/W05-14.png) | [W05.15 · Select agents](mobile-previews/W05-15.png) |
| --- | --- | --- |
| ![Activity feed — Explain a refused export](mobile-previews/W05-13.png) | ![Blocked export — Explain a refused export](mobile-previews/W05-14.png) | ![Select agents — Contain a selected set](mobile-previews/W05-15.png) |

| [W05.16 · Suspend a group](mobile-previews/W05-16.png) | [W05.17 · Suspension receipt](mobile-previews/W05-17.png) | [W05.18 · Lift a suspension](mobile-previews/W05-18.png) |
| --- | --- | --- |
| ![Suspend a group — Contain a selected set](mobile-previews/W05-16.png) | ![Suspension receipt — Contain a selected set](mobile-previews/W05-17.png) | ![Lift a suspension — Lift a hold safely](mobile-previews/W05-18.png) |

[W05.19 · Reverify an agent](mobile-previews/W05-19.png)

![Reverify an agent — Lift a hold safely](mobile-previews/W05-19.png)

**Review boundary.** Group policies constrain current grants. The live wallet and assignment records decide eligibility. W04 owns identity checks and W06 owns revocation through a delegation chain.

## W06 Subagent delegation
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [027 · 42 combinations](../specs/027-mobile-agent-management/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->

**Wave two approvals** · [W2-20](#w2-20-delegation-and-live-limits) · [W2-24](#w2-24-independent-agent-sign-in-decisions)

**Design approved · 16 Future** · [Workflow](../openspec/changes/define-mobile-agent-management/design.md#wallet-w06-subagent-delegation) · [Preview mapping](../openspec/changes/define-mobile-agent-management/coverage.md#w06) · [Adopted criteria W06-01 to W06-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation)

Open an agent’s delegation tree, select a parent and assign a narrower task to one verified child. Return from request review or revocation to the relevant branch and its activity.

| [W06.1 · Delegation tree](mobile-previews/W06-01.png) | [W06.2 · Assign a subagent](mobile-previews/W06-02.png) | [W06.3 · Permissions](mobile-previews/W06-03.png) |
| --- | --- | --- |
| ![Delegation tree — Choose a distinct child](mobile-previews/W06-01.png) | ![Assign a subagent — Choose a distinct child](mobile-previews/W06-02.png) | ![Permissions — Constrain the assignment](mobile-previews/W06-03.png) |

| [W06.4 · Further delegation](mobile-previews/W06-04.png) | [W06.5 · Review assignment](mobile-previews/W06-05.png) | [W06.6 · Delegation depth](mobile-previews/W06-06.png) |
| --- | --- | --- |
| ![Further delegation — Constrain the assignment](mobile-previews/W06-04.png) | ![Review assignment — Constrain the assignment](mobile-previews/W06-05.png) | ![Delegation depth — Count remaining handoffs](mobile-previews/W06-06.png) |

| [W06.7 · Pending requests](mobile-previews/W06-07.png) | [W06.8 · Review a request](mobile-previews/W06-08.png) | [W06.9 · Deny a request](mobile-previews/W06-09.png) |
| --- | --- | --- |
| ![Pending requests — Decide the pending task](mobile-previews/W06-07.png) | ![Review a request — Decide the pending task](mobile-previews/W06-08.png) | ![Deny a request — Decide the pending task](mobile-previews/W06-09.png) |

| [W06.10 · Approved access](mobile-previews/W06-10.png) | [W06.11 · Manage a branch](mobile-previews/W06-11.png) | [W06.12 · Revoke a branch](mobile-previews/W06-12.png) |
| --- | --- | --- |
| ![Approved access — Use a child grant](mobile-previews/W06-10.png) | ![Manage a branch — Use a child grant](mobile-previews/W06-11.png) | ![Revoke a branch — Limit revocation to the chosen scope](mobile-previews/W06-12.png) |

| [W06.13 · Revoke all delegations](mobile-previews/W06-13.png) | [W06.14 · Access removed](mobile-previews/W06-14.png) | [W06.15 · Activity history](mobile-previews/W06-15.png) |
| --- | --- | --- |
| ![Revoke all delegations — Limit revocation to the chosen scope](mobile-previews/W06-13.png) | ![Access removed — Limit revocation to the chosen scope](mobile-previews/W06-14.png) | ![Activity history — Trace a blocked descendant](mobile-previews/W06-15.png) |

[W06.16 · Blocked request](mobile-previews/W06-16.png)

![Blocked request — Trace a blocked descendant](mobile-previews/W06-16.png)

**Review boundary.** Use W04 identities and the W12 request queue. Live ancestor grants, depth and independent holder rules govern every assignment and exercise. A cached tree alone cannot authorize use.

## W07 Agent security
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [028 · 8 combinations](../specs/028-mobile-agent-protection/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->

**Wave two approvals** · [W2-19](#w2-19-agent-identity-changes)

**Design approved · 13 Beta · 3 Future** · [Workflow](../openspec/changes/define-mobile-agent-protection/design.md#wallet-w07-agent-security) · [Preview mapping](../openspec/changes/define-mobile-agent-protection/coverage.md#w07) · [Adopted criteria W07-01 to W07-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w07-agent-security)

Open Security from the agent directory, filter the portfolio and follow one finding to its owner. Back returns to the same filter, refreshed only when results are confirmed.

| [W07.1 · Security overview](mobile-previews/W07-01.png) | [W07.2 · Category filter](mobile-previews/W07-02.png) | [W07.3 · Risk levels](mobile-previews/W07-03.png) |
| --- | --- | --- |
| ![Security overview — Reconcile risk counts](mobile-previews/W07-01.png) | ![Category filter — Reconcile risk counts](mobile-previews/W07-02.png) | ![Risk levels — Reconcile risk counts](mobile-previews/W07-03.png) |

| [W07.4 · Agents at risk](mobile-previews/W07-04.png) | [W07.5 · Agent profile](mobile-previews/W07-05.png) | [W07.6 · Excessive permissions](mobile-previews/W07-06.png) |
| --- | --- | --- |
| ![Agents at risk — Inspect the right wallet](mobile-previews/W07-04.png) | ![Agent profile — Inspect the right wallet](mobile-previews/W07-05.png) | ![Excessive permissions — Narrow an unused permission](mobile-previews/W07-06.png) |

| [W07.7 · Review permissions](mobile-previews/W07-07.png) | [W07.8 · Inactive agents](mobile-previews/W07-08.png) | [W07.9 · Inactivity review](mobile-previews/W07-09.png) |
| --- | --- | --- |
| ![Review permissions — Narrow an unused permission](mobile-previews/W07-07.png) | ![Inactive agents — Review inactivity with missing records](mobile-previews/W07-08.png) | ![Inactivity review — Review inactivity with missing records](mobile-previews/W07-09.png) |

| [W07.10 · Expiring credentials](mobile-previews/W07-10.png) | [W07.11 · Renew a credential](mobile-previews/W07-11.png) | [W07.12 · Open incidents](mobile-previews/W07-12.png) |
| --- | --- | --- |
| ![Expiring credentials — Follow an expiry warning](mobile-previews/W07-10.png) | ![Renew a credential — Follow an expiry warning](mobile-previews/W07-11.png) | ![Open incidents — Investigate before containment](mobile-previews/W07-12.png) |

| [W07.13 · Investigate](mobile-previews/W07-13.png) | [W07.14 · Suspend a branch](mobile-previews/W07-14.png) | [W07.15 · Review receipt](mobile-previews/W07-15.png) |
| --- | --- | --- |
| ![Investigate — Investigate before containment](mobile-previews/W07-13.png) | ![Suspend a branch — Investigate before containment](mobile-previews/W07-14.png) | ![Review receipt — Reconcile completed reviews](mobile-previews/W07-15.png) |

[W07.16 · Review history](mobile-previews/W07-16.png)

![Review history — Reconcile completed reviews](mobile-previews/W07-16.png)

**Review boundary.** The active W08 version defines thresholds. Example timings are illustrative. W05 owns the agent profile, W09 rotation and W10 containment. Evidence gaps remain visible.

## W08 Security policies
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [028 · 43 combinations](../specs/028-mobile-agent-protection/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->

**Wave two approvals** · [W2-21](#w2-21-approval-rules-and-reviewer-changes)

**Design approved · 18 Future** · [Workflow](../openspec/changes/define-mobile-agent-protection/design.md#wallet-w08-security-policies) · [Preview mapping](../openspec/changes/define-mobile-agent-protection/coverage.md#w08) · [Adopted criteria W08-01 to W08-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w08-security-policies)

Open Security policies, edit a draft and compare it with the active version before choosing monitoring or enforcement. Return through the version receipt to policy history.

| [W08.1 · Security policies](mobile-previews/W08-01.png) | [W08.2 · Policy scope](mobile-previews/W08-02.png) | [W08.3 · Risk thresholds](mobile-previews/W08-03.png) |
| --- | --- | --- |
| ![Security policies — Draft measurable triggers](mobile-previews/W08-01.png) | ![Policy scope — Draft measurable triggers](mobile-previews/W08-02.png) | ![Risk thresholds — Draft measurable triggers](mobile-previews/W08-03.png) |

| [W08.4 · Automatic suspension](mobile-previews/W08-04.png) | [W08.5 · Permission reviews](mobile-previews/W08-05.png) | [W08.6 · Credential rotation](mobile-previews/W08-06.png) |
| --- | --- | --- |
| ![Automatic suspension — Separate automatic actions](mobile-previews/W08-04.png) | ![Permission reviews — Separate automatic actions](mobile-previews/W08-05.png) | ![Credential rotation — Separate automatic actions](mobile-previews/W08-06.png) |

| [W08.7 · Preview impact](mobile-previews/W08-07.png) | [W08.8 · Affected branch](mobile-previews/W08-08.png) | [W08.9 · Risk changes](mobile-previews/W08-09.png) |
| --- | --- | --- |
| ![Preview impact — Preview affected branches](mobile-previews/W08-07.png) | ![Affected branch — Preview affected branches](mobile-previews/W08-08.png) | ![Risk changes — Preview affected branches](mobile-previews/W08-09.png) |

| [W08.10 · Review queue](mobile-previews/W08-10.png) | [W08.11 · Rotation queue](mobile-previews/W08-11.png) | [W08.12 · Agent impact](mobile-previews/W08-12.png) |
| --- | --- | --- |
| ![Review queue — Inspect proposed work](mobile-previews/W08-10.png) | ![Rotation queue — Inspect proposed work](mobile-previews/W08-11.png) | ![Agent impact — Inspect proposed work](mobile-previews/W08-12.png) |

| [W08.13 · Compare versions](mobile-previews/W08-13.png) | [W08.14 · Activation options](mobile-previews/W08-14.png) | [W08.15 · Monitor only](mobile-previews/W08-15.png) |
| --- | --- | --- |
| ![Compare versions — Observe without acting](mobile-previews/W08-13.png) | ![Activation options — Observe without acting](mobile-previews/W08-14.png) | ![Monitor only — Observe without acting](mobile-previews/W08-15.png) |

| [W08.16 · Confirm enforcement](mobile-previews/W08-16.png) | [W08.17 · Policy receipt](mobile-previews/W08-17.png) | [W08.18 · Policy history](mobile-previews/W08-18.png) |
| --- | --- | --- |
| ![Confirm enforcement — Confirm the exact version](mobile-previews/W08-16.png) | ![Policy receipt — Reconcile activation](mobile-previews/W08-17.png) | ![Policy history — Reconcile activation](mobile-previews/W08-18.png) |

**Review boundary.** W07 supplies findings, W10 tracks holds, W13 handles review work and W09 manages credentials. Thresholds and activation examples require an authorized policy owner.

## W09 Credential rotation
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [028 · 6 combinations](../specs/028-mobile-agent-protection/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [028 · 3 combinations](../specs/028-mobile-agent-protection/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Wave two approvals** · [W2-22](#w2-22-containment-and-external-confirmation)

**Design approved · 9 MVP · 4 Beta · 3 Future** · [Workflow](../openspec/changes/define-mobile-agent-protection/design.md#wallet-w09-credential-rotation) · [Preview mapping](../openspec/changes/define-mobile-agent-protection/coverage.md#w09) · [Adopted criteria W09-01 to W09-13](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation)

Follow an expiring credential from the rotation queue to its custodian. Track replacement, verification, cutover and retirement independently and return to the same queue row.

| [W09.1 · Rotation queue](mobile-previews/W09-01.png) | [W09.2 · Expiring credentials](mobile-previews/W09-02.png) | [W09.3 · Automatic rotation](mobile-previews/W09-03.png) |
| --- | --- | --- |
| ![Rotation queue — Identify the credential due](mobile-previews/W09-01.png) | ![Expiring credentials — Identify the credential due](mobile-previews/W09-02.png) | ![Automatic rotation — Determine rotation eligibility](mobile-previews/W09-03.png) |

| [W09.4 · Policy preview](mobile-previews/W09-04.png) | [W09.5 · Rotation eligibility](mobile-previews/W09-05.png) | [W09.6 · Credential details](mobile-previews/W09-06.png) |
| --- | --- | --- |
| ![Policy preview — Determine rotation eligibility](mobile-previews/W09-04.png) | ![Rotation eligibility — Determine rotation eligibility](mobile-previews/W09-05.png) | ![Credential details — Bind the replacement signer](mobile-previews/W09-06.png) |

| [W09.7 · Rotate a signing key](mobile-previews/W09-07.png) | [W09.8 · Approve in openPass](mobile-previews/W09-08.png) | [W09.9 · Rotation in progress](mobile-previews/W09-09.png) |
| --- | --- | --- |
| ![Rotate a signing key — Bind the replacement signer](mobile-previews/W09-07.png) | ![Approve in openPass — Request separate custody approval](mobile-previews/W09-08.png) | ![Rotation in progress — Prove completion](mobile-previews/W09-09.png) |

| [W09.10 · Successful rotation](mobile-previews/W09-10.png) | [W09.11 · Verification failed](mobile-previews/W09-11.png) | [W09.12 · Retirement pending](mobile-previews/W09-12.png) |
| --- | --- | --- |
| ![Successful rotation — Prove completion](mobile-previews/W09-10.png) | ![Verification failed — Distinguish failures across cutover](mobile-previews/W09-11.png) | ![Retirement pending — Distinguish failures across cutover](mobile-previews/W09-12.png) |

| [W09.13 · Expired and blocked](mobile-previews/W09-13.png) | [W09.14 · Escalate a failure](mobile-previews/W09-14.png) | [W09.15 · Rotation history](mobile-previews/W09-15.png) |
| --- | --- | --- |
| ![Expired and blocked — Escalate a blocked credential](mobile-previews/W09-13.png) | ![Escalate a failure — Escalate a blocked credential](mobile-previews/W09-14.png) | ![Rotation history — Audit a retry](mobile-previews/W09-15.png) |

[W09.16 · Audit record](mobile-previews/W09-16.png)

![Audit record — Audit a retry](mobile-previews/W09-16.png)

**Review boundary.** Wallet signing keys remain with their custodian. Linked credentials require openPass authorization and service confirmation. W10 retains containment during incident recovery.

## W10 Compromised agent
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [028 · 2 combinations](../specs/028-mobile-agent-protection/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Wave two approvals** · [W2-22](#w2-22-containment-and-external-confirmation)

**Design approved · 12 MVP · 5 Beta** · [Workflow](../openspec/changes/define-mobile-agent-protection/design.md#wallet-w10-compromised-agent) · [Preview mapping](../openspec/changes/define-mobile-agent-protection/coverage.md#w10) · [Adopted criteria W10-01 to W10-11](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent)

Open an incident from Security and follow the affected branch from suspension to recovery. Return to the incident timeline with unresolved external actions and remaining holds visible.

| [W10.1 · Compromise alert](mobile-previews/W10-01.png) | [W10.2 · Suspend a branch](mobile-previews/W10-02.png) | [W10.3 · Suspension receipt](mobile-previews/W10-03.png) |
| --- | --- | --- |
| ![Compromise alert — Contain the named branch](mobile-previews/W10-01.png) | ![Suspend a branch — Contain the named branch](mobile-previews/W10-02.png) | ![Suspension receipt — Contain the named branch](mobile-previews/W10-03.png) |

| [W10.4 · Response plan](mobile-previews/W10-04.png) | [W10.5 · Revoke permissions](mobile-previews/W10-05.png) | [W10.6 · Provider confirmation](mobile-previews/W10-06.png) |
| --- | --- | --- |
| ![Response plan — Follow outstanding sign-out](mobile-previews/W10-04.png) | ![Revoke permissions — Follow outstanding sign-out](mobile-previews/W10-05.png) | ![Provider confirmation — Follow outstanding sign-out](mobile-previews/W10-06.png) |

| [W10.7 · Credential rotation](mobile-previews/W10-07.png) | [W10.8 · Wallet signing keys](mobile-previews/W10-08.png) | [W10.9 · Linked openPass credential](mobile-previews/W10-09.png) |
| --- | --- | --- |
| ![Credential rotation — Replace affected credentials](mobile-previews/W10-07.png) | ![Wallet signing keys — Replace affected credentials](mobile-previews/W10-08.png) | ![Linked openPass credential — Replace affected credentials](mobile-previews/W10-09.png) |

| [W10.10 · Recovery checks](mobile-previews/W10-10.png) | [W10.11 · Checks passed](mobile-previews/W10-11.png) | [W10.12 · Restore one agent](mobile-previews/W10-12.png) |
| --- | --- | --- |
| ![Recovery checks — Gate recovery on evidence](mobile-previews/W10-10.png) | ![Checks passed — Gate recovery on evidence](mobile-previews/W10-11.png) | ![Restore one agent — Restore only the selected agent](mobile-previews/W10-12.png) |

| [W10.13 · Review new access](mobile-previews/W10-13.png) | [W10.14 · Restoration receipt](mobile-previews/W10-14.png) | [W10.15 · Incident history](mobile-previews/W10-15.png) |
| --- | --- | --- |
| ![Review new access — Restore only the selected agent](mobile-previews/W10-13.png) | ![Restoration receipt — Retain the incident record](mobile-previews/W10-14.png) | ![Incident history — Retain the incident record](mobile-previews/W10-15.png) |

| [W10.16 · Original evidence](mobile-previews/W10-16.png) | [W10.17 · Recovery blocked](mobile-previews/W10-17.png) |
| --- | --- |
| ![Original evidence — Retain the incident record](mobile-previews/W10-16.png) | ![Recovery blocked — Gate recovery on evidence](mobile-previews/W10-17.png) |

**Review boundary.** Use W06 for descendants and W09 for rotations. External provider sign-out and linked openPass changes need their own confirmations. Recovery checks cannot release an agent to work.

## W11 Agent access requests
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [029 · 2 combinations](../specs/029-mobile-agent-oversight/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Wave two approvals** · [W2-20](#w2-20-delegation-and-live-limits) · [W2-24](#w2-24-independent-agent-sign-in-decisions)

**Design approved · 14 MVP · 2 Beta** · [Workflow](../openspec/changes/define-mobile-agent-oversight/design.md#wallet-w11-agent-access-requests) · [Preview mapping](../openspec/changes/define-mobile-agent-oversight/coverage.md#w11) · [Adopted criteria W11-01 to W11-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests)

Open a task from Approvals or begin with an approved directory agent. Return to the active grant, denial or expiry record without reopening the original decision.

| [W11.1 · Agent access](mobile-previews/W11-01.png) | [W11.2 · Access request](mobile-previews/W11-02.png) | [W11.3 · Agent identity](mobile-previews/W11-03.png) |
| --- | --- | --- |
| ![Agent access — Verify the actual requester](mobile-previews/W11-01.png) | ![Access request — Verify the actual requester](mobile-previews/W11-02.png) | ![Agent identity — Verify the actual requester](mobile-previews/W11-03.png) |

| [W11.4 · Permissions](mobile-previews/W11-04.png) | [W11.5 · Time & usage](mobile-previews/W11-05.png) | [W11.6 · Review and approve](mobile-previews/W11-06.png) |
| --- | --- | --- |
| ![Permissions — Narrow the proposed scope](mobile-previews/W11-04.png) | ![Time & usage — Narrow the proposed scope](mobile-previews/W11-05.png) | ![Review and approve — Narrow the proposed scope](mobile-previews/W11-06.png) |

| [W11.7 · Active access](mobile-previews/W11-07.png) | [W11.8 · Approve one action](mobile-previews/W11-08.png) | [W11.9 · Activity log](mobile-previews/W11-09.png) |
| --- | --- | --- |
| ![Active access — Decide one read](mobile-previews/W11-07.png) | ![Approve one action — Decide one read](mobile-previews/W11-08.png) | ![Activity log — Explain an attempted action](mobile-previews/W11-09.png) |

| [W11.10 · Blocked action](mobile-previews/W11-10.png) | [W11.11 · Revoke access](mobile-previews/W11-11.png) | [W11.12 · Revocation receipt](mobile-previews/W11-12.png) |
| --- | --- | --- |
| ![Blocked action — Explain an attempted action](mobile-previews/W11-10.png) | ![Revoke access — End current access](mobile-previews/W11-11.png) | ![Revocation receipt — End current access](mobile-previews/W11-12.png) |

| [W11.13 · Time expired](mobile-previews/W11-13.png) | [W11.14 · Unverified request](mobile-previews/W11-14.png) | [W11.15 · Delegate to an agent](mobile-previews/W11-15.png) |
| --- | --- | --- |
| ![Time expired — End current access](mobile-previews/W11-13.png) | ![Unverified request — Verify the actual requester](mobile-previews/W11-14.png) | ![Delegate to an agent — Start a fresh task](mobile-previews/W11-15.png) |

[W11.16 · Notifications](mobile-previews/W11-16.png)

![Notifications — Start a fresh task](mobile-previews/W11-16.png)

**Review boundary.** W04 establishes the agent, W06 supplies any ancestor chain and W12 owns routing. A notification conveys no authority. A one-action decision cannot extend an underlying grant.

## W12 Approval Center
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [029 · 9 combinations](../specs/029-mobile-agent-oversight/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->
<!-- deferred-beta:start -->

**Deferred Beta · Design approved** · [029 · 23 combinations](../specs/029-mobile-agent-oversight/deferred-beta.md#screen-index) · [Joint decisions](mobile-deferred-beta.md#decisions)

<!-- deferred-beta:end -->

**Wave two approvals** · [W2-20](#w2-20-delegation-and-live-limits) · [W2-21](#w2-21-approval-rules-and-reviewer-changes) · [W2-24](#w2-24-independent-agent-sign-in-decisions)

**Design approved · 13 MVP · 9 Beta · 3 Future** · [Workflow](../openspec/changes/define-mobile-agent-oversight/design.md#wallet-w12-approval-center) · [Preview mapping](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) · [Adopted criteria W12-01 to W12-15](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center)

Filter Approvals by category or agent, inspect one request and return to the original queue. A receipt opens the exact decision in history and cannot replay it.

| [W12.1 · Pending requests](mobile-previews/W12-01.png) | [W12.2 · 10 categories](mobile-previews/W12-02.png) | [W12.3 · All 200 agents](mobile-previews/W12-03.png) |
| --- | --- | --- |
| ![Pending requests — Triage without changing rights](mobile-previews/W12-01.png) | ![10 categories — Triage without changing rights](mobile-previews/W12-02.png) | ![All 200 agents — Triage without changing rights](mobile-previews/W12-03.png) |

| [W12.4 · Reporting agents](mobile-previews/W12-04.png) | [W12.5 · Agent profile](mobile-previews/W12-05.png) | [W12.6 · Move to category](mobile-previews/W12-06.png) |
| --- | --- | --- |
| ![Reporting agents — Triage without changing rights](mobile-previews/W12-04.png) | ![Agent profile — Triage without changing rights](mobile-previews/W12-05.png) | ![Move to category — Triage without changing rights](mobile-previews/W12-06.png) |

| [W12.7 · High risk sign-in](mobile-previews/W12-07.png) | [W12.8 · Why this risk?](mobile-previews/W12-08.png) | [W12.9 · Choose a login](mobile-previews/W12-09.png) |
| --- | --- | --- |
| ![High risk sign-in — Review a high risk sign-in](mobile-previews/W12-07.png) | ![Why this risk? — Review a high risk sign-in](mobile-previews/W12-08.png) | ![Choose a login — Review a high risk sign-in](mobile-previews/W12-09.png) |

| [W12.10 · Subagent request](mobile-previews/W12-10.png) | [W12.11 · Who grants access?](mobile-previews/W12-11.png) | [W12.12 · Credential sharing blocked](mobile-previews/W12-12.png) |
| --- | --- | --- |
| ![Subagent request — Separate assignment from authority](mobile-previews/W12-10.png) | ![Who grants access? — Separate assignment from authority](mobile-previews/W12-11.png) | ![Credential sharing blocked — Separate assignment from authority](mobile-previews/W12-12.png) |

| [W12.13 · Low risk read](mobile-previews/W12-13.png) | [W12.14 · Deny a request](mobile-previews/W12-14.png) | [W12.15 · Approval receipt](mobile-previews/W12-15.png) |
| --- | --- | --- |
| ![Low risk read — Record a deliberate decision](mobile-previews/W12-13.png) | ![Deny a request — Record a deliberate decision](mobile-previews/W12-14.png) | ![Approval receipt — Record a deliberate decision](mobile-previews/W12-15.png) |

| [W12.16 · Denial receipt](mobile-previews/W12-16.png) | [W12.17 · Approval history](mobile-previews/W12-17.png) | [W12.18 · Decision details](mobile-previews/W12-18.png) |
| --- | --- | --- |
| ![Denial receipt — Record a deliberate decision](mobile-previews/W12-16.png) | ![Approval history — Resolve an older request](mobile-previews/W12-17.png) | ![Decision details — Resolve an older request](mobile-previews/W12-18.png) |

| [W12.19 · Expired request](mobile-previews/W12-19.png) | [W12.20 · Notifications](mobile-previews/W12-20.png) | [W12.21 · Alert preferences](mobile-previews/W12-21.png) |
| --- | --- | --- |
| ![Expired request — Resolve an older request](mobile-previews/W12-19.png) | ![Notifications — Open a private alert](mobile-previews/W12-20.png) | ![Alert preferences — Open a private alert](mobile-previews/W12-21.png) |

| [W12.22 · Lock screen alert](mobile-previews/W12-22.png) | [W12.23 · Stop parent access](mobile-previews/W12-23.png) | [W12.24 · Create a category](mobile-previews/W12-24.png) |
| --- | --- | --- |
| ![Lock screen alert — Open a private alert](mobile-previews/W12-22.png) | ![Stop parent access — Stop a parent separately](mobile-previews/W12-23.png) | ![Create a category — Create a category](mobile-previews/W12-24.png) |

[W12.25 · Category approvals](mobile-previews/W12-25.png)

![Category approvals — Create a category](mobile-previews/W12-25.png)

**Review boundary.** W05 owns directory records, W06 owns delegated authority and X02 owns the separate openPass login choice. Only the current assigned reviewer can decide. Sample category totals illustrate scale.

## W13 Permission reviews
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [029 · 21 combinations](../specs/029-mobile-agent-oversight/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->

**Wave two approvals** · [W2-21](#w2-21-approval-rules-and-reviewer-changes)

**Design approved · 8 Beta · 8 Future** · [Workflow](../openspec/changes/define-mobile-agent-oversight/design.md#wallet-w13-permission-reviews) · [Preview mapping](../openspec/changes/define-mobile-agent-oversight/coverage.md#w13) · [Adopted criteria W13-01 to W13-11](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews)

Open the review inbox, inspect the next deadline and decide each permission on its current evidence. Return to the assignment or escalation receipt and review history.

| [W13.1 · Review inbox](mobile-previews/W13-01.png) | [W13.2 · Scheduled reviews](mobile-previews/W13-02.png) | [W13.3 · Review settings](mobile-previews/W13-03.png) |
| --- | --- | --- |
| ![Review inbox — Preview future review dates](mobile-previews/W13-01.png) | ![Scheduled reviews — Preview future review dates](mobile-previews/W13-02.png) | ![Review settings — Preview future review dates](mobile-previews/W13-03.png) |

| [W13.4 · Upcoming dates](mobile-previews/W13-04.png) | [W13.5 · Review access](mobile-previews/W13-05.png) | [W13.6 · Permission history](mobile-previews/W13-06.png) |
| --- | --- | --- |
| ![Upcoming dates — Preview future review dates](mobile-previews/W13-04.png) | ![Review access — Explain unused access](mobile-previews/W13-05.png) | ![Permission history — Explain unused access](mobile-previews/W13-06.png) |

| [W13.7 · Keep unused access](mobile-previews/W13-07.png) | [W13.8 · Confirm decisions](mobile-previews/W13-08.png) | [W13.9 · Decision receipt](mobile-previews/W13-09.png) |
| --- | --- | --- |
| ![Keep unused access — Explain unused access](mobile-previews/W13-07.png) | ![Confirm decisions — Confirm individual decisions](mobile-previews/W13-08.png) | ![Decision receipt — Confirm individual decisions](mobile-previews/W13-09.png) |

| [W13.10 · Overdue reviews](mobile-previews/W13-10.png) | [W13.11 · Escalation timeline](mobile-previews/W13-11.png) | [W13.12 · Assigned to another reviewer](mobile-previews/W13-12.png) |
| --- | --- | --- |
| ![Overdue reviews — Handle a missed deadline](mobile-previews/W13-10.png) | ![Escalation timeline — Handle a missed deadline](mobile-previews/W13-11.png) | ![Assigned to another reviewer — Handle a missed deadline](mobile-previews/W13-12.png) |

| [W13.13 · Escalate early](mobile-previews/W13-13.png) | [W13.14 · Escalation receipt](mobile-previews/W13-14.png) | [W13.15 · Review history](mobile-previews/W13-15.png) |
| --- | --- | --- |
| ![Escalate early — Escalate before the due date](mobile-previews/W13-13.png) | ![Escalation receipt — Escalate before the due date](mobile-previews/W13-14.png) | ![Review history — Read the review record](mobile-previews/W13-15.png) |

[W13.16 · Audit record](mobile-previews/W13-16.png)

![Audit record — Read the review record](mobile-previews/W13-16.png)

**Review boundary.** W08 supplies review policy, W11 the live grant and W14 the audit trail. A reminder, escalation or review date cannot reset a grant’s expiry or usage budget.

## W14 Agent activity and audit
<!-- deferred-future:start -->

**Deferred Future · Design approved** · [029 · 7 combinations](../specs/029-mobile-agent-oversight/deferred-future.md#screen-index) · [Joint decisions](mobile-deferred-future.md#decisions)

<!-- deferred-future:end -->

**Wave two approvals** · [W2-22](#w2-22-containment-and-external-confirmation) · [W2-24](#w2-24-independent-agent-sign-in-decisions)

**Design approved · 7 MVP · 6 Beta · 3 Future** · [Workflow](../openspec/changes/define-mobile-agent-oversight/design.md#wallet-w14-agent-activity-and-audit) · [Preview mapping](../openspec/changes/define-mobile-agent-oversight/coverage.md#w14) · [Adopted criteria W14-01 to W14-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit)

Open Activity, choose a task run and trace an event through its approvals. Return from a security response to the original event and a redacted summary.

| [W14.1 · Agent activity](mobile-previews/W14-01.png) | [W14.2 · Delegated tasks](mobile-previews/W14-02.png) | [W14.3 · All task actions](mobile-previews/W14-03.png) |
| --- | --- | --- |
| ![Agent activity — Reconstruct one task run](mobile-previews/W14-01.png) | ![Delegated tasks — Reconstruct one task run](mobile-previews/W14-02.png) | ![All task actions — Reconstruct one task run](mobile-previews/W14-03.png) |

| [W14.4 · Event details](mobile-previews/W14-04.png) | [W14.5 · Approval chain](mobile-previews/W14-05.png) | [W14.6 · Agent history](mobile-previews/W14-06.png) |
| --- | --- | --- |
| ![Event details — Follow grant provenance](mobile-previews/W14-04.png) | ![Approval chain — Follow grant provenance](mobile-previews/W14-05.png) | ![Agent history — Follow grant provenance](mobile-previews/W14-06.png) |

| [W14.7 · Audit history](mobile-previews/W14-07.png) | [W14.8 · Find an event](mobile-previews/W14-08.png) | [W14.9 · Security alerts](mobile-previews/W14-09.png) |
| --- | --- | --- |
| ![Audit history — Find a historic event](mobile-previews/W14-07.png) | ![Find an event — Find a historic event](mobile-previews/W14-08.png) | ![Security alerts — Account for returned data](mobile-previews/W14-09.png) |

| [W14.10 · Investigate an alert](mobile-previews/W14-10.png) | [W14.11 · Data returned](mobile-previews/W14-11.png) | [W14.12 · Choose a response](mobile-previews/W14-12.png) |
| --- | --- | --- |
| ![Investigate an alert — Account for returned data](mobile-previews/W14-10.png) | ![Data returned — Account for returned data](mobile-previews/W14-11.png) | ![Choose a response — Review the response scope](mobile-previews/W14-12.png) |

| [W14.13 · Revocation preview](mobile-previews/W14-13.png) | [W14.14 · Access revoked](mobile-previews/W14-14.png) | [W14.15 · Record findings](mobile-previews/W14-15.png) |
| --- | --- | --- |
| ![Revocation preview — Review the response scope](mobile-previews/W14-13.png) | ![Access revoked — Review the response scope](mobile-previews/W14-14.png) | ![Record findings — Record findings and close the review](mobile-previews/W14-15.png) |

[W14.16 · Audit summary](mobile-previews/W14-16.png)

![Audit summary — Record findings and close the review](mobile-previews/W14-16.png)

**Review boundary.** W06 supplies the delegation chain, W10 handles incident containment and W11 records bounded decisions. A summary is limited to evidence the reviewer can currently access.

## Workflow coverage

Brett formally approved all 14 mobile OpenSpec changes on 2026-12-28 without exclusions. The [adoption record](mobile-spec-adoption.md) identifies the target behavior for all 56 workflows, including X01 and X02. This decision covers design and specification only. Implementation, qualification and release require separate decisions.

The [approved wave-two designs](#dependencies-for-wave-two) add adopted acceptance criteria to existing routes. Original preview counts and release tiers remain unchanged. Screen galleries and wave-one decisions retain their reviewed scope. Use the [workflow index](#workflow-index) for current totals.

**14 of 14 wallet workflows** have adopted acceptance criteria in four groups. The inventory has **248 previews**, including 236 original destinations and 12 routes to shared screens. There are 170 distinct wallet scenarios. The counts describe specification coverage only.

| Original scope | MVP | Beta | Future |
| --- | ---: | ---: | ---: |
| Preview states | 111 | 72 | 65 |

### Proposal groups

| IDs | Proposal or companion change | Previews | Scenarios |
| --- | --- | ---: | ---: |
| W01–W03 | [Wallet setup, identity and passkey continuity](../openspec/changes/define-mobile-wallet-workflows/proposal.md) | 54 | 38 |
| W04–W06 | [Agent identities, groups and delegation](../openspec/changes/define-mobile-agent-management/proposal.md) | 54 | 38 |
| W07–W10 | [Agent risk, policies, rotation and response](../openspec/changes/define-mobile-agent-protection/proposal.md) | 67 | 48 |
| W11–W14 | [Agent requests, approvals, reviews and audit](../openspec/changes/define-mobile-agent-oversight/proposal.md) | 73 | 46 |

### Workflow index

**Adopted** links to the [formal decision](mobile-spec-adoption.md) for the requirements and acceptance scenarios owned here. Companion IDs are recorded by their owning product. MVP, Beta and Future count source previews by their original release suggestion, including reused routes. Several previews may exercise the same decision. New screen reviews can refine that suggestion without changing the inventory.

| ID | Workflow | Previews | MVP / Beta / Future | Acceptance | Coverage |
| --- | --- | ---: | --- | --- | --- |
| W01 | [Wallet onboarding](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) | 18 | 18 / 0 / 0 | [W01-01…W01-12](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w01-wallet-onboarding) | [Adopted](mobile-spec-adoption.md#w01-w03) |
| W02 | [Identity and authorities](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w02) | 18 | 8 / 10 / 0 | [W02-01…W02-11](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w02-identity-and-authorities) | [Adopted](mobile-spec-adoption.md#w01-w03) |
| W03 | [Passkey transfer and recovery](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w03) | 18 | 8 / 6 / 4 | [W03-01…W03-15](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#requirement-w03-passkey-transfer-and-recovery) | [Adopted](mobile-spec-adoption.md#w01-w03) |
| W04 | [Agent registration](../openspec/changes/define-mobile-agent-management/coverage.md#w04) | 19 | 16 / 3 / 0 | [W04-01…W04-14](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w04-agent-registration) | [Adopted](mobile-spec-adoption.md#w04-w06) |
| W05 | [Agent directory and groups](../openspec/changes/define-mobile-agent-management/coverage.md#w05) | 19 | 6 / 6 / 7 | [W05-01…W05-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w05-agent-directory-and-groups) | [Adopted](mobile-spec-adoption.md#w04-w06) |
| W06 | [Subagent delegation](../openspec/changes/define-mobile-agent-management/coverage.md#w06) | 16 | 0 / 0 / 16 | [W06-01…W06-12](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#requirement-w06-subagent-delegation) | [Adopted](mobile-spec-adoption.md#w04-w06) |
| W07 | [Agent security](../openspec/changes/define-mobile-agent-protection/coverage.md#w07) | 16 | 0 / 13 / 3 | [W07-01…W07-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w07-agent-security) | [Adopted](mobile-spec-adoption.md#w07-w10) |
| W08 | [Security policies](../openspec/changes/define-mobile-agent-protection/coverage.md#w08) | 18 | 0 / 0 / 18 | [W08-01…W08-12](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w08-security-policies) | [Adopted](mobile-spec-adoption.md#w07-w10) |
| W09 | [Credential rotation](../openspec/changes/define-mobile-agent-protection/coverage.md#w09) | 16 | 9 / 4 / 3 | [W09-01…W09-13](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w09-credential-rotation) | [Adopted](mobile-spec-adoption.md#w07-w10) |
| W10 | [Compromised agent](../openspec/changes/define-mobile-agent-protection/coverage.md#w10) | 17 | 12 / 5 / 0 | [W10-01…W10-11](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#requirement-w10-compromised-agent) | [Adopted](mobile-spec-adoption.md#w07-w10) |
| W11 | [Agent access requests](../openspec/changes/define-mobile-agent-oversight/coverage.md#w11) | 16 | 14 / 2 / 0 | [W11-01…W11-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w11-agent-access-requests) | [Adopted](mobile-spec-adoption.md#w11-w14) |
| W12 | [Approval Center](../openspec/changes/define-mobile-agent-oversight/coverage.md#w12) | 25 | 13 / 9 / 3 | [W12-01…W12-15](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w12-approval-center) | [Adopted](mobile-spec-adoption.md#w11-w14) |
| W13 | [Permission reviews](../openspec/changes/define-mobile-agent-oversight/coverage.md#w13) | 16 | 0 / 8 / 8 | [W13-01…W13-11](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w13-permission-reviews) | [Adopted](mobile-spec-adoption.md#w11-w14) |
| W14 | [Agent activity and audit](../openspec/changes/define-mobile-agent-oversight/coverage.md#w14) | 16 | 7 / 6 / 3 | [W14-01…W14-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#requirement-w14-agent-activity-and-audit) | [Adopted](mobile-spec-adoption.md#w11-w14) |

## Linked sign-ins

The client paths live in `opensoft/openPass-spec` under `openspec/changes/define-mobile-wallet-handoffs/coverage.md`. Count their 34 previews and 27 scenarios once in the combined catalog.

- **X01** connects [wallet linking](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w01) and [passkey lifecycle](../openspec/changes/define-mobile-wallet-workflows/coverage.md#w03). W01.13 opens X01.1. Only the approved account-bound reference and permitted metadata return to the login.
- **X02** connects [agent registration and delegation](../openspec/changes/define-mobile-agent-management/coverage.md), [approvals and audit](../openspec/changes/define-mobile-agent-oversight/coverage.md) and [incident response](../openspec/changes/define-mobile-agent-protection/coverage.md#w10). W12.9 opens X02.3. The agent needs its own grant and separate broker authorization for the selected login.

## Keeping coverage current

Keep source IDs and scenario IDs stable. On design approval, update the affected preview row, its workflow criteria and both catalog summaries. Verify the destination and return route, including cancellation, locked access and stale responses. Record implementation and qualification separately. After archive, repoint the links to the adopted capability and archived decision.
