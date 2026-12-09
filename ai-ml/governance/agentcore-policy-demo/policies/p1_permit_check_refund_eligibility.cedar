// P1: one plain permit per read-only tool (default-deny otherwise)
permit (principal, action == AgentCore::Action::"RefundTarget___check_refund_eligibility", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}");
