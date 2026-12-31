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
        "description": "Get today's current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "The city to check"}
            },
            "required": ["city"],
        },
    },
    {
        "name": "get_forecast",
        "description": "Get the weather forecast for the next 3 days for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "The city to check"}
            },
            "required": ["city"],
        },
    },
]


def get_weather(city):
    return f"{city} today: 34F, snow flurries"


def get_forecast(city):
    return f"{city}, next three days: 38F, 45F, and 52F, sunny"


def run_tool(name, tool_input):
    if name == "get_weather":
        return get_weather(tool_input["city"])
    elif name == "get_forecast":
        return get_forecast(tool_input["city"])
    raise ValueError(f"Unknown tool: {name}")


messages = [
    {
        "role": "user",
        "content": "I'm packing for a three-day trip to Denver. "
        "What's the weather today and over the next few days?",
    }
]

round_number = 0

while True:
    round_number += 1

    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )

    print(f"\nROUND {round_number}: stop_reason = {response.stop_reason}")

    if response.stop_reason == "end_turn":
        for block in response.content:
            if block.type == "text":
                print(block.text)
        break

    elif response.stop_reason == "tool_use":
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_tool(block.name, block.input)
                print(f"  Tool call: {block.name} {block.input} -> {result}")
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
