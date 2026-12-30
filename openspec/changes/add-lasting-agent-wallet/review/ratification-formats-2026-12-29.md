# Decision record: signed format

On 2026-12-29 the project owner reviewed the [copy key authorization](../formats.md) and ratified it as recorded at revision [a228ff9](https://github.com/opensoft/openWallet-spec/tree/a228ff90e34857c50213c7f3ea7a582483050a66/contracts). The file at that revision is the exact approved format. Any later change to a format needs a new version and a new approval. The commit that adds this record changes no format or requirement.

| Format | SHA-256 of the schema file |
| --- | --- |
| [Copy key authorization](../../../../contracts/copy-key-authorization-v0.schema.json) | `b3f7b372b51f677bea18648eac0ddf0c54cf01d71f9e542923b672a60ae55275` |

**Rule change approved in the same review.** An authorization for a new main key names the main key it replaces. An ordinary one states that it replaces none.

**Test answers.** The project owner also ratified openMFA's [test answer](https://github.com/opensoft/openMFA-spec/blob/7ed2a49f35419ac3cf81d187525a886a27d25006/contracts/test-answer-v0.schema.json) for both projects. A lasting agent's copy key signs it.

**What it covers.** Implementation and isolated testing with synthetic owners, agents, services and keys. It approves no real agent, key or service. The ratified challenge proof stays as it is. This adds to the [first decision record](ratification-2026-12-29.md), whose open decisions still stand.
