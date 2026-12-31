import anthropic
from anthropic import beta_tool
from dotenv import load_dotenv

load_dotenv(".env.local")
client = anthropic.Anthropic()


@beta_tool
def get_weather(city: str) -> str:
    """Get today's current weather for a city.

    Args:
        city: The city to check
    """
    return f"{city} today: 34F, snow flurries"


@beta_tool
def get_forecast(city: str) -> str:
    """Get the weather forecast for the next 3 days for a city.

    Args:
        city: The city to check
    """
    return f"{city}, next three days: 38F, 45F, and 52F, sunny"


runner = client.beta.messages.tool_runner(
    model="claude-sonnet-5",
    max_tokens=1024,
    tools=[get_weather, get_forecast],
    messages=[
        {
            "role": "user",
            "content": "I'm packing for a three-day trip to Denver. "
            "What's the weather today and over the next few days?",
        }
    ],
)

final_message = runner.until_done()

for block in final_message.content:
    if block.type == "text":
        print(block.text)
