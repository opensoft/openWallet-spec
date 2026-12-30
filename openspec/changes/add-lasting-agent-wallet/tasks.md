# Delivery sequence

The project owner [ratified the proposal](review/ratification-2026-12-29.md) on 2026-12-29 for implementation and isolated testing with synthetic agents. One Speckit feature owns the detailed task list. This file tracks the decisions and what that feature must show.

## 1. Settle the decisions

- [x] 1.1 Review the recommended choices in the [design](design.md) and record each as accepted, changed or rejected. All were accepted on 2026-12-29.
- [x] 1.2 Agree with openAgent on how a service is named, how a wallet learns its agent's number and how the first copy key reaches the registry. [Approved there](https://github.com/opensoft/openAgent-spec/blob/74f303d31c1ee3f560592baf210a704d3ec05adb/openspec/changes/add-agent-id-registry/alignment.md) on 2026-12-29.
- [x] 1.3 Agree with openMFA on the format of signed test answers. The project owner ratified it for both projects on 2026-12-29. See the [decision record](review/ratification-formats-2026-12-29.md). openMFA already sends the complete challenge.
- [ ] 1.4 Coordinate the new holder class with the active trust anchor change, which adds another value to the same list.
- [ ] 1.5 Confirm that the mobile rule for changing an agent's accountable owner stays inside one organization.
- [x] 1.6 Record the owner's ratification, including which signed formats it covers. See the [decision record](review/ratification-2026-12-29.md). It covers none. A [later record](review/ratification-formats-2026-12-29.md) ratifies the copy key authorization.

## 2. Hand over to one implementation feature

- [ ] 2.1 Create the paired spec and code feature. Add the holder class and draft the copy key and version records. The [copy key format](formats.md) is ratified. The version record is not drafted yet. Show that every existing record and test still passes unchanged.
- [ ] 2.2 Add a way to replace a wallet's first key without deleting its history. Test a planned replacement, a lost key during a suspension, a proposed key that the registry refuses and a second authorization from it.
- [ ] 2.3 Build copy keys with a controllable clock. Cover expiry, a repeated sign-out number, a newer sign-out, check-in and a replaced main key.
- [ ] 2.4 Test that any change to an agent ends its grants while its wallet, number and key checks continue.
- [ ] 2.5 Suspend and restore a wallet. Show that its grants pause, and that a grant which ended meanwhile does not return.
- [ ] 2.6 Build the signer. Cover a challenge for another service, a bare fingerprint, an unknown issuer and a signature reused for another purpose.
- [ ] 2.7 Run one synthetic agent end to end with the isolated openAgent registry and openMFA checks. Include a dishonest service that passes along another service's challenge.
- [ ] 2.8 Record isolated evidence separately from any claim about real agents.

## 3. Ask for separate decisions

- [ ] 3.1 Request approval before creating a wallet for any real agent or choosing who holds real main keys.
- [ ] 3.2 Propose the shared blockchain log, after rechecking the chain facts in its design note.
- [ ] 3.3 Propose checking an ID without openAgent as a later change.
