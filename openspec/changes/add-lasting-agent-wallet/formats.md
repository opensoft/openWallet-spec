# Record format

**Ratified on 2026-12-29 for implementation and isolated testing only.** The [decision record](review/ratification-formats-2026-12-29.md) names the exact file. It covers the [copy key authorization](../../../contracts/copy-key-authorization-v0.schema.json), the only new record that openWallet signs. openAgent's formats page lists all eight records that the three projects exchange and the rules they share. [Requirements](specs/openxwallet-lasting-agent-profile/spec.md) · [Design](design.md)

## What it says

The agent's main key signs it to let one copy key act for a limited time. The label is `openWallet.copy-key-authorization.v0\0`.

| Field | Meaning |
| --- | --- |
| `key_ref` | The main key that signed |
| `wallet_ref` | The agent's wallet |
| `copy_key` | The public half of the copy key. The private half stays where it was made. |
| `sign_out_number` | Higher than every earlier number for this wallet |
| `custody_model` | How the copy key is held, using the three existing models |
| `replaces_main_key` | Null for a normal sign-out. While a new main key proves itself, the main key it replaces. |
| `not_before`, `expires_at` | When the copy key may sign |

It names no agent number, because the first one is signed before the agent has a number. It grants nothing.

## Rules that the format alone cannot enforce

- The registry accepts it only from the wallet's current main key, or from a proposed main key whose `replaces_main_key` names the current one.
- An authorization that names a replaced key is never an ordinary sign-out, and the reverse.
- A repeated or lower sign-out number is refused.
- The end time is later than the start time, and the difference stays within the owner's limit.

## How the ratified proof uses it

The proof's bytes do not change. Its `binding_ref` is the digest of this record, `binding_revision` is the sign-out number, `key_ref` is the copy key and `custody_ref` is the custody model.

## Agreed choice

The project owner agreed to this choice on 2026-12-29.

**A replacement names the key it replaces.** Without that field, an ordinary sign-out signed by a proposed key would look the same as a replacement.

## Found while testing

The reference key registry in the code leg refuses to move a key from one subject to another. A lasting agent's first copy key must make that move once, from the request reference to the agent's number. The build should allow it only when the ID is issued.

## Examples

The [examples](../../../tests/runtime_contracts/examples/) show a first sign-out and a main key replacement, with real signatures from public test keys. Never use those keys for anything real.
