# Quickstart — Decide and audit agent requests

**openWallet · 029-mobile-agent-oversight · W11–W14**

[Plan](plan.md) · [Research](research.md) · [Data model](data-model.md) · [Interaction contracts](contracts/interactions.md) · **Quickstart**

## Local document check

Use a shell at the root of the matching spec worktree. Python 3 is sufficient. This read-only check compares the mapped cases with the adopted scenarios and checks the contract headings. It exercises no product behavior.

```sh
cd "$(git rev-parse --show-toplevel)/specs/029-mobile-agent-oversight" || exit 1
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
sources = Path('../../openspec/changes/define-mobile-agent-oversight/specs')
adopted = []
for source in sources.glob('*/spec.md'):
    text = source.read_text(encoding='utf-8')
    adopted.extend(re.findall(r'^#### Scenario: (\S+) ', text, re.M))
assert sorted(ids) == sorted(adopted)
assert len(ids) == len(set(ids)) == 46
print(len(ids), "distinct planned cases")
PY
```

Expect `46 distinct planned cases`. For the full review, open each [acceptance row](acceptance.md), including additional conditions in its linked scenario.

## Fictional walkthrough

Use two fictional children competing for one remaining read, a reviewer with two keys, a replacement reviewer and a task with one allowed aggregate read and two denied exports. Simulate late sign-out evidence.

Use a fresh copy for each branch. Advance a simulated clock and inject missing, delayed or conflicting replies at the stated boundary. Compare these results with the [interaction contracts](contracts/interactions.md).

| Action | Expected observation |
| --- | --- |
| Offer two keys for one holder under a two-holder policy. Reassign the open review. | Neither the second key nor the prior reviewer can complete the request. |
| Use two eligible children for the final read. Delay the winner’s reply. | One use is consumed. The other child sees exhaustion and the status check charges nothing. |
| Record a later hold, two denied exports and a missing provider reply. | The original read, separate denials, hold and unresolved provider outcome are individually traceable. |

## Story checks

### 1. Decide one bounded request

Use two children sharing the last parent use. Present a second key for one holder where two people are required.

**SC-001** · A final shared use can be spent once. Two keys held by one holder count as one holder.

[W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-13](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-13-prevent-duplicate-holder-approval)

### 2. Review grants without extending them

Reassign an open review and submit a mix of current and stale decisions. Compare deadlines and per-grant results.

**SC-002** · Every reviewed grant has an identifiable disposition or outstanding status. Reassignment extends zero grants.

[W13-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-07-confirm-individual-decisions) · [W13-11](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w13-11-recheck-who-can-decide)

### 3. Reconstruct a task after an incident

Follow one permitted read and two refused exports. Introduce a hold after admission but before the original response.

**SC-003** · Each permitted action traces to its acting key and grant chain. The bounded result contains zero reusable credentials or raw records.

[W14-07](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-07-account-for-returned-data) · [W14-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w14-10-retain-independent-outcomes)

## Approved clarification checks

**A10** · Race two descendants for one remaining use. Drop the winner’s response and confirm at most one debit and one dispatch. Report broker success only with the matching receipt. [W11-10](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w11-10-spend-a-shared-limit-once) · [W12-15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities)

**A11** · Change only issuer or tenant, then separately expire the shortest limit before admission. In each case verify no broker success is recorded. [W12-15](../../openspec/changes/define-mobile-agent-oversight/specs/mobile-agent-oversight/spec.md#scenario-w12-15-show-the-result-from-both-authorities)

**R03** · Account for all 14 planned modules in this directory and all 58 across the four wallet features. Their feature-prefixed names must resolve uniquely from the repository root. A single directory result cannot establish full collection.

## Later qualification

Repeat on each supported client with disposable data and simulated dependencies. Check focus and reading order with a keyboard, enlarged text and a screen reader. Confirm that a locked or retired view exposes no protected value through history, notifications or accessible labels.

Recheck authority at use. Only a matching broker receipt can establish broker completion. Separate admission, bounded delivery, later hold and any outstanding provider action.

Record the case, exact client and service revisions, fixture, preconditions, expected result and sanitized observation. Report pass, fail, blocked, skipped and unknown separately. Clear disposable state between runs. No product result is asserted here.
