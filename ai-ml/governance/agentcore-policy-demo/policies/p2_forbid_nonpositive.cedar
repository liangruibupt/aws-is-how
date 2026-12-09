// P2: forbid-wins - negative / zero amounts are denied even though the permit above matches
forbid (principal, action == AgentCore::Action::"RefundTarget___process_refund", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}")
when { context.input.amount <= 0 };
