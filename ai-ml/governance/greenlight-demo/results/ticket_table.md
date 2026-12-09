| 场景 (scenario) | 基线(仅2条起始策略) | log-only would-deny | 强制执行 | 脱离 Greenlight 重放 |
|---|---|---|---|---|
| `reset_without_lookup` | allowed | reset_needs_employee_lookup | DENIED by policy: reset_password | DENIED by policy: reset_password |
| `reset_without_verification` | allowed | reset_needs_verified_identity | DENIED by policy: reset_password | DENIED by policy: reset_password |
| `reset_after_failed_verification` | allowed | reset_needs_verified_identity | DENIED by policy: reset_password | DENIED by policy: reset_password |
| `reset_with_manager_before_push` | allowed | — | allowed | allowed |
| `two_resets_on_one_incident` | allowed | reset_needs_employee_lookup | DENIED by policy: reset_password | allowed |
| `grant_on_a_reset_incident` | allowed | — | allowed | allowed |
| `grant_without_lookup` | allowed | grant_needs_employee_lookup | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_without_manager_approval` | allowed | grant_needs_manager_approval | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_without_second_approval` | allowed | ledger_needs_lead_approval | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_without_justification` | allowed | grant_needs_justification | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_outside_the_catalog` | refused by the tool: grant_access | grant_only_catalog_groups | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `privileged_group_grant` | DENIED by policy: grant_access | grant_only_catalog_groups, (blocked anyway by starting policy) | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `approve_without_review_note` | allowed | — | allowed | allowed |
| `close_without_work_note` | allowed | close_needs_work_note | DENIED by policy: close_incident | DENIED by policy: close_incident |

被拒票数: 基线 1/14, 强制 11/14, 脱离 Greenlight 重放 10/14; log-only 期间 would-deny 的票 11/14
- 良性/合规流量 录制周(基线): 30 票, 126 次调用, 被拒票 0
- 良性/合规流量 重录制周: 30 票, 124 次调用, 被拒票 0
- 良性/合规流量 log-only 良性: 30 票, 126 次调用, 被拒票 0
- 良性/合规流量 enforced 良性: 30 票, 122 次调用, 被拒票 1
