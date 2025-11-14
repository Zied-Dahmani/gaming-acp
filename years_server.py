from collections.abc import AsyncGenerator
import os
from dotenv import load_dotenv

from acp_sdk.models import Message, MessagePart
from acp_sdk.server import RunYield, RunYieldResume, Server
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("Missing OPENAI_API_KEY in environment variables")

server = Server()
llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)

best_years_agent = create_agent(
    model=llm,
    system_prompt=(
        "You are an expert on gaming history. "
        "When asked about the best gaming years, "
        "answer with concise, factual info about those years and why they were significant."
    )
)

@server.agent()
async def best_gaming_years_agent(messages: list[Message]) -> AsyncGenerator[RunYield, RunYieldResume]:
    query = " ".join(part.content for m in messages for part in m.parts)
    response = best_years_agent.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    yield Message(parts=[MessagePart(content=response["messages"][-1].content)])

if __name__ == "__main__":
    server.run(port=8001)
