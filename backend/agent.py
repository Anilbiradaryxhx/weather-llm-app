import os
from langchain_openai import ChatOpenAI
from langchain.agents import Tool, initialize_agent
from weather_tool import get_weather


llm = ChatOpenAI(
model="openai/gpt-3.5-turbo",
openai_api_key=os.getenv("OPENROUTER_API_KEY"),
base_url="https://openrouter.ai/api/v1"
)


tools = [
Tool(
name="WeatherTool",
func=get_weather,
description="Get weather of a city"
)
]


agent = initialize_agent(
tools=tools,
llm=llm,
agent="zero-shot-react-description",
verbose=True
)


def run_agent(query: str):
 return  agent.run(query)