"""
Command-line chat with the computing-history agent.

Run:
    az login
    python src/cli.py

Type 'quit' to exit, 'reset' to clear the conversation.
"""

import sys
from dotenv import load_dotenv

# Allow running from the repo root or from inside src/.
try:
    from agent_client import AgentClient
except ModuleNotFoundError:
    sys.path.append("src")
    from agent_client import AgentClient


def main() -> None:
    load_dotenv()
    client = AgentClient()

    print("Computing History Agent")
    print("Type 'quit' to exit, 'reset' to start a new conversation.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not user_input:
            continue
        if user_input.lower() == "quit":
            break
        if user_input.lower() == "reset":
            client.reset()
            print("[conversation reset]\n")
            continue

        try:
            reply = client.send_message(user_input)
        except Exception as exc:  # keep the loop alive on transient errors
            print(f"[error] {exc}\n")
            continue

        print(f"Agent: {reply}\n")


if __name__ == "__main__":
    main()
