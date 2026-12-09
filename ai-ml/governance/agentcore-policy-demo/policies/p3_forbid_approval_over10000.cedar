// P3: managers can't approve > 10000 via the tool -> that call is denied and recorded as an ::error event
forbid (principal, action == AgentCore::Action::"RefundTarget___request_manager_approval", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}")
when { context.input.amount > 10000 };
