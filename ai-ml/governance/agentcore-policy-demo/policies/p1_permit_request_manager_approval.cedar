// P1: one plain permit per read-only tool (default-deny otherwise)
permit (principal, action == AgentCore::Action::"RefundTarget___request_manager_approval", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}");
