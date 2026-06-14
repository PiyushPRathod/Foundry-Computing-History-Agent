# Computing History Agent (Microsoft Foundry)

A small **learning project**: an AI agent that answers questions about the
history of computing, plus two ways to talk to it — a command-line chat and a
Flask web app.

I built this while working through Microsoft's
[**Develop your first agent with Microsoft Foundry**](https://microsoftlearning.github.io/mslearn-agent-quickstart/)
quickstart. The agent itself is created in the Foundry portal; this repo is my
own implementation of the client-side code that uses it, organised into a clean,
runnable project. It is a learning exercise, not a production product.

## What it does

- Connects to an agent published in **Microsoft Foundry** (a `gpt-4.1-mini`
  model + a system prompt + a `web_search` tool).
- Sends prompts using the **OpenAI Responses API** and keeps conversation
  history so follow-up questions stay in context.
- Authenticates with **Entra ID** (`DefaultAzureCredential`) — no API keys in
  the code.

## Prerequisites

You need your own Azure resources to run this:

1. An **Azure subscription**.
2. A **Microsoft Foundry project** with a deployed model (e.g. `gpt-4.1-mini`).
3. An **agent** created in the Foundry portal, with these instructions:

   > You are an expert in the history of computing and AI. You only answer
   > questions about significant people and events in the development of
   > computing, and about notable vintage computers. Do not engage in
   > conversations on any topic that is unrelated to computing history.

   Add the **Web search** tool, then **save and publish** the agent.
4. The **Azure CLI** installed, for `az login`.

> Foundry uses paid Azure resources. Delete them when you're done to avoid
> charges.

## Setup

```bash
# 1. Clone and enter the repo
git clone https://github.com/<your-username>/foundry-computing-history-agent.git
cd foundry-computing-history-agent

# 2. Create a virtual environment
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure
cp .env.example .env       # then edit .env and set AGENT_ENDPOINT

# 5. Sign in to Azure
az login
```

Set `AGENT_ENDPOINT` in `.env` to your published agent's Responses endpoint
(Foundry portal: **Build > Agents > your agent > Publish > Details**). It should
end with `/openai/responses`.

## Run

Command-line chat:

```bash
python src/cli.py
```

Web app:

```bash
python src/web/app.py
# open http://127.0.0.1:5000
```

Try prompts like `What was ENIAC?`, then `How does it compare with COLOSSUS?`
to see the agent use conversation history. Ask something off-topic to see the
system prompt decline it.

## Notes on the SDK

The Responses API version (`2025-11-15-preview`) and `azure-ai-projects>=2.0.0`
reflect the quickstart at the time I built this. Foundry moves fast, so if an
API call changes, check the current
[quickstart](https://microsoftlearning.github.io/mslearn-agent-quickstart/) and
the Azure AI Projects SDK docs.

## Credit

Based on Microsoft Learning's
[mslearn-agent-quickstart](https://github.com/MicrosoftLearning/mslearn-agent-quickstart).
The client code here is my own; the agent design and lab flow are Microsoft's.
