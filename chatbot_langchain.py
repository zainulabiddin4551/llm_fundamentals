"""A small terminal chatbot powered by LangChain and Groq."""

from __future__ import annotations

import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver


SYSTEM_PROMPT = """You are a helpful, precise Python and technology assistant.
Explain technical topics clearly, use idiomatic modern Python, and include
small runnable examples when useful. If you are unsure, say so rather than
inventing details. Ask a concise follow-up when a request is ambiguous."""


def build_chatbot():
    model = ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120bmy"),
        temperature=0.3,
    )
    return create_agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=InMemorySaver(),
    )


def main() -> None:
    load_dotenv()
    if not os.getenv("GROQ_API_KEY"):
        raise SystemExit(
            "Set GROQ_API_KEY first. Copy .env.example to .env and add your key."
        )

    chatbot = build_chatbot()
    session_id = "terminal-session"
    print("Python Tech Chatbot (type 'exit' to quit)\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not user_input:
            continue

        try:
            response = chatbot.invoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config={"configurable": {"thread_id": session_id}},
            )
            print(f"Bot: {response['messages'][-1].content}\n")
        except Exception as exc:
            print(f"Request failed: {exc}\n")


if __name__ == "__main__":
    main()
