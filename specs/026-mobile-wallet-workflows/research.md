# Research — Set up and recover a wallet

**openWallet · 026-mobile-wallet-workflows · W01–W03**

[Plan](plan.md) · **Research** · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · [Quickstart](quickstart.md)

## Decisions

### 1. Record endpoint coverage per credential

**Rationale** · An enrolled recovery device can cover only eligible credentials for which required proofs and recovery data exist.

**Alternative considered** · One wallet-wide Ready flag would incorrectly promise recovery for a device-bound credential.

### 2. Separate one-time disclosure from ongoing authority

**Rationale** · An app may require only a selected claim. Authority needs a distinct bounded grant and an eligible issuer chain.

**Alternative considered** · Treating a signature or membership card as permission could grant unreviewed actions.

### 3. Keep discovery separate from credential use

**Rationale** · The exact-login lookup can report a bounded status without exposing inventory. The holder makes a second decision to link.

**Alternative considered** · Returning credential candidates during lookup would reveal unrelated accounts and couple discovery to registration.

## Evidence and dependencies

[Adopted design](../../openspec/changes/define-mobile-wallet-workflows/design.md) · [Decision rules](spec.md#decision-rules) · [W2-17](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-17-wallet-custody-and-recovery-readiness) · [W2-18](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-18-passkey-transfer-eligibility) · [W2-23](../../openspec/changes/define-mobile-wallet-workflows/design.md#w2-23-verified-passkey-handoff)

The [wallet core](../../openspec/specs/openxwallet/spec.md) and [agent profile](../../openspec/specs/openxwallet-agent-profile/spec.md) govern holder and grant meaning. The [reference custody plan](../017-reference-custody/plan.md) supplies an offline design precedent. Its Python service does not establish availability of a mobile provider.

Consult the [lookup](../../openspec/changes/add-openwallet-passkey-lookup/design.md) and [provider](../../openspec/changes/add-openwallet-passkey-provider/design.md) proposals independently. Require matching supported versions before exposing either action.

The holder must distinguish device custody, identity claims, delegated authority and recovery eligibility. This is an independent starting point in the [approved order](../../requirements/mobile-speckit-handoff.md#order).

## Limits of this decision

W01.13 offers the optional X01.1 connection. A check-only confirmation gives no linking or signing permission. A trusted openPass phone cannot satisfy wallet enrollment.

Client capability, service availability and performance still need direct evidence. Preserve every original destination tier and keep unavailable actions explicit.
