# 028 · Keep replacement and retirement separate

**openWallet · Beta 12 · Design approved by Brett · Delivery deferred · 2026-12-29**

[Joint decisions](../../requirements/mobile-deferred-beta.md#decisions) · [OpenSpec design](../../openspec/changes/define-mobile-agent-protection/design.md#deferred-beta-review) · [Requirements](spec.md) · [Plan](plan.md) · [Acceptance](acceptance.md) · [Tasks](tasks.md) · [Scope](delivery-scope.md)

Show the result from each custodian independently. New-key success cannot establish old-key rejection or a linked vault credential change.

**Predecessors** · [027](../027-mobile-agent-management/delivery-baseline.md)

Use the named agent and current authority from 027. Require an independent openPass decision for a linked credential. Do not substitute 013 sign-in permission, an agent signing key or a passkey link for custody approval.

**What stays separate.** Check the former signing-key version after an uncertain retirement without rotating again. A linked service credential needs its own openPass decision. The response plan must preserve containment while waiting.

## Screen index

5 deferred combinations · 5 scenarios · 2 source previews. Each review uses fictional inputs. Brett approved the suggested labels and expected outcomes for design and specification only. Every client remains outside delivery for these rows.

| Preview | Suggested label | Rows | Destination |
| --- | --- | ---: | --- |
| [W09.8 · Approve in openPass](#screen-w098) | Review the linked change in openPass | 3 | W09.8 · openWallet |
| [W10.9 · Linked openPass credential](#screen-w109) | Check the linked credential response | 2 | W10.9 · openWallet |

## How to read the checks

The combination ID links to the adopted scenario and its trigger. Apply the stated outcome on this screen only. The task order in each row is rule, view, flow, then feature close. A second criterion indicates an additional check. It adds no scenario. See the [row register](../../requirements/mobile-deferred-beta.csv) for exact source lines and return owners.

**When interrupted.** Require independent verifier and retirement results for the exact versions and a scoped openPass receipt. A missing response leaves only the disputed effect open. Never repeat an already confirmed switch. Return focus to the initiating control or a safe heading. Announce changes once in text, without reading protected values. On lost authority, redact the view and discard stale consent. Check the original operation before any retry.

### Screen W09.8

**Approve in openPass** · Suggested label “Review the linked change in openPass”

Withhold the linked switch on denial, cancellation, expired review or changed scope. Expose neither credential.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US3-W09-13-W09.8](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice) · [View](../../requirements/mobile-previews/W09-08.png) | If the new key works but rejection is unknown, check the old version only. Never extend expiry or disturb unaffected keys. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T018 · T017 · T019 · T020 |
| [028-US3-W09-02-W09.8](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-02-rotate-deliberately) · [View](../../requirements/mobile-previews/W09-08.png) | Verify replacement use for its purpose. Require separate vault approval and evidence of retirement and rejection of the old key. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |
| [028-US3-W09-08-W09.8](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-08-request-separate-custody-approval) · [View](../../requirements/mobile-previews/W09-08.png) | Send only the scoped review reference. Match the current owner, item and requested change before considering cutover. | US3 · SC-003 · [FR-003](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-003) | T016 · T017 · T019 · T020 |

[Screen index](#screen-index)

### Screen W10.9

**Linked openPass credential** · Suggested label “Check the linked credential response”

Keep the incident open while a required custodian or provider outcome remains unconfirmed.

| Combination and visual | Observable result for this screen | Story and checks | Tasks |
| --- | --- | --- | --- |
| [028-US1-W10-02-W10.9](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-02-revoke-and-rotate) · [View](../../requirements/mobile-previews/W10-09.png) | Show affected grants and dependent revocations separately from provider termination. Wallet rotation leaves the openPass decision independent. | US1 · SC-001 · [FR-004](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-004) | T007 · T006 · T009 · T020 |
| [028-US1-W10-07-W10.9](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-07-replace-affected-credentials) · [View](../../requirements/mobile-previews/W10-09.png) | Name each custodian and show approval, replacement and retirement independently. A newly active credential alone cannot close exposure. | US1 · SC-001 · [FR-004](../../specs/028-mobile-agent-protection/contracts/interactions.md#fr-004) | T007 · T006 · T009 · T020 |

[Screen index](#screen-index)
