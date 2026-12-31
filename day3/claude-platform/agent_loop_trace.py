import json

import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")
client = anthropic.Anthropic()


def show(title, data):
    """Print any request or response as readable JSON."""
    print(f"\n===== {title} =====")
    print(json.dumps(data, indent=2, default=lambda o: o.model_dump(exclude_none=True)))


tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "The city to get weather for"}
            },
            "required": ["city"],
        },
    }
]


def run_tool(name, tool_input):
    if name == "get_weather":
        return f"Weather in {tool_input['city']}: 95F, sunny"
    raise ValueError(f"Unknown tool: {name}")


messages = [
    {"role": "user", "content": "What should I wear in the capital of Texas today?"}
]

round_number = 0

while True:
    round_number += 1

    show(f"ROUND {round_number}: WHAT YOUR CODE SENDS (messages)", messages)

    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )

    show(f"ROUND {round_number}: WHAT CLAUDE SENDS BACK", response)

    if response.stop_reason == "end_turn":
        break

    elif response.stop_reason == "tool_use":
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_tool(block.name, block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                })

        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})

    else:
        print(f"Stopped early: {response.stop_reason}")
        break
