// The agent's nine tools.
permit (
  principal,
  action in [
    AgentCore::Action::"HelpDesk___verify_identity",
    AgentCore::Action::"HelpDesk___lookup_employee",
    AgentCore::Action::"HelpDesk___update_incident",
    AgentCore::Action::"HelpDesk___reset_password",
    AgentCore::Action::"HelpDesk___request_approval",
    AgentCore::Action::"HelpDesk___grant_access",
    AgentCore::Action::"HelpDesk___approve_change",
    AgentCore::Action::"HelpDesk___close_incident",
    AgentCore::Action::"HelpDesk___escalate_to_human"
  ],
  resource == AgentCore::Gateway::"${GatewayArn}"
);
