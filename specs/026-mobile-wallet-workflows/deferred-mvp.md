# 026 · Work sign-in and continuing access

**openWallet · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint review](../../requirements/mobile-deferred-mvp.md) · [OpenSpec design](../../openspec/changes/define-mobile-wallet-workflows/design.md#deferred-mvp-review) · [Spec Kit requirements](spec.md#success-criteria) · [Plan](plan.md#review-sequence) · [Acceptance](acceptance.md) · [Task coverage](tasks.md#acceptance-coverage)

**Decisions D3 and D4 · Confirm the wallet holder before considering any app grant.** Work sign-in can establish who returned. It cannot authorize an app. Show one-time disclosure and continuing access as separate decisions. The following examples use a fictional Northstar workspace, Maple Identity and the Field Notes app.

## Screen decisions

### Work account

**W01.4 · Work account.** Show “Sign in to Northstar” and “Verified by Maple Identity”. Name the account the person selected and where the return will go. **Continue to Maple Identity** starts one bound request only if this organization and issuer are configured. A domain suggestion cannot start a redirect. **Choose another account** abandons the outstanding request. If work sign-in is required and unavailable, allow exit without substituting personal verification for work access.

**W01.5 · Verify identity.** The work return must match the authenticated subject, issuer, organization, tenant, initiating request and intended client. Treat a cancelled, expired, reused or mismatched response as unusable. “We couldn’t verify this work account” offers **Start again**. Never display an unexpected account. A valid identity check leads to existing-wallet resolution, then return or an explicit creation choice. It cannot enroll a device, issue an organization card, create an agent or link openPass. The independent holder check for W01-01 on this same screen remains in First.

### Continuing access

**W02.15 · Manage a grant.** Show the verified source, holder, recipient, purpose, resource, allowed action, limit and end time. For example, Field Notes may read the Northstar schedule once before 16:00 local time today. Display the full date and time zone in a real review. Show **Allow once** for a disclosure only when applicable. **Approve continuing access** requires its own review of a delegable source. If delegation is unavailable, keep the existing details and withdrawal route. Never offer to turn a prior disclosure into permission.

**W02.16 · App access.** Show each authority path separately. A revocation stops dependent access immediately on the authoritative change. The app can still have a different grant. **W02.17 · Activity** shows the same action and scoped result without personal claims. Distinguish a confirmed withdrawal from an unconfirmed external receipt. Announce a state change once and return focus to the original app row. Keep earlier disclosure visible as a separate historical fact. New issue is deferred. W02-10 still covers withdrawal for existing rights in First.

## Acceptance by combination

Each row describes an approved design check using fictional inputs. No product results are recorded. The ID links to the adopted scenario. The two source line numbers refer to [selection](../../requirements/mobile-delivery-scope/selection.csv) and [handoff](../../requirements/mobile-delivery-handoff/scope.csv), counting the header as line 1. All rows remain deferred on every client.

| Combination and source lines | Given or when | Expected result | Refusal or interruption |
| --- | --- | --- | --- |
| [026-US1-W01-01-W01.4](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-01-create-or-return) · 5 / 5 | Alex chooses a work account on a new phone. Northstar already has a wallet for the verified subject. | Resolve the configured organization and issuer before routing. On verified return find the original wallet before offering creation. An interrupted creation resumes by its original reference. | A matching email suffix or unavailable directory never creates a wallet. Stop on unresolved identity or creation status. |
| [026-US1-W01-06-W01.4](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-06-validate-a-managed-identity) · 23 / 23 | A sign-in option suggests Northstar from an address. | Display the intended organization and configured issuer for confirmation. Bind only the selected account to this request. | An unverified organization, issuer change or cancelled selection leaves credentials, membership and existing links untouched. |
| [026-US1-W01-06-W01.5](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-06-validate-a-managed-identity) · 24 / 24 | A valid-looking work callback arrives after Alex chose another account. | Accept a single current return only for the original issuer, tenant, subject, client and request. Continue to wallet resolution, separately from issue and enrollment. | Reject this stale callback and hide the unexpected identity. No wallet, credential, membership or new device is attached. Offer a fresh start. |
| [026-US2-W02-04-W02.15](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-04-delegate-and-withdraw) · 64 / 64 | Field Notes requests continuing access after a one-time disclosure. | Verify the current source allows delegation. Preview the narrower grant, recipient, end time and withdrawal effect. Only a separate approval can request issue. | Decline or lose the source. No continuing authority appears. A membership card or previous consent never supplies the missing grant. |
| [026-US2-W02-04-W02.16](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-04-delegate-and-withdraw) · 65 / 65 | An issued app grant derives from Northstar. A separate direct grant also allows reading another schedule. | Show the confirmed grant and each source. Withdrawal disables the derived path, outstanding approvals and its descendants. Preserve the independent direct grant. | While the withdrawal outcome is unknown, block reliance on the disputed path and look up the same request. Do not say all app access ended. |
| [026-US2-W02-04-W02.17](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-04-delegate-and-withdraw) · 66 / 66 | After withdrawal, Alex opens the activity entry for the same grant. | Match the redacted issue and withdrawal receipts to that grant. Show confirmed scope, time and remaining exposure. Previously disclosed data may remain with the recipient. | An absent receipt stays unconfirmed. Late issue messages cannot reinstate access. Never show a claim value or infer deletion at the recipient. |
| [026-US2-W02-09-W02.15](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-09-delegate-within-the-source-grant) · 81 / 81 | A request for read-only schedule access changes to edit or extends beyond the parent deadline during review. | At issue recheck audience, action, resource, limits, expiry and current delegability. A confirmed narrower issue has a distinct identity and source. | Reject an expanded or stale request and invalidate the approval. An interrupted write stays pending until reconciled. Do not issue a second grant. |

## Spec Kit trace

| Screen and original design | Contract | Primary story and criterion | Rule | View | Flow | Close |
| --- | --- | --- | --- | --- | --- | --- |
| [W01.4 · Work account](../../requirements/mobile-previews/W01-04.png) | [FR-001](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-001) | US1 · SC-001 | T007 | T008 | T011 | T021 |
| [W01.5 · Verify identity](../../requirements/mobile-previews/W01-05.png) | [FR-001](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-001) | US1 · SC-001 | T007 | T008 | T011 | T021 |
| [W02.15 · Manage a grant](../../requirements/mobile-previews/W02-15.png) | [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | US2 · SC-002 | T015 | T014 | T016 | T021 |
| [W02.16 · App access](../../requirements/mobile-previews/W02-16.png) | [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | US2 · SC-002 | T015 | T014 | T016 | T021 |
| [W02.17 · Activity](../../requirements/mobile-previews/W02-17.png) | [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | US2 · SC-002 | T015 | T014 | T016 | T021 |

[Wallet holder](data-model.md#wallet-holder) keeps the tenant, issuer evidence and creation reference separate from device trust. [Claim or grant](data-model.md#claim-or-grant) distinguishes selected claims from app authority. For this review, also show the source relationship, recipient, action, resource, limits, issue status and withdrawal result. Treat these as review facts pending a supported grant contract. SC-001 counts one wallet for the same creation. SC-002 requires zero ongoing grants from disclosure alone.

## Review boundary

**Before widening scope** identify the supported issuer setup, exact return checks, source of delegability, withdrawal authority and dependent status mapping. Keep W02.5 and W02.6 organization cards and W02.13 and W02.14 creation previews in Beta. These seven combinations do not add managed clients or authorize delegation. See the [passkey boundary](../../requirements/mobile-deferred-mvp.md#passkeys) before carrying holder identity into openPass 013.

These refinements supplement the approved criteria. The original screen tier, selected clients, story assignments, task checkboxes and evidence status stay as recorded. A change to First or Next requires a separate decision.
