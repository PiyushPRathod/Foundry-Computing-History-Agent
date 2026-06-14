"""
Alternative: call the agent by reference via the Azure AI Projects SDK.

This mirrors Lab 2 of the Microsoft quickstart. Instead of calling the agent's
published Responses endpoint directly (see agent_client.py), it connects to the
Foundry *project* and references the agent by name and version.

Run:
    az login
    python src/projects_sdk_example.py

Requires PROJECT_ENDPOINT, AGENT_NAME, and AGENT_VERSION in your .env file.
"""

import os
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from dotenv import load_dotenv

load_dotenv()

project_endpoint = os.environ.get("PROJECT_ENDPOINT")
if not project_endpoint:
    raise SystemExit("Set PROJECT_ENDPOINT in your .env (see .env.example).")

agent_name = os.environ.get("AGENT_NAME", "computing-historian")
agent_version = os.environ.get("AGENT_VERSION", "1")

project_client = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
)

openai_client = project_client.get_openai_client()

response = openai_client.responses.create(
    input=[{"role": "user", "content": "Tell me what you can help with."}],
    extra_body={
        "agent_reference": {
            "name": agent_name,
            "version": agent_version,
            "type": "agent_reference",
        }
    },
)

print(response.output_text)
