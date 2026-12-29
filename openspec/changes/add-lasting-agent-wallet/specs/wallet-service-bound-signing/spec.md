## Purpose

Define what a lasting agent's wallet checks before it signs, so that a dishonest service cannot use an agent's answer somewhere else.

## ADDED Requirements

### Requirement: The wallet reads the complete challenge

Before a copy key signs an answer to a challenge, the wallet SHALL receive the complete challenge, check its format and calculate its digest itself. It SHALL refuse a digest supplied without the challenge. It SHALL refuse a challenge that has expired or that names a different agent. A challenge names the agent by its full number, or by the registry's request reference until the agent has a number.

#### Scenario: Only a digest is supplied

- **WHEN** a caller asks the wallet to sign a digest and does not supply the challenge
- **THEN** the wallet refuses

#### Scenario: A new agent has no number yet

- **WHEN** a test run's challenge names the request reference that the wallet carries
- **THEN** the wallet accepts it as naming this agent
- **AND** it refuses that reference once the number is recorded

#### Scenario: The challenge and digest differ

- **WHEN** a caller supplies a challenge together with a digest that does not match it
- **THEN** the wallet refuses

### Requirement: The service must match the connection

The wallet SHALL sign only when the service named in the challenge is the service the agent is connected to. The program that holds the connection SHALL supply that service's verified name. During a test run, or a check that the registry needs for itself, the service SHALL be the registry. The wallet SHALL NOT take the name from the challenge, from a message or from the agent's own output. If no verified name is available, the wallet SHALL refuse.

#### Scenario: A challenge is passed along

- **WHEN** an agent connected to `example-labs` receives a challenge that names `example-works`
- **THEN** the wallet refuses to sign

#### Scenario: A message claims to be another service

- **WHEN** a message tells the agent to treat the connection as `example-works` and the verified connection is to `example-labs`
- **THEN** the wallet uses `example-labs` and refuses a challenge for `example-works`

#### Scenario: The connection cannot be verified

- **WHEN** the program cannot establish which service it is connected to
- **THEN** the wallet refuses to sign

### Requirement: Known issuers and registries only

The wallet SHALL sign only for challenge issuers and registries that the agent's owner has listed. It SHALL trust none by default. Text inside a challenge or message SHALL NOT add one.

#### Scenario: An unknown issuer sends a challenge

- **WHEN** a challenge names an issuer or registry that the owner has not listed
- **THEN** the wallet refuses, even if the service name matches

### Requirement: One purpose for each signature

Answers to checks, test answers, copy key authorizations and uses of a grant SHALL each carry their own purpose inside the signed data. A signature made for one purpose SHALL NOT be accepted for another. The wallet SHALL refuse to sign data whose purpose it does not recognize.

#### Scenario: A test answer is offered as a check

- **WHEN** a signature made for a test answer is presented as the answer to a service's challenge
- **THEN** verification refuses it

#### Scenario: Unknown data is offered for signing

- **WHEN** a caller asks the wallet to sign data with no recognized purpose
- **THEN** the wallet refuses

### Requirement: The ratified proof stays unchanged

The proof that leaves the wallet SHALL keep the exact fields, bytes and meaning of the ratified challenge proof. These checks SHALL happen before signing. A proof SHALL NOT claim that they took place.

#### Scenario: A verifier reads the proof

- **WHEN** a verifier that knows only the ratified profile receives a proof from a lasting agent's copy key
- **THEN** it verifies the proof exactly as before
- **AND** the proof carries no new claim about the service check

### Requirement: Private signing record

The wallet SHALL record each signature and each refusal with the time, key, service, purpose and reason. The record SHALL be readable only by the owner and those the owner allows. It SHALL contain no private key, test question or test answer.

#### Scenario: An owner investigates a refusal

- **WHEN** the wallet refused a challenge because the service did not match
- **THEN** the owner can see both service names, the time and the reason
