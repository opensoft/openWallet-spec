# Delivery decision record

**Blank template · Design and specification only · No delivery selected**

[Handoff guide](../mobile-delivery-handoff.md) · [Scope rows](scope.csv) · [Approved evidence rules](../mobile-delivery-readiness.md#future-delivery-record) · [Work order](../mobile-delivery-planning/work-order.csv)

Copy this record only for a later authorized review. Keep the template unchanged. Use one copy per feature, client build and scope decision. Include the product and feature number on every reference. Leave unknown fields explicit. Do not attach working credentials, identity documents, vault contents, personal data or live service responses.

## Candidate

| Question | Value to complete |
| --- | --- |
| Who owns the decision and when? | Unassigned · no decision date or review reference |
| What is proposed? | Product, feature, stories and outcome IDs pending |
| Which client? | Platform, build, locale, accessibility settings and provider capabilities pending |
| What code would be compared? | Assembly and gitlinks, both pins and tree digests, specification revision, code revision and local differences pending |
| What changed since baseline? | Recheck [approved reference](../mobile-delivery-baseline.md#reference-revisions), feature ID, other branches, prior file edits and unresolved differences |
| What belongs in scope? | No rows selected. List source tiers and preview IDs, cases, required task IDs and exclusions with reasons |
| What will receive the return? | Destination product, owner, route and tier, compatible versions and unresolved integrations pending |

## Scope and entry

Copy one line for each applicable decision. Include excluded rows and the effect of each exclusion on the intended outcome. Keep original row IDs intact. For a change in client, audience, authority or revision, preserve the earlier record and review the affected work again.

| Row ID or task | Proposed inclusion or exclusion | Reason and remaining obligation | Responsible reviewer | Disposition and dated evidence |
| --- | --- | --- | --- | --- |
| Unselected | Undecided | Pending comparison | Unassigned | Open |

| Review | Reference and evidence to request | Current disposition |
| --- | --- | --- |
| Source obligations | [OpenSpec item](../mobile-delivery-readiness/open-reviews.csv), timing, scope and required proof for each item | Open |
| Product | Selected design, service boundaries, eligibility, supported clients and exclusions | No decision |
| Security | Actual authority, privacy, interruption and late or repeated result handling | No decision |
| Previous edits | Path, last task and accepted revision, first receiving task and reconciliation | Unchecked |
| Joint behavior | Producer example and revision, entry case, receiving example and revision, independent result for each return | Unconfirmed |
| Final checks | Setup, foundation, rule, view, flow and feature close tasks with exact planned selectors, any build and physical evidence | Deferred |

## Observation

Repeat for each selected row and separate attempt. One case may have several routes. Record which route was observed and what remains unobserved. Keep any redacted evidence in its authorized location and use a reference here.

| Field | Future observation |
| --- | --- |
| Context | Row ID, fictional operation alias, starting permissions, role, selected object revision, service and policy versions |
| Action | Exact selection, caller, confirmation boundary and expected visible outcome from the adopted criterion |
| Client result | Actual screen, status text, focus after return, announcement and accessible action |
| Service result | Commit, refusal or uncertainty, effective time, effect count and safe receipt reference |
| Interruption | When access or contact changed, original operation checked, what survived, what was cleared, what must not be repeated |
| Evidence | Task IDs, revision, selector, build or device reference, date, reviewer, redacted result and outstanding follow-up |
| Result | Deferred. When assessed, use pass, fail, blocked, skipped or unknown with a reason |

Use **blocked** when a prerequisite prevents a check, **skipped** for a deliberate omission and **unknown** for an indeterminate outcome. Neither missing evidence nor a simulated success can settle a real operation. On interruption, identify the original service and decision before any retry. If unavailable, preserve uncertainty and name the next permitted status check. Reconcile each downstream effect separately.

## Decision boundaries

| Decision | Authority and scope | State |
| --- | --- | --- |
| Entry to implementation | Separate named decision, revision, client, tasks and limits required | On hold |
| Product and integration testing | Environment, compatible services, permitted fixtures and data restrictions required | On hold |
| Physical acceptance | Device, build, signer where applicable and authorized operator required | On hold |
| Pilot | Explicit cohort and activation decision required | Closed |
| Publication and release | Separate release evidence and authorization required | On hold |

No mark on this form changes an upstream task, moves a pin or activates a client. Preserve the QA vault and draft store listing.
