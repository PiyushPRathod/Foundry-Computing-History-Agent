# Notes — what I learned

Short notes I wrote while working through Microsoft's "Develop your first agent
with Microsoft Foundry" quickstart and turning it into this repo.

## What an "agent" actually is

A model on its own just answers from what it was trained on. An **agent** wraps
three things together into one reusable unit:

1. **A model** — here, `gpt-4.1-mini` deployed in a Foundry project.
2. **Instructions (a system prompt)** — gives the model a role and limits. In
   this project the agent only answers questions about computing history and
   declines anything off-topic.
3. **Tools** — extend what the model can do. This agent has a `web_search`
   tool, so it can answer with current information instead of only its training
   data.

In the Foundry portal this whole thing is saved as an agent and described in
YAML (model + parameters + instructions + tools).

## How the client talks to it

- The published agent exposes a **Responses API** endpoint.
- The client sends the **full conversation history** every turn. That is why a
  follow-up like "tell me more about her" works — the earlier turns are still in
  the input, so the model keeps context.
- Auth is **Entra ID** (`DefaultAzureCredential` + a bearer token), so there are
  no API keys in the code.

## Two ways to call the agent (both in this repo)

- **Dedicated endpoint** (`agent_client.py`) — call the published agent's
  Responses endpoint directly with the OpenAI client. This is the
  "use it in a real app" path (Lab 3).
- **Call by reference** (`projects_sdk_example.py`) — connect to the Foundry
  project and reference the agent by name + version via the Azure AI Projects
  SDK (Lab 2).

## Things I'd improve next

- Per-session conversation history in the web app (currently global).
- Stream responses instead of waiting for the full reply.
- Add my own tool beyond web_search (e.g. a retrieval tool over my own docs) to
  make it a more capable agent.
