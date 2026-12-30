# 026 · Membership, delegated access and passkey sharing

**openWallet · Beta 10 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-beta.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-wallet-workflows/design.md#deferred-beta-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Treat membership, actual permissions and permission to delegate as three different facts. Make each independent copy a separate recipient decision.

**Predecessors** · Independent start

Begin with independent holder verification. Apply D3 to work identity and D4 to grant issue and withdrawal. Keep D6 and the original account binding intact. W03 sharing requires a distinct recipient, unlike a move between the holder’s own devices.

**What stays separate.** Apply W02-10 to existing withdrawal independently of proposed grant creation. Treat membership, one-time disclosure and delegation as separate permissions. A W03 share is neither a transfer between owned devices nor a substitute for distinct replacement use at X01.14.

## Screen index

14 deferred combinations · 7 scenarios · 7 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W02.5 · Organizations](#screen-w025) | Review organizations | 2 | W02.5 · openWallet |
| [W02.6 · Member card](#screen-w026) | Inspect this membership | 2 | W02.6 · openWallet |
| [W02.13 · Delegate access](#screen-w0213) | Choose a narrower permission | 2 | W02.13 · openWallet |
| [W02.14 · Approve an authority](#screen-w0214) | Review access before approval | 2 | W02.14 · openWallet |
| [W02.18 · Membership ended](#screen-w0218) | What changed when membership ended | 2 | W02.18 · openWallet |
| [W03.1 · Passkey tools](#screen-w031) | Review passkey sharing options | 2 | W03.1 · openWallet |
| [W03.2 · Choose a passkey](#screen-w032) | Confirm the passkey and recipient | 2 | W03.2 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-beta.csv) for exact source lines and return owners.

**When interrupted.** Require verified membership, source authority, current transfer policy and independently authorized eligible wallets. A reference example cannot establish a supported installed provider or permit sharing in First or Next. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W02.5

**Organizations** · Suggested label “Review organizations”

Unavailable membership data stays unconfirmed. Do not infer access from an email domain.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US2-W02-02-W02.5](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-02-inspect-authority) · [View](../../requirements/mobile-previews/W02-05.png) | List membership validity, usable rights and delegation eligibility separately for each organization. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T013 · T014 · T016 · T021 |
| [026-US2-W02-06-W02.5](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-06-distinguish-a-membership-card) · [View](../../requirements/mobile-previews/W02-05.png) | Name the membership source and role. Keep issued identity credentials separate from organization cards. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T013 · T014 · T016 · T021 |

[Screen index](#screen-index)

### Screen W02.6

**Member card** · Suggested label “Inspect this membership”

Display the verified source and current status before any dependent action. A card alone cannot grant permission.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US2-W02-02-W02.6](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-02-inspect-authority) · [View](../../requirements/mobile-previews/W02-06.png) | Show the selected membership’s actual grants. Disable delegation when a valid role lacks a delegable source. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T013 · T014 · T016 · T021 |
| [026-US2-W02-06-W02.6](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-06-distinguish-a-membership-card) · [View](../../requirements/mobile-previews/W02-06.png) | Distinguish Northstar’s role record from a verified holder identity. A matching display name is insufficient. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T013 · T014 · T016 · T021 |

[Screen index](#screen-index)

### Screen W02.13

**Delegate access** · Suggested label “Choose a narrower permission”

Cancel leaves the previous grants unchanged. A one-time disclosure cannot seed continuing authority.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US2-W02-04-W02.13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-04-delegate-and-withdraw) · [View](../../requirements/mobile-previews/W02-13.png) | Confirm the selected source allows delegation. Identify recipient, action and end time before review. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T015 · T014 · T016 · T021 |
| [026-US2-W02-09-W02.13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-09-delegate-within-the-source-grant) · [View](../../requirements/mobile-previews/W02-13.png) | Constrain audience, resource, action, lifetime and use limits to the live source. Block a wider request at selection. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T015 · T014 · T016 · T021 |

[Screen index](#screen-index)

### Screen W02.14

**Approve an authority** · Suggested label “Review access before approval”

If the source or recipient changes, retire the approval. Check the original operation before retrying a lost response.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US2-W02-04-W02.14](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-04-delegate-and-withdraw) · [View](../../requirements/mobile-previews/W02-14.png) | Require explicit holder approval and confirmed issue before linking the distinct grant to App access and Activity. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T015 · T014 · T016 · T021 |
| [026-US2-W02-09-W02.14](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-09-delegate-within-the-source-grant) · [View](../../requirements/mobile-previews/W02-14.png) | Recheck all proposed limits and expiry at confirmation. Never label an unconfirmed or stale decision Active. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T015 · T014 · T016 · T021 |

[Screen index](#screen-index)

### Screen W02.18

**Membership ended** · Suggested label “What changed when membership ended”

Keep unrelated direct grants and credentials visible. Do not promise recall of previously disclosed data.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US2-W02-10-W02.18](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-10-withdraw-dependent-access) · [View](../../requirements/mobile-previews/W02-18.png) | Immediately disable dependent permissions and outstanding approvals on authoritative withdrawal. Refresh app status and the corresponding events. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T015 · T014 · T016 · T021 |
| [026-US2-W02-02-W02.18](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-02-inspect-authority) · [View](../../requirements/mobile-previews/W02-18.png) | Show the ended source and identify the derived rights it invalidated. Keep independent memberships separate. | US2 · SC-002 · [FR-002](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-002) | T013 · T014 · T016 · T021 |

[Screen index](#screen-index)

### Screen W03.1

**Passkey tools** · Suggested label “Review passkey sharing options”

Withhold unsupported transfer. Offer a separate site enrollment route for a device-bound credential.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US3-W03-01-W03.1](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-01-share-with-consent) · [View](../../requirements/mobile-previews/W03-01.png) | Distinguish a recipient share from a personal device move. Preview eligibility and both consent steps before any exchange. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-05-W03.1](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-05-review-whether-a-copy-is-possible) · [View](../../requirements/mobile-previews/W03-01.png) | Explain independent custody and lack of recall. Respect the backup eligibility fixed at registration, even after a later policy change. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |

[Screen index](#screen-index)

### Screen W03.2

**Choose a passkey** · Suggested label “Confirm the passkey and recipient”

A refused, expired or mismatched destination receives nothing. The receipt must contain no raw key material.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US3-W03-01-W03.2](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-01-share-with-consent) · [View](../../requirements/mobile-previews/W03-02.png) | Require holder approval and acceptance by the exact eligible recipient through protected wallet exchange. Reconcile only the matching receipt. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-05-W03.2](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-05-review-whether-a-copy-is-possible) · [View](../../requirements/mobile-previews/W03-02.png) | Show site, account and recipient wallet for direct identity comparison. Verify compatibility, original eligibility, current policy and fresh custody proofs. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |

[Screen index](#screen-index)
