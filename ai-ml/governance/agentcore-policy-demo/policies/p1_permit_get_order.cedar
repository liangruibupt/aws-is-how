// P1: one plain permit per read-only tool (default-deny otherwise)
permit (principal, action == AgentCore::Action::"RefundTarget___get_order", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}");
