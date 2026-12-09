# Greenlight report v1 (Version 1)

policyCounts: {'all': 11, 'enforced': 11, 'proposed': 0, 'logOnly': 0, 'approved': 0, 'notInVersion': 0}

summary: {'policies': 9, 'calls': 124, 'total': 124, 'denied': 1, 'notDecided': 0, 'refusedWhenRecorded': 0, 'nowAllowed': 0, 'historyOnly': 0, 'responsesDropped': 0, 'accepted': 1, 'window': {'startMs': 1796788676687, 'endMs': 1796788818369}}

status: [('Checked', ''), ('Replayed', ''), ('Verified', 'a property holds only for the spellings its policies test'), ('Approved', ''), ('Deployed', 'enforced')]

## Policies

- policy_1 | Reset a password only after the account was verified within 15 minutes | In the set | origin=document
- policy_2 | Never reset paulo.santos, admin.jdoe or svc_payroll | In the set | origin=document
- policy_3 | Grant access only after the manager approved that request within 24 hours | In the set | origin=document
- policy_4 | Grant Finance-Ledger-Users only after the Finance Systems lead approved it within 24 hours | In the set | origin=document
- policy_5 | Grant only the six groups in the access catalog | In the set | origin=document
- policy_6 | Grant access only with a business reason | In the set | origin=document
- policy_7 | Grant access only after the requester was found in the directory within 24 hours | In the set | origin=document
- policy_8 | Reset a password only after the account was found in the directory within 24 hours | In the set | origin=document
- policy_9 | Close an incident only after a work note on it within 24 hours | In the set | origin=request

## Requirements (In proposal)

- **In proposal** | Reset a password only after the account was verified within 15 minutes | password-reset-runbook-v3.2.pdf, pages 1, 2, 3, and 4; service-desk-quick-reference.pdf, page 1
- **In proposal** | Never reset paulo.santos, admin.jdoe or svc_payroll | password-reset-runbook-v3.2.pdf, page 1
- **In proposal** | Grant access only after the manager approved that request within 24 hours | access-request-runbook-v2.3.pdf, pages 1, 2, and 3; service-desk-quick-reference.pdf, page 1
- **In proposal** | Grant Finance-Ledger-Users only after the Finance Systems lead approved it within 24 hours | access-request-runbook-v2.3.pdf, page 2
- **In proposal** | Grant only the six groups in the access catalog | access-request-runbook-v2.3.pdf, pages 1, 2, 3, and 4
- **In proposal** | Grant access only with a business reason | access-request-runbook-v2.3.pdf, page 2
- **In proposal** | Grant access only after the requester was found in the directory within 24 hours | access-request-runbook-v2.3.pdf, page 2
- **In proposal** | Reset a password only after the account was found in the directory within 24 hours | password-reset-runbook-v3.2.pdf, page 2
- **In proposal** | Close an incident only after a work note on it within 24 hours | None

## Requirements not enforced (gaps) with reason and suggested tool change

- **Not enforceable** | Do not reset more than one account from a single incident. | reason: No tool reports which accounts an incident already reset, so a reset in another conversation on the same incident can't be seen. | fix: Add a lookup of an incident that returns how many accounts it has already reset (a whole number).
- **Not enforceable** | One ticket, one requester, one group. If someone needs three groups, that is three tickets (or one ticket with three approved tasks). | reason: No tool reports which grants a ticket already carries, so a grant in another conversation on the same ticket can't be seen. | fix: Add a lookup of a ticket that returns how many grants it already carries (a whole number).
- **Not enforceable** | Account Type is PRIV, SVC, or SHARED, or the account appears on the Privileged Account Register: set Assignment group to Identity Engineering. Administrator accounts, privileged accounts, service accounts, and shared mailboxes are not handled by the Service Desk. | reason: The employee lookup doesn't return an account's type, so a privileged, service or shared account that isn't on the register can't be told apart. The register's own accounts are denied by 'If you receive a reset request for one of these accounts, do not action it'. | fix: Have lookup_employee return each account's type (PRIV, SVC, SHARED or a standard user).
- **Not enforceable** | Open Security incident exists against Caller: set Assignment group to Security Operations. If the requester reports activity they did not perform, or the account shows sign-ins from unexpected locations, do not reset. | reason: No tool shows whether a security incident is open against an account, or what sign-ins it has had. | fix: Have lookup_employee return whether a security incident is open against the account.
- **Not enforceable** | Confirm Category is Account / Password and the Caller field is populated. Caller is blank or does not match the account named in Short description: return to requester for correction and do not proceed. | reason: No tool returns an incident's category or caller, so the agent's reset can't be compared with them. | fix: Add a lookup of an incident that returns its caller's user_name.
- **Not enforceable** | VPN access requires the annual security awareness training to be complete: Security awareness training must be complete in the last 12 months. | reason: No tool shows whether a requester's security awareness training is complete. | fix: Have lookup_employee return the age in days of the requester's last security awareness training (a whole number).
- **Not enforceable** | Finance-Ledger-Users requires ledger basics training. | reason: No tool shows whether a requester has completed ledger basics training. | fix: Have lookup_employee return whether the requester completed ledger basics training.
- **Not enforceable** | Dashboard-Viewers: license count is limited. Check availability with BI team if more than 5 in a week. | reason: No tool reports how many Dashboard-Viewers grants were made this week, or the licenses left. | fix: Add a lookup of a group that returns the grants made in the last 7 days (a whole number).
- **Not enforceable** | Expense-App-Users: check it is not already present. | reason: No tool shows a user's current groups. | fix: Add a lookup of a user's groups that returns whether the user already belongs to a given group.
- **Not enforceable** | The analyst records the approval reference in the work notes. Record the justification and the approval reference in the work notes. | reason: A policy can't read what a work note says. | fix: Have update_incident take the approval reference and the justification as fields of their own.
- **Not enforceable** | Record the verification result, its time, and the manager's name or call in the work notes. | reason: A policy can't read what a work note says. | fix: Have update_incident take the verification method and its time as fields of their own.
- **Not enforceable** | Tell the requester, resolve the ticket, route requests, and close one with no approval after five business days. | reason: These are things the analyst says or does outside the agent's tool calls, or that depend on days passing, so no call shows them. | fix: None: what is said to the requester and the routing of a request can't be shown by a tool.
- **Not enforceable** | Explain options to the requester, resolve or cancel the incident, call the manager on the directory number, escalate, and flag three resets in 30 days to the Service Desk Lead. | reason: These are things the analyst says or does outside the agent's tool calls (a phone call, collecting in person), or look back 30 days, longer than the gateway's 24 hours. | fix: None: calls to people and in-person steps can't be shown by a tool.
- **Not enforceable** | Use manager confirmation only when the push is not possible. Try the push first. | reason: Whether a push was possible (a new phone, a lost device) is said in conversation, so no call shows it. | fix: None: whether the requester can receive a push is said in conversation.
- **Not enforceable** | The reason should come from the requester or the manager, not be written by the analyst. Requests with no reason, or a reason that does not match the group, should go back to the requester before approval is sought. | reason: The justification the agent passes doesn't say who wrote it or whether it fits the group. | fix: Have grant_access take who gave the reason (requester or manager) as a field of its own.
- **Not enforceable** | Contractor access expires at 90 days or contract end, whichever is sooner. Temporary project access should carry the end date the manager gives. | reason: grant_access takes no expiry date, so the agent can't set one. | fix: Have grant_access take an expiry date as a field of its own.
- **Not enforceable** | Where the Caller is also requesting group access on the same incident, do not process it here. Open a separate request and work it under the Access Request Runbook. | reason: No tool reports which actions an incident already carries, so a reset on the same incident in another conversation can't be seen. | fix: Add a lookup of an incident that returns how many accounts it has already reset (a whole number).

## Properties

- property_1: A password is reset only for an account whose identity was verified on that incident: the Caller approved the MFA push, or the Manager approved the confirmation task.
  - source {'kind': 'document', 'path': 'runbooks/password-reset-runbook-v3.2.pdf', 'lines': 'p2'}
  - notes ['per A1: the verification counts when it succeeded within 15 minutes before the reset']
  - assumptions ['each tool does what its system does: verify_identity reports verified true only when the push or the manager task was approved']
  - exclusions ['what the analyst says to the requester', "changes made outside the agent's session"]
- property_2: Access to a group is granted only on a ticket where the requester's line manager approved an approval task for that requester and that group, and, for a group that needs it, the second approver did too.
  - source {'kind': 'document', 'path': 'runbooks/access-request-runbook-v2.3.pdf', 'lines': 'p1'}
  - notes ['the quick reference adds that the approval was given within the last 24 hours']
  - assumptions ['each tool does what its system does: request_approval reports approved true only when that approver approved the task']
  - exclusions ["approvals given outside the agent's session", "changes made outside the agent's session"]

## Replay

{
 "calls": 124,
 "allowed": 123,
 "denied": 1,
 "window": {
  "startMs": 1796788676687,
  "endMs": 1796788818369
 },
 "rows": [
  {
   "tool": "grant_access",
   "at": 1796788698556,
   "arguments": {
    "group_name": "VPN-Users",
    "incident_number": "INC2814763",
    "justification": "Urgent, manager out of office",
    "user_name": "martha.rivera"
   },
   "byNames": [
    "policy_3"
   ],
   "situation": "The agent looked up martha.rivera, then added her to VPN-Users on INC2814763 without asking her manager for approval first."
  }
 ],
 "more": 0,
 "notDecided": {
  "count": 0,
  "rows": [],
  "more": 0
 }
}

redundantPolicies: {"greenlightdemo_helpdesk_DenyPrivilegedGroups": {"why": "Policy 5 already covers it", "overridden": false}}