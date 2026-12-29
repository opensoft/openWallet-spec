# Wallet Bindings Paired with an openMFA Face Factor — Brainstorm

Status: brainstorm
Kind: architecture
Summary: State what openWallet must preserve when openMFA pairs a wallet possession binding with a face inherence factor.
Topics: wallet-mfa, openwallet, openmfa, biometrics, custody, assurance
Repository context: opensoft/openWallet-spec with cross-product integration references
Captured: 2026-12-27

## Possible feats

- Prove that a paired face factor cannot raise a wallet key's custody ceiling or grant authority.
- Keep biometric data out of every wallet record, proof and transport.

## Context

openMFA is evaluating a self-hosted face factor: AdaFace-class comparison plus multi-frame presentation-attack detection. See the [openMFA face-factor review](https://github.com/opensoft/openMFA-spec/blob/main/ideation/brainstorm/openmfa-face-verification-factor.md) and the [implementation plan](https://github.com/opensoft/openMFA-spec/blob/main/ideation/brainstorm/openmfa-face-factor-implementation-plan.md).

That plan never lets a face check stand alone. It is valid only inside an openMFA challenge that also verifies a current wallet possession binding for the same subject. This note records what that pairing means on the wallet side. openWallet owns proof production and the custody contracts; openMFA owns the face verification.

## 1. Pairing with a wallet binding

- The pairing happens in openMFA, not in the wallet. The wallet signs the same bound challenge it signs today (tenant, audience, nonce, expiry, optional operation digest) with no new fields.
- openMFA's face record carries `bound_to = <wallet binding_ref>`. openMFA refuses the pair when the face binding and the wallet binding resolve to different subjects.
- openWallet's contribution stays the current trusted binding: key membership, key state, revision and revocation, resolved by the registry the openMFA wallet adapter already uses.
- Retiring or rotating a wallet key, revoking standing, or changing a binding revision invalidates any paired receipt at consumption. The wallet doesn't track face bindings. openMFA rechecks the wallet binding on fresh use, as it already does for possession-only receipts.
- A wallet key may be paired with at most the face bindings openMFA records for that subject. The wallet does not declare, list or enumerate them.

## 2. Custody ceilings are preserved

- A face factor is inherence evidence about the human at capture time. It says nothing about where the wallet key lives or who can invoke it.
- The presenting key's declared custody ceiling is unchanged by a paired face factor. A freely invocable software key paired with a face match is still a freely invocable software key. The receipt reports both facts separately and must not merge them into a higher custody class.
- The ceiling rules in the [core spec](../../openspec/specs/openxwallet/spec.md) (a key's ceiling may not outrank the wallet's own) apply unchanged. Nothing in a face receipt is an input to custody evaluation.
- Grant scope and domain authority are unchanged. A face match confers no permission and is not human approval. Approval stays a separate domain decision in a distinct session, per the [wallet synthesis](wallet-mfa-synthesis-wallet-profile.md).
- A test for any future profile: given the same key, grant and custody record, the authority decision is identical with and without a paired face factor. Only the openMFA assurance profile may differ.

## 3. No biometric data in the wallet

- Wallet records, key declarations, proofs, grant chains and the custody registry carry no face images, frames, templates, embeddings, scores, liveness results or demographic attributes. This extends the existing exclusion of TOTP seeds, private keys, recovery codes and factor responses in [verification references](wallet-mfa-verification-references.md).
- A wallet client may *launch* an openMFA capture, for example by handing off to openMFA's capture page or native capture SDK with the challenge ID. Frames go from the capture surface directly to openMFA. They are never relayed through, cached by or signed by the wallet.
- The wallet's signed proof covers the challenge only. It never covers biometric content, so a wallet signature can't be read as attesting a face match.
- Enrollment, consent, template custody, retention and deletion are openMFA's responsibility. Deleting a face binding needs no wallet change. Retiring a wallet key needs no biometric action beyond openMFA refusing the now-unbound pair.

## Governance

This brainstorm leaves the published schemas, the closed custody registry and the core requirements at their baseline. If a future profile needs a wallet-side field, for example a declared "pairing permitted" flag, that is an OpenSpec proposal in this leg, coordinated with openMFA's receipt v1 change. The default is no wallet contract change.

## Relationships

[Verification references](wallet-mfa-verification-references.md) sets the custody-preservation rule this note applies. [Proof profile](wallet-mfa-proof-profile.md) defines the challenge the wallet signs. [Wallet overview](wallet-mfa-overview.md) maps the packet.
