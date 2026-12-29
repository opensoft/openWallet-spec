---
Status: ratified
Ratified: 2026-12-29 by the project owner for implementation and isolated testing only; see review/ratification-2026-12-29.md for the approved revision and limits.
code_surface: An additive holder class, new records for copy keys and verified versions, and a signer that checks which service a challenge is for.
target_release: unallocated; no product version or release tag is reserved here.
---

# A wallet for an agent that lasts

**Ratified on 2026-12-29 for implementation and isolated testing.** [Decision and scope](review/ratification-2026-12-29.md). This change creates no wallet, issues no key and approves no deployment. [Design](design.md) · [Wallet requirements](specs/openxwallet-lasting-agent-profile/spec.md) · [Signing requirements](specs/wallet-service-bound-signing/spec.md) · [Tasks](tasks.md)

## Why

openAgent will give each agent one ID for its whole life. Its [ratified proposal](https://github.com/opensoft/openAgent-spec/blob/74f303d31c1ee3f560592baf210a704d3ec05adb/openspec/changes/add-agent-id-registry/proposal.md) has the agent hold that ID and its key in openWallet. Three things are missing today:

- **A wallet that outlives a version.** The current [agent profile](../../specs/openxwallet-agent-profile/spec.md) treats a changed agent as a different agent. That is right for authority and wrong for a lasting identity.
- **Keys for running copies.** An agent's main key must stay off the machine where the agent runs. The copy that runs needs a key of its own that soon expires.
- **A wallet that knows who is asking.** The ratified [signing step](../add-challenge-proof-runtime/specs/wallet-challenge-proof/spec.md) receives only a fingerprint of the challenge. The wallet cannot see which service the challenge names, so a dishonest service could pass along a challenge meant for another.

## What Changes

- Add a **lasting agent** as a new kind of wallet holder, with its own profile beside the existing one. Its wallet, name and number continue when the agent changes.
- Keep authority strict. **Any change to the agent still ends its grants at once.** New grants need a newly verified version and a named person's approval.
- Give each wallet one **main key**, kept off the machine where the agent runs. It authorizes short-lived **copy keys** and does nothing else.
- Let the wallet **hold the agent ID** exactly as the registry issued it.
- Make the wallet **read the whole challenge** and refuse to sign unless it names the service the agent actually contacted.

## Capabilities

### New Capabilities

- `openxwallet-lasting-agent-profile` covers the wallet, its keys, its verified versions and its end.
- `wallet-service-bound-signing` covers what the wallet checks before it signs.

### Modified Capabilities

None. The core wallet rules, the existing agent profile and the ratified proof keep their exact text, fields and bytes. Existing agent wallets are not converted.

## Impact

| Project | What it needs to do | Who decides |
| --- | --- | --- |
| openWallet | Everything above, including one new value in the closed list of holder classes | This proposal |
| openAgent ([agreed](https://github.com/opensoft/openAgent-spec/blob/74f303d31c1ee3f560592baf210a704d3ec05adb/openspec/changes/add-agent-id-registry/alignment.md)) | Accept the first copy key with a request for an ID, tell the owner which number an agent received and when its ID is suspended, and give each service a name that an agent can match to its connection | openAgent's owners |
| openMFA (in its proposal) | Send the complete challenge to the wallet, and name the registry as the service during a test run | openMFA's owners |
| An agent's owner, such as a factory | Keep the main key, approve each use of it and sign copies out | Each owner |

The shared blockchain log is a separate proposal. Letting a service check an ID without openAgent also comes later.
