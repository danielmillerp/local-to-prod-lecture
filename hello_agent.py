import asyncio

from dotenv import load_dotenv
from agents import Agent, Runner

load_dotenv()


agent = Agent(
    name="Hello World Agent",
    instructions="You are a friendly assistant. Greet the user and help them with whatever they need.",
)


async def main():
    result = await Runner.run(agent, "Say hello and tell me a fun fact!")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
