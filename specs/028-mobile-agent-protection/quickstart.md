# Quickstart — Protect and contain agents

**openWallet · 028-mobile-agent-protection · W07–W10**

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · **Quickstart**

## Local document check

Use a shell at the root of the matching spec worktree. Python 3 is sufficient. This read-only check compares the mapped cases with the adopted scenarios and checks the contract headings. It exercises no product behavior.

```sh
cd "$(git rev-parse --show-toplevel)/specs/028-mobile-agent-protection" || exit 1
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
sources = Path('../../openspec/changes/define-mobile-agent-protection/specs')
adopted = []
for source in sources.glob('*/spec.md'):
    text = source.read_text(encoding='utf-8')
    adopted.extend(re.findall(r'^#### Scenario: (\S+) ', text, re.M))
assert sorted(ids) == sorted(adopted)
assert len(ids) == len(set(ids)) == 48
print(len(ids), "distinct planned cases")
PY
```

Expect `48 distinct planned cases`. For the full review, open each [acceptance row](acceptance.md), including additional conditions in its linked scenario.

## Fictional walkthrough

Use a fictional parent, two dependent children and an unrelated sibling. Supply a versioned consumer policy, a replacement key reference and a provider that times out after local suspension.

Use a fresh copy for each branch. Advance a simulated clock and inject missing, delayed or conflicting replies at the stated boundary. Compare these results with the [interaction contracts](contracts/interactions.md).

| Action | Expected observation |
| --- | --- |
| Run monitor mode and withdraw an approval term before activating. | No grant changes during monitoring. The stale comparison cannot activate. |
| Switch a verified replacement and drop the old-key retirement reply. | One switch remains recorded. Only the retirement needs reconciliation. |
| Suspend the parent, withhold a provider reply and try to restore both children. | Unconfirmed sign-out remains visible. No child resumes and the unrelated sibling is unchanged. |

## Story checks

### 1. Contain the affected branch

Use a branch with two children and incomplete provider evidence. Verify what the portfolio counts and which wallets can be restored.

**SC-001** · There is one risk count per visible agent. No descendant resumes automatically after a parent is cleared.

[W07-05](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w07-05-reconcile-risk-counts) · [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)

### 2. Preview a policy before enforcing it

Run a monitor-only comparison and then remove one required approval term before activation.

**SC-002** · Monitoring performs zero enforcement actions. Only a still-current reviewed version can be activated.

[W08-03](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-03-monitor-first) · [W08-12](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w08-12-revalidate-before-enforcing)

### 3. Replace a credential without switching twice

Compare a failed verification before the switch with uncertain rejection of the old version afterward.

**SC-003** · An interrupted retirement causes zero repeat switches. A replacement is never counted as proof of old-key rejection.

[W09-10](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-10-distinguish-failures-across-cutover) · [W09-13](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w09-13-avoid-rotating-twice)

## Approved clarification checks

**A10** · Place a hold before admission and expect zero dispatches. Repeat after admission. Reconcile only the original outcome, stop new use and keep missing provider evidence visible. [W10-11](../../openspec/changes/define-mobile-agent-protection/specs/mobile-agent-protection/spec.md#scenario-w10-11-hold-an-unresolved-branch)

**R03** · Account for all 15 planned modules in this directory and all 58 across the four wallet features. Their feature-prefixed names must resolve uniquely from the repository root. A single directory result cannot establish full collection.

## Later qualification

Repeat on each supported client with disposable data and simulated dependencies. Check focus and reading order with a keyboard, enlarged text and a screen reader. Confirm that a locked or retired view exposes no protected value through history, notifications or accessible labels.

A local hold does not prove provider sign-out or retirement. Keep the affected branch held until required evidence exists and review each eligible restoration separately.

Record the case, exact client and service revisions, fixture, preconditions, expected result and sanitized observation. Report pass, fail, blocked, skipped and unknown separately. Clear disposable state between runs. No product result is asserted here.
