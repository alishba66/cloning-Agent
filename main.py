from dotenv import load_dotenv
from agents import Agent, OpenAIChatCompletionsModel,Runner,set_tracing_disabled, function_tool # type: ignore
from openai import AsyncOpenAI # type: ignore
import os
import asyncio

load_dotenv()
set_tracing_disabled(True)

API_KEY =os.getenv("API_KEY")

external_client=AsyncOpenAI(
    api_key= API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
model=OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)
@function_tool
def get_weather (city:str) -> str:
    """Return weather informatiom of the specified city"""
    return f"The weather in {city} is sunny"

@function_tool
def english(eng:str)-> str:
    """return the stanzes of the poet which user ask.  """
    return f"the stanzes are {eng}"
    
base_Agent= Agent(
    name="base_Agent",
    instructions="you are the agent to solve the quiry of the user and reply the user  fully if the user ask about weather or poetry you can reply.",
    model=model,
    tools = [get_weather,english ]
)

my_Agent=base_Agent.clone(
    name="my_Agent",
    instructions="you are my agent ,you can only solve my problems.and reply me about the poetry and weather",
    model=model,
    tools = [get_weather,english ]
    
)
async def main():
    result = await Runner.run(my_Agent,"tell me the ans of 2+4 ."
    )
    print(result.final_output) 

if __name__ == "__main__":
    asyncio.run(main())      