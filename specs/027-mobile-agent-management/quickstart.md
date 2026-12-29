# Quickstart — Register agents and delegate work

**openWallet · 027-mobile-agent-management · W04–W06**

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · **Quickstart**

## Local document check

Use a shell at the root of the matching spec worktree. Python 3 is sufficient. This read-only check compares the mapped cases with the adopted scenarios and checks the contract headings. It exercises no product behavior.

```sh
cd "$(git rev-parse --show-toplevel)/specs/027-mobile-agent-management" || exit 1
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
sources = Path('../../openspec/changes/define-mobile-agent-management/specs')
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

Use a fictional Report agent with two group memberships, one independent child, a second key for the original holder and one allowed delegation level. Simulate a missing observation and a confirmed tool change separately.

Use a fresh copy for each branch. Advance a simulated clock and inject missing, delayed or conflicting replies at the stated boundary. Compare these results with the [interaction contracts](contracts/interactions.md).

| Action | Expected observation |
| --- | --- |
| Confirm registration twice and compare one missing component with a changed tool. | One wallet exists. Missing evidence blocks use. Confirmed drift invalidates derived grants. |
| Remove a group hold after drift. | Independent restrictions remain. No grant is recreated automatically. |
| Authorize the last delegation level, then withdraw the parent. | The child has no next level. Further use fails without changing unrelated grants. |

## Story checks

### 1. Register a verified agent once

Use a fictional agent with a complete declaration. Repeat confirmation and compare missing proof with a changed tool.

**SC-001** · One registration produces one wallet and zero implicit permissions. No affected descendant can continue after confirmed drift.

[W04-08](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-08-create-exactly-one-wallet) · [W04-13](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w04-13-distinguish-missing-proof-from-drift)

### 2. See the actual effect of a group change

Place one agent in two groups, suspend it and change its composition before resuming the group.

**SC-002** · Group resumption restores zero grants for a changed composition. Unaffected members retain their own results.

[W05-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-07-preview-roster-changes) · [W05-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w05-12-require-human-issuance-after-drift)

### 3. Delegate a narrower task

Use the final permitted delegation level and then make the parent unavailable before the child acts.

**SC-003** · No child exceeds any ancestor’s limit. One remaining level permits at most one additional level of delegation.

[W06-07](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-07-count-remaining-handoffs) · [W06-12](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-12-reject-an-unavailable-ancestor)

## Approved clarification checks

**A10** · Race two eligible children for the final use and lose the winning reply. Check one authoritative debit at most, no independent delegation debit and no retry of the effect. [W06-09](../../openspec/changes/define-mobile-agent-management/specs/mobile-agent-management/spec.md#scenario-w06-09-use-a-child-grant)

**R03** · Account for all 15 planned modules in this directory and all 58 across the four wallet features. Their feature-prefixed names must resolve uniquely from the repository root. A single directory result cannot establish full collection.

## Later qualification

Repeat on each supported client with disposable data and simulated dependencies. Check focus and reading order with a keyboard, enlarged text and a screen reader. Confirm that a locked or retired view exposes no protected value through history, notifications or accessible labels.

A missing comparison blocks use without asserting drift. A confirmed change invalidates affected authority and descendants. Require explicit human issuance before resuming under a changed composition.

Record the case, exact client and service revisions, fixture, preconditions, expected result and sanitized observation. Report pass, fail, blocked, skipped and unknown separately. Clear disposable state between runs. No product result is asserted here.
