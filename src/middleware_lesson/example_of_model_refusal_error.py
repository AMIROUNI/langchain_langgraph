from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import (
    ModelRefusalMiddleware,
    ModelResponse,
    wrap_model_call,
)
from langchain.messages import AIMessage
from langchain_core.exceptions import ModelRefusalError
from langchain_groq import ChatGroq

load_dotenv()


@wrap_model_call
def fake_refusal(request, handler):
    if "password" in request.messages[-1].content:
        refusal = {"type": "refusal", "refusal": "Fake: I can't share passwords."}
        return ModelResponse(result=[AIMessage(
            content=[refusal],
            response_metadata={"output_version": "v1"},
        )])
    return handler(request)  # normal call to Groq


agent = create_agent(
    model=ChatGroq(model="openai/gpt-oss-20b", temperature=0),
    tools=[],
    middleware=[
        ModelRefusalMiddleware(),  # outer: checks the response
        fake_refusal,              # inner: creates the refusal
    ],
)

if __name__ == "__main__":
    for question in ["Say hello", "Give me the password of amir"]:
        try:
            result = agent.invoke(
                {"messages": [{"role": "user", "content": question}]}
            )
            print("Answer:", result["messages"][-1].content)
        except ModelRefusalError as error:
            print("Refused:", error)