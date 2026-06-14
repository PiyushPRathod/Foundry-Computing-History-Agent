"""
AgentClient
-----------
A small wrapper around a published Microsoft Foundry agent.

The agent is created in the Foundry portal (a gpt-4.1-mini model + a system
prompt + a web_search tool, saved as an agent). Once published, the agent
exposes a dedicated endpoint that speaks the OpenAI Responses API. This class
connects to that endpoint, keeps a running conversation history, and returns
the agent's replies.

Auth uses Entra ID via DefaultAzureCredential, so there are no API keys in the
code or in source control. Run `az login` once before using it.
"""

import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI


class AgentClient:
    def __init__(self, agent_endpoint: str | None = None, api_version: str = "2025-11-15-preview"):
        agent_endpoint = agent_endpoint or os.environ.get("AGENT_ENDPOINT")
        if not agent_endpoint:
            raise ValueError(
                "AGENT_ENDPOINT is not set. Copy .env.example to .env and set it "
                "to your published agent's Responses API endpoint."
            )

        # The published Responses endpoint ends with '/openai/responses'.
        # The OpenAI client appends '/responses' itself, so we pass the base
        # '/openai' URL as base_url.
        base_url = agent_endpoint
        if base_url.endswith("/responses"):
            base_url = base_url[: -len("/responses")]

        # Bearer token from Azure credentials instead of a static API key.
        self.client = OpenAI(
            api_key=get_bearer_token_provider(
                DefaultAzureCredential(),
                "https://ai.azure.com/.default",
            ),
            base_url=base_url,
            default_query={"api-version": api_version},
        )

        # Sending the full history each turn is what gives the agent context,
        # so follow-up questions like "tell me more about her" resolve correctly.
        self.conversation_history: list[dict] = []

    def send_message(self, user_input: str) -> str:
        """Send one user prompt, return the agent's reply, and update history."""
        self.conversation_history.append({"role": "user", "content": user_input})

        response = self.client.responses.create(input=self.conversation_history)
        assistant_message = response.output_text

        self.conversation_history.append({"role": "assistant", "content": assistant_message})
        return assistant_message

    def reset(self) -> None:
        """Clear the conversation so the next message starts fresh."""
        self.conversation_history = []
