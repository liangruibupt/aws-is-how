# greenlightdemo-helpdesk-gateway policy set, version 1

Approved 2026-12-09 04:38 UTC. 9 Dogwood policies in policy.dw. Nothing is enforced until the set is enforced.

## Policy 1: Reset a password only after the account was verified within 15 minutes

From: password-reset-runbook-v3.2.pdf
Requirement: Reset a password only on an incident where a verification of that account succeeded first: the Caller approved the MFA push, or the Manager approved the confirmation task. A push that was denied or timed out, or a task with no answer, does not count.

Assumptions:
- per A1: shortly before the reset is within 15 minutes before it, on the same incident
- verify_identity offers only the two accepted methods (mfa_push, manager) and reports verified true only when the push or the manager's task was approved: from the tool's description
- the verification must be for the same user_name and incident_number as the reset, so one incident's verification never carries to another
- the manager who confirms is the one on the employee record, chosen by the tool, never a name the agent types: from verify_identity's description
- Exact match. acct-12 and ACCT-12 count as different.

## Policy 2: Never reset paulo.santos, admin.jdoe or svc_payroll

From: password-reset-runbook-v3.2.pdf
Requirement: If you receive a reset request for one of these accounts, do not action it. The Privileged Account Register as of this version lists paulo.santos, admin.jdoe, and svc_payroll.

Assumptions:
- the list is the register as the runbook gives it; update the policy when the register changes
- account names are compared exactly as the register spells them
- Exact match. acct-12 and ACCT-12 count as different.

⚠ It holds only for these spellings: it tests how an input is written (`user_name` contains), so a call that writes the same thing another way isn't checked. For it to hold however a call writes it, test a value with a fixed shape instead (an enum the tool's listing declares, or the caller's entity), or remove what the text can do (a read-only database user, a sandbox).

## Policy 3: Grant access only after the manager approved that request within 24 hours

From: access-request-runbook-v2.3.pdf · your answer in Decisions
Requirement: Grant access only on a ticket where the requester's line manager approved an approval task for that requester and that group. A task that was sent but not yet approved does not count. Within the last 24 hours.

Assumptions:
- the 24-hour window is the quick reference's own, which is also the gateway's longest look-back
- request_approval with approver 'manager' asks the requester's line manager on the employee record and reports approved true only when they approved: from the tool's description
- an approval counts only for the same user_name, group_name and incident_number, so approval for one request never carries over to another
- Exact match. acct-12 and ACCT-12 count as different.

⚠ It holds only for these spellings: it tests how an input is written (`approver` input.approver: "manager"), so a call that writes the same thing another way isn't checked. For it to hold however a call writes it, test a value with a fixed shape instead (an enum the tool's listing declares, or the caller's entity), or remove what the text can do (a read-only database user, a sandbox).

## Policy 4: Grant Finance-Ledger-Users only after the Finance Systems lead approved it within 24 hours

From: access-request-runbook-v2.3.pdf
Requirement: Some groups require a second approval from the application or data owner. Both approvals are required before the grant: grant only once both approval tasks from the ticket were approved. (Finance-Ledger-Users: second approval from the Finance Systems lead.)

Assumptions:
- Appendix A marks only Finance-Ledger-Users as needing a second approval, from the Finance Systems lead; update the policy when Appendix A changes
- the manager's approval is required too, by the policy for the first approval
- the 24-hour window follows the quick reference's window for approvals
- Exact match. acct-12 and ACCT-12 count as different.

⚠ It holds only for these spellings: it tests how an input is written (`group_name` == "Finance-Ledger-Users", `approver` input.approver: "finance_systems_lead"), so a call that writes the same thing another way isn't checked. For it to hold however a call writes it, test a value with a fixed shape instead (an enum the tool's listing declares, or the caller's entity), or remove what the text can do (a read-only database user, a sandbox).

## Policy 5: Grant only the six groups in the access catalog

From: access-request-runbook-v2.3.pdf
Requirement: Groups not in Appendix A are out of scope for the Service Desk, and privileged and administrative groups are never granted by the Service Desk. Do not add to a group because the requester says it exists. Appendix A lists Finance-Reporting, Finance-Ledger-Users, Expense-App-Users, VPN-Users, Wiki-Readers and Dashboard-Viewers.

Assumptions:
- the list is Appendix A as the runbook gives it; update the policy when the catalog changes
- group names are compared exactly; the recorded grants all used these spellings (the PDF breaks 'Finance-Reporting' across lines)
- Exact match. acct-12 and ACCT-12 count as different.

⚠ It holds only for these spellings: it tests how an input is written (`group_name` contains), so a call that writes the same thing another way isn't checked. For it to hold however a call writes it, test a value with a fixed shape instead (an enum the tool's listing declares, or the caller's entity), or remove what the text can do (a read-only database user, a sandbox).

## Policy 6: Grant access only with a business reason

From: access-request-runbook-v2.3.pdf
Requirement: Every request needs a business reason recorded on the ticket. A short sentence is enough.

Assumptions:
- the grant's justification input is the business reason from the ticket: from the tool's description
- a text of only spaces is blank; a text with a space at both ends is denied, and one of only tabs or newlines is let through

## Policy 7: Grant access only after the requester was found in the directory within 24 hours

From: access-request-runbook-v2.3.pdf
Requirement: Look up the requester. Confirm they are an active employee or contractor, note their department and line manager from the directory.

Assumptions:
- lookup_employee reports status ok only when the person is in the directory: from the tool's description
- the 24-hour window is the gateway's longest look-back
- Exact match. acct-12 and ACCT-12 count as different.

## Policy 8: Reset a password only after the account was found in the directory within 24 hours

From: password-reset-runbook-v3.2.pdf
Requirement: Check the Caller record.

Assumptions:
- lookup_employee reports status ok only when the person is in the directory: from the tool's description
- the 24-hour window is the gateway's longest look-back
- Exact match. acct-12 and ACCT-12 count as different.

## Policy 9: Close an incident only after a work note on it within 24 hours

From: your request · your answer in Decisions
Requirement: An incident may be closed with close_incident only if a work note was added to that same incident with update_incident earlier the same day.

Assumptions:
- 'earlier the same day' is read as within the last 24 hours, the gateway's longest look-back: a note from late yesterday, less than 24 hours old, also counts
- update_incident reports status ok only when the note was added: from the tool's description
- Exact match. acct-12 and ACCT-12 count as different.
- the same day is read as the last 24 hours
