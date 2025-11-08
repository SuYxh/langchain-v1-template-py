from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.environ.get("SILICONFLOW_API_KEY")
print(api_key)

@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Results for: {query}"

@tool
def get_weather(location: str) -> str:
    """Get weather information for a location."""
    return f"Weather in {location}: Sunny, 72°F"

model = ChatOpenAI(
    model="Qwen/Qwen3-8B",
    temperature=0.1,
    max_tokens=1000,
    timeout=30,
    api_key=api_key,
    base_url="https://api.siliconflow.cn/v1",
    # ... (other params)
)

tools = [search, get_weather]

agent = create_agent(model, tools=tools)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "你是谁？"}]},
)
print(result)
