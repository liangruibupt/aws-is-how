// P2: refunds below 500 are allowed
permit (principal, action == AgentCore::Action::"RefundTarget___process_refund", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}")
when { context.input.amount < 500 };
