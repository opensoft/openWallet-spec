# Lasting agent wallet design

**Ratified for implementation and isolated testing.** [Decision](review/ratification-2026-12-29.md) · [Proposal](proposal.md) · [Wallet requirements](specs/openxwallet-lasting-agent-profile/spec.md) · [Signing requirements](specs/wallet-service-bound-signing/spec.md) · [Tasks](tasks.md)

## Context

openAgent's [ratified design](https://github.com/opensoft/openAgent-spec/blob/74f303d31c1ee3f560592baf210a704d3ec05adb/openspec/changes/add-agent-id-registry/design.md) splits the work. openAgent issues agent IDs and keeps the official record. openMFA runs the tests and checks, as set out in its [proposal](https://github.com/opensoft/openMFA-spec/blob/89dec7017905d86716cdd5217ecaa4ede79dcc67/openspec/changes/add-agent-baselines-and-checks/proposal.md). openWallet holds the agent's ID and keys. This design covers openWallet's share.

Every choice marked **Settled** is agreed. The project owner made some of them in openAgent's design and accepted the rest on 2026-12-29. The [decision record](review/ratification-2026-12-29.md) says what the ratification covers. It does not speak for openAgent or openMFA where they must agree. What is still undecided is under [Open Questions](#open-questions).

### Words used here

| Term | Meaning |
| --- | --- |
| **Lasting agent** | An agent that stays the same agent when its model, instructions or tools change |
| **Owner** | The organization accountable for the agent, such as the factory that runs it |
| **Registry** | The service that issued the agent's ID. openAgent's agentRegistrar is the first. |
| **Main key** | The key that stands for the agent for as long as it lasts |
| **Copy key** | A short-lived key for one running copy, authorized by the main key |
| **Sign-out number** | A number that rises each time the owner signs out a copy |
| **Verified version** | One exact setup of the agent that the registry has accepted |
| **Grant** | Permission to do something. It is separate from the agent's ID. |

## Goals / Non-Goals

**Goals.** Let one wallet follow an agent for its whole life. Keep permission tied to what the agent is right now. Keep the main key away from the running agent. Stop a wallet from answering for the wrong service.

**Outside scope.** Issuing IDs or numbers, running checks, deciding what an agent may do, the blockchain log, checking an ID without openAgent, proving that a machine or setup is genuine, and any real key or wallet.

## Decisions

### 1. Add a new kind of holder and leave the old one alone

| | Agent (today) | Lasting agent (new) |
| --- | --- | --- |
| Who it is | Its exact setup | The number its registry gave it |
| When the setup changes | It is a different agent | It is the same agent |
| What happens to its grants | They end at once | They end at once |
| What happens to its wallet | Its certified identity ends | It continues |

**Settled:** a new holder type, with the existing type unchanged.

**Also settled:**

- Call the new class `lasting_agent`. Names like this cannot change once other projects use them.
- Put its rules in a profile of its own, beside the agent profile. The core already says that profiles are siblings. Two active changes already edit the core rules, and this one does not need to. The profile only narrows the core. It never lets a key do more.
- Do not convert existing agent wallets. An owner who wants a lasting agent creates a new wallet for it.

The wallet proves who the agent is. It does not decide it. The core already forbids using a wallet identifier as a subject identifier, and the number always comes from the registry.

A wallet has to exist before its agent has a number, because the registry assigns the number only after the first tests. Until then the wallet carries the registry's request reference. The number is added once and never changes.

### 2. Keep the main key for one job

```mermaid
flowchart LR
    owner["Owner approves"] --> main["Main key<br/>off the agent's machine"]
    main -->|"Sign-out 7, 24 hours"| copy["Copy key<br/>on the agent's machine"]
    copy --> check["Answers checks"]
    copy --> tests["Signs test answers"]
    copy --> grants["Uses grants"]
```

**Settled:** the main key stays off the machine where the agent runs, and each running copy has a short-lived key. In openAgent's tests a copy key lasts 24 hours.

**Also settled:**

- The main key signs copy key authorizations and nothing else. It never answers a check, signs a test answer or uses a grant, not even for the first tests.
- For those first tests, the owner sends the first copy key's authorization with the request for an ID. The registry can then give openMFA the key that will sign the answers. openAgent has [agreed to this](https://github.com/opensoft/openAgent-spec/blob/74f303d31c1ee3f560592baf210a704d3ec05adb/openspec/changes/add-agent-id-registry/alignment.md).
- Hold it under the existing [`isolated_per_use_authorized`](https://github.com/opensoft/openWallet-code/blob/dc080049e2e87ec02704b7eb97403987ad049ffa/contracts/openxwallet/openxwallet-custody.registry.yaml) custody model. Each use needs an approval that the running agent cannot give itself, such as a separate custodian or an approval service. No new custody model is needed.
- Create each copy key on the machine that will use it. Its private half never leaves that machine or the signing service attached to it.

### 3. Let only the newest copy use grants

A copy key's authorization names the wallet, the key, the sign-out number, the start, the end and how the key is held. When a new main key proves itself, it also names the main key it replaces. The main key signs it.

| Situation | Answer a check | Use a grant |
| --- | --- | --- |
| Newest sign-out, key not expired | Yes | Yes, within the grant |
| Earlier sign-out, key not expired | The registry decides. It can pass level 1 and never level 2. | No |
| Copy key expired or retired | No | No |
| Main key replaced since the authorization | No | No |

**Settled:** when the owner checks a copy in, retire its key at once instead of waiting for it to expire.

**Settled:** limit a grant by how the copy key is held, never by how the main key is held. The core sets a wallet's upper limit from its first key. For a lasting agent that is the main key, which is well protected but never uses a grant. Without this rule, a grant could allow unsupervised action through a copy key sitting in an ordinary file.

Every copy key stays listed after it ends, so an old signature can still be traced. With daily sign-outs that adds a few hundred short entries a year.

### 4. Tie grants to one verified version

A version record lists the agent's exact setup, using the same parts and fingerprint as the existing agent profile. It also names the registry's baseline for that version.

1. The agent changes in any way. Its grants end at once, as they do today.
2. The wallet, the number and the ability to answer checks continue.
3. The owner sends the registry the new version's fingerprint. The registry accepts the version and returns a reference to its new baseline.
4. A named person approves new grants for that version. Nothing restores the old ones.

**Settled:** grants depend on the latest verified version. Steps 1 and 4 have the same effect as the ratified [drift rules](../add-composition-drift-cascade/specs/openxwallet-agent-profile/spec.md), including an exact model version and no automatic return of grants.

This matters for the next baseline too. An agent with no grants can still pass a check, so it can still be tested.

### 5. Replace a main key without losing the agent

**Settled:** a new key keeps the same name and number, and the old key stops working.

**Also settled:** replacing the main key also ends every copy key it authorized. The owner signs the agent out again under the new key. This interrupts the running copy, but it means a stolen main key leaves nothing usable behind.

The new main key has to prove itself, and a main key never answers a check. So it signs one copy key authorization, and the registry verifies that signature. The authorization has no effect until the registry accepts the key. This also works while the wallet is suspended, which is when a lost key usually needs replacing. The registry then issues a new ID that names the new main key.

The current wallet format cannot retire a wallet's first key on its own. The implementation feature must add a way to do that and keep the old key listed.

### 6. Check the service before signing

Passkeys already work this way. A browser tells the passkey which site it is really connected to, so a fake site cannot use the answer.

```mermaid
sequenceDiagram
    participant T as Other service
    participant D as Dishonest service
    participant A as Agent
    participant W as Agent's wallet
    A->>D: Connect
    D->>T: Pretend to be the agent
    T-->>D: Challenge naming the other service
    D-->>A: Pass the challenge along
    A->>W: Sign this. I am connected to the dishonest service.
    W-->>A: Refused, because the names differ
```

The result is the same if the challenge reaches the agent directly from openMFA. The wallet still sees that the two names differ.

**Settled:**

- The wallet receives the complete challenge and works out the fingerprint itself. It refuses a bare fingerprint.
- The program that holds the connection tells the wallet which service that is. The name never comes from the challenge, a message or the agent's own words, because all of those can be written by someone else.
- The wallet signs only for challenge issuers and registries that the owner has listed.
- A signature made for one purpose cannot be used for another. Checks, test answers, copy key authorizations and grants each have their own label inside the signature.

The proof that leaves the wallet keeps its ratified format, byte for byte. Only the decision to sign is new.

**How a service is named.** openAgent [names each service](https://github.com/opensoft/openAgent-spec/blob/74f303d31c1ee3f560592baf210a704d3ec05adb/openspec/changes/add-agent-id-registry/alignment.md) by the domain name that its connection proves. A service without a verified name cannot ask for a check yet. During a test run, or a check that the registry needs for itself, the registry is the service.

### 7. Hold the ID, and nothing more

The wallet stores the agent ID exactly as issued and checks that it matches the wallet's number and main key. Showing the ID proves nothing by itself, and holding it gives no permission.

**Settled:** when an agent's ID is suspended, its owner suspends the wallet too. The current wallet format already supports this. A suspended wallet signs nothing, apart from the one authorization that replaces a lost main key, and its grants cannot be used. Lifting the suspension brings back only what has not ended in the meantime.

An agent's wallet ends when the agent is retired or gets a new owner. A copy set up to live separately starts with a new wallet. No key or grant moves across. **Settled.**

## Risks / Trade-offs

| Risk | Response and what remains |
| --- | --- |
| The running agent's machine is taken over | The thief can use the copy key until it expires or is retired. The main key is elsewhere and only the newest copy can use grants. |
| A machine that is taken over lies about its connection | The wallet cannot detect this. A later setup check would help. |
| openMFA cannot tell whether a wallet really checked the service | True in the first version. The rule protects honest agents from dishonest services. It does not prove an agent honest. |
| The owner loses the main key | The owner replaces it through the registry, which keeps the name and number. Who may approve that is an open question. |
| openAgent suspends an ID and the owner has not suspended the wallet yet | New checks are refused at once, but grants still work until the owner acts. A service that relies on a grant should also ask for a level 2 check. |
| Automatic sign-outs weaken approval of the main key | The approval must come from a system that the running agent cannot reach. Owners who cannot provide that must approve by hand. |
| Two active changes add to the same list of holder classes | Both only add a value. Whichever lands second repeats the compatibility tests. |

## Migration Plan

1. Agree on the remaining shared formats with openAgent and openMFA.
2. Build the records and keys with synthetic agents, then the signer.
3. Join all three projects in isolation and run a synthetic agent from first test to retirement.
4. Seek separate approval before any real wallet, main key or agent.

**Rollback:** stop creating lasting agent wallets and retire their copy keys. Existing person, practitioner, organisation and agent wallets are unaffected. Records already written stay readable.

## Open Questions

- Does the approved mobile rule for [changing the accountable owner](../define-mobile-agent-management/specs/mobile-agent-management/spec.md) apply only inside one organization? It keeps the wallet and its key. This design reads it as one person taking over from another, which fits. A new owning organization needs a new wallet.
- Who may approve replacing a lost main key, and what proof must they give?
- How is a service named when it has no web address, such as one inside a private network?
- How often do copies need a fresh key in practice, and does that interrupt their work?
- Which new signed formats need the owner's exact ratification? The copy key authorization is read by other projects.
- How quickly must an owner suspend the wallet after openAgent suspends an ID, and can openAgent's notice do it automatically?
