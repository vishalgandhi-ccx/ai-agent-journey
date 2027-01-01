import anthropic
from dotenv import load_dotenv

load_dotenv("../day3/claude-platform/.env.local")  # your key lives in the day3 folder
client = anthropic.Anthropic()

# Step 1: the agent (who it is)
agent = client.beta.agents.create(
    name="Line Counter",
    model="claude-opus-5",
    system="You are a helpful agent that completes small file tasks.",
    tools=[{"type": "agent_toolset_20260401", "default_config": {"enabled": True}}],
)
print(f"Agent: {agent.id}")

# Step 2: the environment (where it works)
environment = client.beta.environments.create(
    name="line-counter-env",
    config={
        "type": "cloud",
        "networking": {"type": "limited"},
    },
)
print(f"Environment: {environment.id}")

# Step 3: the session (one run)
session = client.beta.sessions.create(
    agent=agent.id,
    environment_id=environment.id,
    title="Count lines demo",
)
print(f"Session: {session.id}")

# Step 4: open the stream first, then send the kickoff message
with client.beta.sessions.events.stream(session_id=session.id) as stream:
    client.beta.sessions.events.send(
        session_id=session.id,
        events=[
            {
                "type": "user.message",
                "content": [
                    {
                        "type": "text",
                        "text": "Create a file in the temp directory, "
                        "count its lines, and report back.",
                    }
                ],
            }
        ],
    )

    # Step 5: read events as they arrive
    for event in stream:
        if event.type == "agent.message":
            for block in event.content:
                if block.type == "text":
                    print(block.text, end="", flush=True)
        elif event.type == "agent.tool_use":
            print(f"\n[tool] {event.name}")
        elif event.type == "session.status_idle":
            print("\n--- Agent done ---")
            break
