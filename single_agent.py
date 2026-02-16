import os
from dotenv import load_dotenv
from agents import Agent, Runner

load_dotenv()

print("BASE URL:", os.getenv("OPENAI_BASE_URL"))
print("API KEY:", os.getenv("OPENAI_API_KEY"))

agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant",
    model="llama3.1"
)

result = Runner.run_sync(agent, "Write a poem on programming.")
print(result.final_output)
