# openWallet mobile Spec Kit design convergence

**A01–A11 approved by Brett · 2026-12-28 · Design and specification only**

[Decisions](#decisions) · [Feature order](#feature-order) · [Revision history](#revision-history) · [Design catalog](mobile-design-catalog.md) · [Task lists](mobile-speckit-tasks.md) · [Planning](mobile-speckit-planning.md) · [Handoff](mobile-speckit-handoff.md) · [Adoption](mobile-spec-adoption.md)

Brett approved all 11 clarifications across the 14 features together. “Approved all. Keep it design and spec only.” The decision covers the rules and planned checks below, with no exclusions. The approved order, release tiers, 64 functional requirements, 45 success criteria and 778 scenario assignments remain in force.

Use the original OpenSpec scenarios with the clarified Spec Kit decisions. Each entry identifies the prior ambiguity, the accepted rule and the outcome to check later. Links open files owned by this repository. For the other product use `opensoft/openPass-spec/requirements/mobile-speckit-convergence.md`.

## Feature order

| Step | Product | Feature | Needs | Decisions |
| ---: | --- | --- | --- | --- |
| 1 | openPass | 004 · Sign in and open Personal | Independent | [A01](#a01) · [A02](#a02) |
| 2 | openPass | 005 · Save and use private items | 004 | [A03](#a03) · [A04](#a04) |
| 3 | openPass | 006 · Find, organize and recover items | 004, 005 | [A04](#a04) |
| 4 | openPass | 007 · Share a login or a vault | 004, 005 | [A05](#a05) |
| 5 | openPass | 008 · Move and back up Personal | 004, 005, 006 | [A02](#a02) · [A06](#a06) |
| 6 | openPass | 009 · Manage an account and its sessions | 004, 007, 008 | [A07](#a07) |
| 7 | openPass | 010 · Recover access and limit device exposure | 004, 005, 008, 009 | [A06](#a06) |
| 8 | openPass | 011 · Manage membership, succession and recovery | 007, 009, 010 | [A08](#a08) |
| 9 | openPass | 012 · Review and fix security findings | 005, 006, 009, 010 | [A07](#a07) · [A09](#a09) |
| 10 | openWallet | [026 · Set up and recover a wallet](../specs/026-mobile-wallet-workflows/spec.md#decision-rules) | Independent | [A01](#a01) |
| 11 | openWallet | [027 · Register agents and delegate work](../specs/027-mobile-agent-management/spec.md#decision-rules) | 026 | [A10](#a10) |
| 12 | openWallet | [028 · Protect and contain agents](../specs/028-mobile-agent-protection/spec.md#decision-rules) | 027 | [A10](#a10) |
| 13 | openWallet | [029 · Decide and audit agent requests](../specs/029-mobile-agent-oversight/spec.md#decision-rules) | 026, 027, 028 | [A10](#a10) · [A11](#a11) |
| 14 | openPass | 013 · Connect passkey and agent sign-ins | 004, 005, 009, 026, 027, 028, 029 | [A01](#a01) · [A10](#a10) · [A11](#a11) |

## Decisions

### A01

**Separate account sign-in from saved-login lookup** · Medium priority · Approved

**Reviewed gap** · Account sign-in can happen before Personal exists. The later lookup requires an unlocked login. The provider task describes a status check but leaves the handoff between these purposes implicit.

**Decision** · Bind the optional account ceremony to the current provider, account attempt and intended subject. Reserve saved-login lookup for the opted-in, unlocked context. Only openWallet can confirm a check-only binding, approve a separate opaque credential reference or answer a fresh platform request. A lookup cannot do any of those things.

**Planned check** · Start without a vault. Cancel the provider return and retain the other permitted methods. Later, expire the lookup at 60 seconds or switch account. Clear its status without linking, signing in or treating failure as absence.

- **004 · openPass** · `define-mobile-onboarding` · FR-004 · M04-03 · T008
- **026 · openWallet** · [define-mobile-wallet-workflows](../openspec/changes/define-mobile-wallet-workflows/design.md) · [FR-001](../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-001) · [W01-12](../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response) · [T006, T010](../specs/026-mobile-wallet-workflows/tasks.md) · [Check](../specs/026-mobile-wallet-workflows/quickstart.md#approved-clarification-checks)
- **013 · openPass** · `define-mobile-wallet-handoffs` · FR-001 · X01-13, X01-14 · T005, T007, T010

### A02

**Reconcile imports across both entry points** · Medium priority · Approved

**Reviewed gap** · The reader list is shared. Both workflows also describe retry, but neither task says how a first-run import is recognized from Settings.

**Decision** · Use one import operation and one reviewed row identity per destination and review version, independent of entry point. Setup consumes the common import contract. A later Settings visit must resolve a pending operation before retrying its rows. Preserve Start empty when the reader is unavailable.

**Planned check** · Lose the reply after one row commits. Reopen from Settings. Count that row once, reconcile unknown rows and require a new decision for a changed destination revision.

- **004 · openPass** · `define-mobile-onboarding` · FR-008 · M08-07, M08-10 · T012
- **008 · openPass** · `define-mobile-data-portability` · FR-001 · P36-02, P36-08 · T003, T005, T007

### A03

**Block capture when Android caller proof changes** · High priority · Approved

**Reviewed gap** · The caller check and the later save decision sit in separate tasks. A one-time imported transfer could be mistaken for permission to capture or write.

**Decision** · Check the approved package, current signer, form and account before showing matches and again before use. A mismatch blocks fill and capture. A transfer needs its own current authorization, unexpired handoff, passphrase and single system use. A separate writable-vault decision is required for any save.

**Planned check** · Replace the signer between selection and return. Show no new matches, fill nothing and offer no capture. A valid transfer alone also leaves the vault unchanged.

- **005 · openPass** · `define-mobile-vault-items` · FR-003 · P06-05, P06-09 · T005, T009, T010

### A04

**Keep revision history inside its source vault** · Medium priority · Approved

**Reviewed gap** · Saved item names the vault and item separately. Revision names only the item. The reference does not say whether the vault is implicit.

**Decision** · Define Revision.item ID as a reference to the same vault and item as Saved item. Bind restore to that vault, its current head and current field permissions. A reference that cannot establish the original scope is ineligible.

**Planned check** · Give two vaults the same local item label and identifier. Switch vaults or change the head during review. Reject the stale restore without revealing restricted values or changing either history.

- **005 · openPass** · `define-mobile-vault-items` · FR-005 · P08-13 · T003, T016
- **006 · openPass** · `define-mobile-organization-and-search` · FR-005 · P15-06 · T016, T017

### A05

**Name the destination of a saved share** · Medium priority · Approved

**Reviewed gap** · Independent copy.created item ID describes a creation only. The approved outcome also allows a deliberate update to an existing item.

**Decision** · Use destination item ID for either committed result and distinguish created, updated, skipped and unresolved. An update requires the selected item and reviewed revision. Only a confirmed commit links to a saved item. Update the model and its T009 field reference together.

**Planned check** · Choose an existing record, lose the write reply and close the source link. Look up the same save without rereading the share. A committed update links to the original item once. A non-commit creates no copy.

- **007 · openPass** · `define-mobile-sharing` · FR-003 · P19-08, P19-09, P19-11 · T009, T012

### A06

**Apply travel exclusions before sync** · High priority · Approved

**Reviewed gap** · Ordinary conflict review preserves edits. A received travel exclusion removes them. The return task requires fresh online authority but leaves fresh offline enrollment implicit.

**Decision** · Apply current registration, travel policy and permissions before comparing or uploading queued revisions. Remove excluded drafts on receipt. Preserve only permitted encrypted work under ordinary expiry. Exiting travel requires a fresh online check. Offline use then requires separate new enrollment.

**Planned check** · Reconnect with a pending edit and a mandatory exclusion. Expect no upload or preview of that edit. Confirm exit online and keep offline access unavailable until enrollment succeeds.

- **008 · openPass** · `define-mobile-data-portability` · FR-002 · P37-08 · T015
- **010 · openPass** · `define-mobile-access-continuity` · FR-004, FR-005 · P34-13, P35-15 · T016, T019, T020

### A07

**Deduplicate incident notices by affected site** · Medium priority · Approved

**Reviewed gap** · Private alert identifies the incident and revision. The delivery limit is per affected site, which can include multiple logins.

**Decision** · Scope optional generic updates by account, incident, private site reference and material revision. Derive the site privately or carry an opaque reference. Keep mandatory notices independent. Reading or withholding an alert cannot resolve a finding.

**Planned check** · Replay one revision affecting two logins at site A and one at site B. Each eligible site can receive at most one generic update. No site or login appears in public text. Replaying the revision adds none.

- **009 · openPass** · `define-mobile-account-controls` · FR-004 · P30-12 · T011, T014
- **012 · openPass** · `define-mobile-security-fixes` · FR-001 · P21-22 · T019, T022

### A08

**Separate release notices from closure notices** · High priority · Approved

**Reviewed gap** · The model says a failed mandatory dispatch closes the attempt without disclosure. A closure message may fail after a beneficiary has already viewed data.

**Decision** · Require authoritative inbox and verified-email dispatch evidence for each due stage through release before disclosure. Withhold on uncertainty. A confirmed missing dispatch ends that attempt. After release, close access on revocation or deadline even if the closure notice is unresolved. Preserve the actual viewing record.

**Planned check** · Lose the release receipt and show nothing. Let an earlier cancellation win. In a separate released case, lose the closure receipt. End access on time, retain the unresolved notice and never claim prior views were recalled.

- **011 · openPass** · `define-mobile-family-and-organization` · FR-003 · P40-06, P40-12, P40-13, P40-14 · T020, T021, T023

### A09

**Expire only the pending password candidate** · Medium priority · Approved

**Reviewed gap** · The instruction to retire expired recovery material is broader than the weak-password scenario. It could be read to include recovery codes or a kit.

**Decision** · Limit expiry cleanup to the protected replacement candidate on the originating device. Reconcile the original save separately. Keep kits, recovery codes and the existing login intact. Require acceptance evidence and a separate authorized save before recording progress.

**Planned check** · Expire a candidate while the site outcome is unknown. Discard that candidate, keep the finding open and offer a private site check. No automatic submission, replacement or recovery-factor change follows.

- **012 · openPass** · `define-mobile-security-fixes` · FR-002, FR-004 · P24-11, P22-26 · T007, T008, T012

### A10

**Spend the last shared use once** · High priority · Approved

**Reviewed gap** · Use one operation identity and one authoritative consumption decision. Delegation checks the live chain. Task use coordinates a single atomic debit by the consuming authority. The broker requires the matching decision and independently enforces its own limits at durable admission. It never debits that allowance again. A hold or missing proof before admission prevents dispatch.

**Decision** · Use one operation identity and one authoritative consumption decision. Delegation checks the live chain. Task use obtains the consuming authority’s atomic result. The broker verifies that same result and its own limits before durable admission, without charging the ancestor again. Missing proof or a pre-admission hold stops dispatch.

**Planned check** · Race two children for the final use and lose the winner’s reply. Allow at most one debit and one dispatch. Resolve the original result only. A later hold prevents new use and cannot turn an unknown provider result into confirmed closure.

- **027 · openWallet** · [define-mobile-agent-management](../openspec/changes/define-mobile-agent-management/design.md) · [FR-003](../specs/027-mobile-agent-management/contracts/interactions.md#fr-003) · [W06-09](../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-09-use-a-child-grant) · [T018](../specs/027-mobile-agent-management/tasks.md) · [Check](../specs/027-mobile-agent-management/quickstart.md#approved-clarification-checks)
- **028 · openWallet** · [define-mobile-agent-protection](../openspec/changes/define-mobile-agent-protection/design.md) · [FR-004](../specs/028-mobile-agent-protection/contracts/interactions.md#fr-004) · [W10-11](../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch) · [T007](../specs/028-mobile-agent-protection/tasks.md) · [Check](../specs/028-mobile-agent-protection/quickstart.md#approved-clarification-checks)
- **029 · openWallet** · [define-mobile-agent-oversight](../openspec/changes/define-mobile-agent-oversight/design.md) · [FR-001](../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-001) · [FR-002](../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) · [W11-10](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-15](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · [T006, T009](../specs/029-mobile-agent-oversight/tasks.md) · [Check](../specs/029-mobile-agent-oversight/quickstart.md#approved-clarification-checks)
- **013 · openPass** · `define-mobile-wallet-handoffs` · FR-002 · X02-07, X02-13 · T017, T019

### A11

**Bind broker approval to tenant and expiry** · High priority · Approved

**Reviewed gap** · The governing broker rule already binds issuer, tenant and freshness. The mobile decision lists request and limits without making those checks explicit. The tenant on the separate passkey ceremony cannot supply broker authority.

**Decision** · Compare the applicable issuer, tenant and earliest effective expiry from current authoritative evidence alongside the existing decision fields. Reject missing, mismatched or expired evidence before retrieval. Bind the admission record to the verified decision without recording secrets.

**Planned check** · Keep the item and destination fixed. Change only the tenant or issuer, or let the shortest limit expire before admission. Each case must yield zero credential reads, upstream calls and successful-use receipts.

The existing issuer and tenant checks are governed by the openPass broker specification in `opensoft/openPass-spec/openspec/specs/agent-credential-broker/spec.md`. The mobile review cannot expand that authority.

- **029 · openWallet** · [define-mobile-agent-oversight](../openspec/changes/define-mobile-agent-oversight/design.md) · [FR-002](../specs/029-mobile-agent-oversight/contracts/interactions.md#fr-002) · [W12-15](../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities) · [T003, T009](../specs/029-mobile-agent-oversight/tasks.md) · [Check](../specs/029-mobile-agent-oversight/quickstart.md#approved-clarification-checks)
- **013 · openPass** · `define-mobile-wallet-handoffs` · FR-002 · X02-07, X02-12 · T013, T017

## Revision history

These fingerprints describe the A01–A11 revision. The subsequent [Approved readiness revision](mobile-speckit-readiness.md#approved-revision) records the current fingerprints, including revised test paths and planned commands.

The 16 adopted OpenSpec source files and the scenario maps retain their approved text. The revision adds decisions to the feature specifications, aligns the interaction contracts and logical models, and records the corresponding checks in the quickstarts. Original approval records remain in their phase indexes.

The 58 records now contain **347 logical fields**. A05 renames the Independent copy field to `destination item ID` and distinguishes `save outcome`. A11 names `issuer`, `tenant` and `effective expiry` on Broker decision. A07 derives the private site reference from the affected logins. These are design constraints. No storage format or wire protocol changes are authorized.

The same fingerprints apply in both repositories. Compute SHA-256 over the UTF-8 text with LF line endings and final newlines retained. Follow the original file order in each linked index. The indexes themselves are excluded.

| Document set | Original approval | After A01–A11 |
| --- | --- | --- |
| [OpenSpec](mobile-spec-adoption.md#reviewed-text) | `ebd211cf85b9d9f46c5cdc46a0ca1bdef7e9865ee6a2a9d3a5ad7b8b4afa591a` | `ebd211cf85b9d9f46c5cdc46a0ca1bdef7e9865ee6a2a9d3a5ad7b8b4afa591a` |
| [Handoff](mobile-speckit-handoff.md#reviewed-drafts) | `a27c21cd33ff7ab2bfc2791421e106356bee1dfe76997387adca1c6d7c6df762` | `2167bdfde086a885f1d26cdc15cdbc0b30c1e2ae70ce4312c40cca5e56bba78d` |
| [Planning](mobile-speckit-planning.md#reviewed-files) | `24e043ce358125afd37a1781e68f6ea97e1fab018eab54598ed0fb61ed52fc8d` | `9b997d7d365b11235bac3dc34644c0a89aff5e7f34a85d7cf7919452995a094d` |
| [Tasks](mobile-speckit-tasks.md#reviewed-files) | `60f3fc88e471c1ca2ab62e3979dfcc6ecfcb624b699749864425ac24bbb1ca18` | `9735e1fed12229dd4db49ca328f2051cac14c8b9c44115f43db0015f96a50ca3` |

## Scope of approval

The 302 Spec Kit tasks remain unchecked. Their identifiers, order, file lists and verification commands are unchanged. All 43 outstanding OpenSpec tasks remain open. Product testing, implementation, deployment and release remain deferred. The planned checks above carry no product evidence.

This is the design decision record for later reconciliation. Code-level Spec Kit convergence follows a separately authorized implementation run. Nothing in this approval starts that work.
