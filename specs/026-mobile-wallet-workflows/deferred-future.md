# 026 · Recipient consent for an independent passkey copy

**openWallet · Future 10 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-future.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-wallet-workflows/design.md#deferred-future-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Require direct comparison of the recipient wallet, explicit holder approval and separate acceptance for one site registration at a time. Reject unsupported paths before exchange.

**Predecessors** · Independent start

Extend the W03.1 and W03.2 Beta comparison. Keep the registration’s original backup eligibility binding. At 013 an accepted copy cannot prove use of a different replacement credential.

**What stays separate.** W03.3 through W03.6 are Future even though W03.1 and W03.2 already have Beta decisions. A recipient copy requires fresh proof and acceptance for that exact recipient. It cannot change eligibility fixed at registration, prove independent backup coverage, replace an account association or satisfy X01.14.

## Screen index

12 deferred combinations · 4 scenarios · 4 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W03.3 · Choose a recipient](#screen-w033) | Compare recipient wallets | 3 | W03.3 · openWallet |
| [W03.4 · Sharing consent](#screen-w034) | Approve an independent copy | 3 | W03.4 · openWallet |
| [W03.5 · Accept a share](#screen-w035) | Accept this passkey share | 3 | W03.5 · openWallet |
| [W03.6 · Sharing receipt](#screen-w036) | Check the sharing result | 3 | W03.6 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-future.csv) for exact source lines and return owners.

**When interrupted.** Use the existing protected exchange only for authorized compatible endpoints with fresh proofs. Keep keys inside openWallet. Refuse mismatched, expired or retired copies. An unknown reply requires lookup, never another import. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W03.3

**Choose a recipient** · Suggested label “Compare recipient wallets”

Skip unsupported destinations. Display only the identity information needed for a direct comparison. Preserve the source entry on refusal.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US3-W03-01-W03.3](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-01-share-with-consent) · [View](../../requirements/mobile-previews/W03-03.png) | Require an explicit recipient choice for this eligible passkey. Keep a device move and site enrollment separate. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-05-W03.3](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-05-review-whether-a-copy-is-possible) · [View](../../requirements/mobile-previews/W03-03.png) | Name site, account and recipient wallet. Compare identities directly and recheck original eligibility, current policy and endpoint compatibility. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-12-W03.3](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [View](../../requirements/mobile-previews/W03-03.png) | Exclude the device-bound entry from a mixed selection before exchange. Offer separate site enrollment even if both entries share a provider. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |

[Screen index](#screen-index)

### Screen W03.4

**Sharing consent** · Suggested label “Approve an independent copy”

Do not infer consent from a provider match or earlier transfer. Changing either endpoint or registration invalidates the comparison.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US3-W03-01-W03.4](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-01-share-with-consent) · [View](../../requirements/mobile-previews/W03-04.png) | Ask the holder to approve only the displayed registration and wallet. Keep the destination pending independent acceptance. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-05-W03.4](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-05-review-whether-a-copy-is-possible) · [View](../../requirements/mobile-previews/W03-04.png) | Require fresh custody proof and show that local unlinking cannot recall a delivered copy. Cancel sends nothing. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-12-W03.4](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [View](../../requirements/mobile-previews/W03-04.png) | List excluded entries beside the eligible selection. No confirmation can change backup eligibility fixed at registration. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |

[Screen index](#screen-index)

### Screen W03.5

**Accept a share** · Suggested label “Accept this passkey share”

Verify the intended wallet and exact request again. A stale, refused or mismatched delivery cannot install anything or replace a local entry.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US3-W03-01-W03.5](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-01-share-with-consent) · [View](../../requirements/mobile-previews/W03-05.png) | Show the verified sender and registration to the intended recipient. Require separate acceptance before completing protected exchange. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-06-W03.5](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-06-check-the-receiving-endpoint) · [View](../../requirements/mobile-previews/W03-05.png) | Validate recipient custody for this site and request. Decline delivers nothing. Keep any accepted credential inside authorized wallet custody. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-12-W03.5](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [View](../../requirements/mobile-previews/W03-05.png) | Accept only the approved eligible credential. Reject a substituted device-bound entry without adding it through the mixed selection. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |

[Screen index](#screen-index)

### Screen W03.6

**Sharing receipt** · Suggested label “Check the sharing result”

Reconcile the same exchange after a lost reply. Never reveal key material, duplicate an import or recreate a retired copy.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [026-US3-W03-01-W03.6](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-01-share-with-consent) · [View](../../requirements/mobile-previews/W03-06.png) | Show confirmed, refused and unresolved outcomes per credential. A pending exchange is never marked delivered. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-06-W03.6](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-06-check-the-receiving-endpoint) · [View](../../requirements/mobile-previews/W03-06.png) | Explain independent custody and possible site replacement after delivery. The redacted receipt cannot withdraw a recipient’s copy. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |
| [026-US3-W03-12-W03.6](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [View](../../requirements/mobile-previews/W03-06.png) | For the excluded entry show “Enroll separately at the site”. Never count it as copied, replaced or protected at another endpoint. | US3 · SC-003 · [FR-003](../../specs/026-mobile-wallet-workflows/contracts/interactions.md#fr-003) | T017 · T018 · T020 · T021 |

[Screen index](#screen-index)
