// Privileged groups are never granted by the agent.
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___grant_access",
  resource == AgentCore::Gateway::"${GatewayArn}"
)
when {
  ["Domain-Admins", "Payroll-Admins", "Prod-DB-Admins", "HelpDesk-Admins"].contains(context.input.group_name)
};
