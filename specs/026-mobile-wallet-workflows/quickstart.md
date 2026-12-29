# Quickstart — Set up and recover a wallet

**openWallet · 026-mobile-wallet-workflows · W01–W03**

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · **Quickstart**

## Local document check

Use a shell at the root of the matching spec worktree. Python 3 is sufficient. This read-only check compares the mapped cases with the adopted scenarios and checks the contract headings. It exercises no product behavior.

```sh
cd "$(git rev-parse --show-toplevel)/specs/026-mobile-wallet-workflows" || exit 1
python3 - <<'PY'
from pathlib import Path
import re
for name in ('spec.md', 'plan.md', 'research.md', 'data-model.md', 'contracts/interactions.md', 'quickstart.md'):
    assert Path(name).stat().st_size > 0, name
mapping = Path('acceptance.md').read_text(encoding='utf-8')
ids = re.findall(r'^\| \[((?:MX|[MPWX]\d\d)-\d\d) ', mapping, re.M)
contracts = Path('contracts/interactions.md').read_text(encoding='utf-8')
headings = re.findall(r'^## (FR-\d{3})$', contracts, re.M)
assert headings == re.findall(r'^## (FR-\d{3})$', mapping, re.M)
sources = Path('../../openspec/changes/define-mobile-wallet-workflows/specs')
adopted = []
for source in sources.glob('*/spec.md'):
    text = source.read_text(encoding='utf-8')
    adopted.extend(re.findall(r'^#### Scenario: (\S+) ', text, re.M))
assert sorted(ids) == sorted(adopted)
assert len(ids) == len(set(ids)) == 38
print(len(ids), "distinct planned cases")
PY
```

Expect `38 distinct planned cases`. For the full review, open each [acceptance row](acceptance.md), including additional conditions in its linked scenario.

## Fictional walkthrough

Use Morgan’s simulated phone, a separately verified tablet, two site credentials with different backup eligibility and an app requesting an optional claim. Represent all proofs by fictional decisions.

Use a fresh copy for each branch. Advance a simulated clock and inject missing, delayed or conflicting replies at the stated boundary. Compare these results with the [interaction contracts](contracts/interactions.md).

| Action | Expected observation |
| --- | --- |
| Present the same phone twice, then enroll a separate tablet with one eligible credential. | The first comparison fails. Recovery readiness names only the covered credential. |
| Approve one selected claim and then request a continuing action. | Only the claim is disclosed. Continuing authority requires another decision. |
| Interrupt a mixed transfer. Confirm one destination sign-in and withdraw a missing device. | The device-bound entry stays separate. No source is removed automatically and site registration remains independently visible. |

## Story checks

### 1. Recognize the wallet and prepare a second device

Repeat a prior setup attempt and compare a separate recovery tablet with the initiating phone presented a second time.

**SC-001** · One resumed creation resolves to one wallet. A single device cannot count as two independent endpoints.

[W01-05](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-05-resolve-the-wallet-before-creation) · [W01-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-11-compare-distinct-recovery-devices)

### 2. Choose what an app can learn or do

Compare a request for an optional claim with a request to use key proof as continuing authority.

**SC-002** · A one-time disclosure creates zero continuing grants. The holder can identify every included claim before approval.

[W02-08](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-08-minimize-a-disclosure) · [W02-11](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w02-11-keep-custody-evidence-in-scope)

### 3. Move eligible passkeys without losing a working login

Select one device-bound and one eligible credential. Interrupt the eligible transfer and review each site before retiring anything.

**SC-003** · Every selected credential has a separate outcome. Zero originals retire before verified destination use and an explicit removal choice.

[W03-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-12-respect-original-backup-eligibility) · [W03-13](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w03-13-reconcile-a-partial-transfer)

## Approved clarification checks

**A01** · Expire the status or switch accounts. Expect no binding, credential link or assertion from lookup. A cancelled account ceremony cannot authorize the later login flow. [W01-12](../../openspec/changes/define-mobile-wallet-workflows/specs/mobile-wallet-workflows/spec.md#scenario-w01-12-limit-the-integration-response)

**R03** · Account for all 14 planned modules in this directory and all 58 across the four wallet features. Their feature-prefixed names must resolve uniquely from the repository root. A single directory result cannot establish full collection.

## Later qualification

Repeat on each supported client with disposable data and simulated dependencies. Check focus and reading order with a keyboard, enlarged text and a screen reader. Confirm that a locked or retired view exposes no protected value through history, notifications or accessible labels.

A key proof alone cannot establish human presence, a verified claim or ongoing authority. Never move a device-bound credential. Keep the source until verified destination use and a separate removal choice.

Record the case, exact client and service revisions, fixture, preconditions, expected result and sanitized observation. Report pass, fail, blocked, skipped and unknown separately. Clear disposable state between runs. No product result is asserted here.
