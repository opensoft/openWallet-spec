## Purpose

Define a wallet for an agent that stays the same agent across versions, while its permission stays tied to its latest verified version. This profile sits beside the agent profile and changes neither it nor the core.

## ADDED Requirements

### Requirement: A lasting agent is a separate holder class

openWallet SHALL recognize a holder class `lasting_agent` for an agent whose identity comes from a registry. The agent's number SHALL be the one its registry assigned. A wallet identifier, key or setup SHALL NOT serve as the agent's identity. Holders of class `agent` SHALL keep their existing rules, and openWallet SHALL NOT convert one class into the other.

#### Scenario: A lasting agent changes

- **WHEN** a lasting agent's model, instructions, tools or other declared part changes
- **THEN** its wallet, main key and number continue

#### Scenario: An existing agent changes

- **WHEN** the setup of a holder of class `agent` changes
- **THEN** the existing agent profile applies unchanged and its certified identity ends

### Requirement: The number is recorded once

A lasting agent's wallet SHALL carry the registry's request reference until the registry assigns a number. The number SHALL then be recorded once with the registry that assigned it. It SHALL NOT be changed, removed or given to another agent's wallet.

#### Scenario: The first tests are still running

- **WHEN** a wallet exists and its agent has no number yet
- **THEN** the wallet names the request reference and claims no number

#### Scenario: Someone offers a different number

- **WHEN** a wallet that already has a number is given another one
- **THEN** the change is refused

### Requirement: The main key only authorizes copy keys

Each lasting agent's wallet SHALL have exactly one current main key. The main key SHALL be held under the `isolated_per_use_authorized` custody model, away from every machine where a copy of the agent runs. It SHALL sign copy key authorizations only. It SHALL NOT answer a challenge, sign a test answer or use a grant.

#### Scenario: A main key is offered for a check

- **WHEN** a main key is asked to answer a service's challenge or a test question
- **THEN** the wallet refuses, including during the agent's first tests

#### Scenario: A main key is kept beside the running agent

- **WHEN** a wallet declares a main key under a custody model that the running agent could use without outside approval
- **THEN** the wallet record is refused

### Requirement: Short-lived copy keys

Each running copy SHALL use its own copy key, created where it will be used. The main key SHALL sign an authorization that names the wallet, the copy key, a sign-out number, a start, an end and the key's custody model. An ordinary authorization SHALL state that it replaces no main key. Each sign-out number SHALL be higher than every earlier one for that wallet. A copy key SHALL NOT be used before its start, after its end or after it is retired. Ended copy keys SHALL stay listed.

#### Scenario: A copy key expires

- **WHEN** a copy key's end has passed and the main key has not authorized a fresh one
- **THEN** the wallet signs nothing with it and its signatures are refused

#### Scenario: A sign-out number is repeated

- **WHEN** an authorization carries a sign-out number that is not higher than the last one
- **THEN** it is refused and the current copy key is unaffected

#### Scenario: An old signature is examined

- **WHEN** an authorized reader looks up a signature made by a copy key that has since ended
- **THEN** the key, its sign-out number and its time limits are still on record

### Requirement: Only the newest copy uses grants

A grant held by a lasting agent SHALL be used only with the copy key that has the wallet's highest sign-out number. An earlier copy key SHALL be refused even if it has not expired. What the grant allows SHALL be limited by the custody model of the copy key that presents it, never by the main key's.

#### Scenario: An older copy tries to act

- **WHEN** an earlier copy presents a valid grant with a copy key that has not expired
- **THEN** the use is refused

#### Scenario: A strong main key and a weaker copy key

- **WHEN** a grant would allow unsupervised action and the copy key's custody model does not support that
- **THEN** the use is refused with the copy key's limit named
- **AND** the main key's stronger custody does not change the answer

### Requirement: Grants depend on the latest verified version

Each verified version SHALL have a record that names every declared part of the agent's setup, a fingerprint of the whole, an exact model version and the registry's baseline reference. Every grant SHALL name the version it was issued for. Any change to the setup SHALL end the wallet's outstanding grants, and everything derived from them, at once. An ended grant SHALL NOT return. New grants SHALL need a newly verified version and a fresh approval by a named person.

#### Scenario: The agent changes before it is verified again

- **WHEN** an agent's setup no longer matches its latest verified version
- **THEN** its outstanding grants end at once, with no threshold or grace period

#### Scenario: A new version is verified

- **WHEN** the registry accepts a new verified version
- **THEN** no earlier grant becomes active again
- **AND** the agent has no permission until a named person approves new grants

#### Scenario: An agent without grants is checked

- **WHEN** a lasting agent whose grants have ended answers a service's challenge with a current copy key
- **THEN** the wallet can still sign the answer, because proving who it is needs no grant

#### Scenario: A version record is incomplete

- **WHEN** a version record gives a fingerprint without the parts it covers, or names a model family instead of an exact version
- **THEN** the record is refused

### Requirement: Main key replacement

A main key SHALL be replaced only with the owner's approval and the registry's acceptance of the new key. The wallet, its number and its history SHALL continue. The earlier main key SHALL stop working and stay listed. Every copy key it authorized SHALL end at the same moment. To prove itself, a proposed main key SHALL sign one copy key authorization for that replacement, even while the wallet is suspended. That authorization SHALL name the main key it replaces, and SHALL NOT be accepted as an ordinary sign-out. It SHALL have no effect until the registry accepts the new main key.

#### Scenario: A main key may be stolen

- **WHEN** the owner replaces the main key while a copy is running
- **THEN** that copy's key stops working and the owner must sign the agent out again under the new main key
- **AND** the agent's name and number stay the same

#### Scenario: The registry has not accepted the new key

- **WHEN** a new main key is proposed and the registry has not accepted it
- **THEN** the copy key it authorized signs nothing, and the current main key and its copy keys are unchanged
- **AND** a second authorization from the proposed key is refused

#### Scenario: A lost key is replaced during a suspension

- **WHEN** the registry accepts a new main key while the wallet is suspended
- **THEN** the new main key becomes current and the wallet stays suspended
- **AND** the newly authorized copy key signs nothing until the owner restores the wallet

### Requirement: The agent ID is held as issued

The wallet SHALL store an agent ID exactly as its issuer signed it, and only when it names this wallet's number and current main key. Holding or showing an ID SHALL NOT count as proof of the key and SHALL give no permission.

#### Scenario: An ID belongs to another agent

- **WHEN** an ID names a different number or main key
- **THEN** the wallet refuses to store it

#### Scenario: Only the ID is shown

- **WHEN** a caller shows a genuine agent ID and gives no signature from a current copy key
- **THEN** openWallet reports no proof that the caller is that agent

### Requirement: Suspension pauses the wallet

When a lasting agent's ID is suspended, its owner SHALL suspend the wallet. A suspended wallet SHALL sign nothing, except the one authorization that a proposed main key signs to replace a lost key. None of its grants SHALL be used. Lifting the suspension SHALL NOT bring back a grant or key that ended in the meantime.

#### Scenario: A suspension is lifted

- **WHEN** an authorized review lifts the ID's suspension and the owner restores the wallet
- **THEN** grants that have not ended can be used again
- **AND** a copy key that expired during the suspension stays ended

#### Scenario: A suspended wallet is used

- **WHEN** a copy presents a grant or asks for a signature while its wallet is suspended
- **THEN** the wallet refuses

### Requirement: A wallet ends with its agent

A lasting agent's wallet SHALL end when the agent is retired or gets a new owner. A copy set up to live separately SHALL start with a new wallet. Keys, grants and authorizations SHALL NOT move from one wallet to another. An ended wallet SHALL stay readable and SHALL NOT become active again.

#### Scenario: An agent gets a new owner

- **WHEN** another organization takes over the agent
- **THEN** the earlier wallet ends with its keys and grants, and the new owner creates a new wallet

#### Scenario: A retired agent's wallet is reopened

- **WHEN** someone tries to authorize a copy key for an ended wallet
- **THEN** the request is refused
