from dotenv import load_dotenv

load_dotenv()

import uuid

from agents import Agent, Runner
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

agent = Agent(
    name="Hello World Agent",
    instructions="You are a friendly assistant. Greet the user and help them with whatever they need.",
)

sessions: dict[str, list] = {}


class Query(BaseModel):
    message: str
    session_id: str | None = None


@app.post("/ask")
async def ask(query: Query):
    session_id = query.session_id or str(uuid.uuid4())
    history = sessions.get(session_id, [])

    history.append({"role": "user", "content": query.message})
    result = await Runner.run(agent, history)
    history = result.to_input_list()

    sessions[session_id] = history
    return {"session_id": session_id, "response": result.final_output}
