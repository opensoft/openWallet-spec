## 1. Define the provider and contract

- [ ] 1.1 Review the holder-control threat model and record the supported platform provider interfaces, key boundaries, and recovery assumptions.
- [ ] 1.2 Specify the versioned reference, request contexts, compatibility rules, and bounded statuses. Validate them against cross-account and origin fixtures.
- [ ] 1.3 Add provider-neutral conformance fixtures and document the assembly release path. Verify a consumer can validate the published contract offline.

## 2. Qualify device-bound custody

- [ ] 2.1 Implement device-bound WebAuthn registration and assertion in the first supported native integration. Verify a test site accepts both. The [local reference](design.md#local-es256-reference) covers the synthetic ceremony and wallet storage profile.
- [ ] 2.2 Test relying-party, origin, challenge, account, tenant, and user verification enforcement. Verify that delegation keys, workload grants, and generic signing cannot invoke passkey signing.
- [ ] 2.3 Implement credential inventory, selection, removal, and relying-party deregistration guidance. Test that a removed wallet credential cannot sign through its former entry. See [W05 local retirement evidence](design.md#local-passkey-retirement-and-replacement).
- [ ] 2.4 Test device-loss recovery through an independent enrollment and verify the behavior for a nontransferable passkey.

## 3. Qualify sync, sharing, and transfer

- [ ] 3.1 Implement end-to-end encrypted sync and holder-controlled recovery for eligible keys. Verify that the storage-side account sees encrypted material and authorized devices can recover it. The [enrolled-device reference](design.md#enrolled-device-sync-reference) covers approved paired custody and second-device assertion.
- [ ] 3.2 Implement approved sharing and provider-to-provider transfer. Verify authorized and denied recipients, user confirmation, and handling of ineligible keys. See the [approved exchange reference](design.md#approved-exchange-and-recovery-reference) for the local profile.
- [ ] 3.3 Test partial transfers and retries, device loss, and device or recipient removal against the supported platform matrix. The [local reference](design.md#approved-exchange-and-recovery-reference) covers identical retry, refusal after removal, and source loss.

## 4. Verify integration and release

- [ ] 4.1 Test a linked openPass login item against the released contract for registration and sign-in. Verify that client and agent surfaces reject private-key material and unauthorized requests.
- [ ] 4.2 Verify wallet disconnection and unsupported versions leave standalone openPass vault actions available.
- [ ] 4.3 Record platform-specific conformance evidence and parity gaps through the openWallet assembly release workflow.
