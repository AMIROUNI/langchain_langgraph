from typing import Any

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2)

agent = create_agent(
    model=model,
    tools=[],
    middleware=[
        SummarizationMiddleware(
            model=model,               # the model that writes the summary
            trigger=("messages", 6),   # summarize at 6 messages or more
            keep=("messages", 2),      # keep the last 2 unchanged
        ),
    ],
)

# Global memory shared by every turn
messages: list[Any] = []


def show_memory() -> None:
    print(f"\n===== memory: {len(messages)} messages =====")
    for i, msg in enumerate(messages, 1):
        is_summary = msg.additional_kwargs.get("lc_source") == "summarization"
        label = "SUMMARY" if is_summary else msg.type
        print(f"{i}. [{label}] {msg.text}")
    print("=" * 35)


def chat(question: str) -> None:
    global messages
    messages.append({"role": "user", "content": question})
    result = agent.invoke({"messages": messages})
    messages = result["messages"]  # replace, don't append
    print("\nAgent:", messages[-1].text)
    show_memory()


if __name__ == "__main__":
    while True:
        question = input("\nYou (or 'exit'): ").strip()
        if question.lower() == "exit":
            break
        if question:
            chat(question)