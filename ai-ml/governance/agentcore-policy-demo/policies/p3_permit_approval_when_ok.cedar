// P3: approval request allowed for any amount (the >10000 forbid above overrides)
permit (principal, action == AgentCore::Action::"RefundTarget___request_manager_approval", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}");
