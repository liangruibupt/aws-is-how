// P1/P7: a permit with a (trivially true) input condition is NOT flagged "Overly Permissive"
permit (principal, action == AgentCore::Action::"RefundTarget___get_order", resource == AgentCore::Gateway::"{{GATEWAY_ARN}}")
when { context.input.order_id like "ORD-*" };
