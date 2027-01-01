"""Weather demo stub. Claude Code will fill in the two functions."""

import anthropic
from anthropic import beta_tool
from dotenv import load_dotenv

load_dotenv("../day3/claude-platform/.env.local")
client = anthropic.Anthropic()


@beta_tool
def get_weather(city: str) -> str:
    """Get the current temperature and conditions for a city.

    Args:
        city: The name of the city to check
    """
    weather = {
        "austin": "88°F and sunny",
        "denver": "41°F with light snow",
        "seattle": "54°F and rainy",
    }
    result = weather.get(city.strip().lower())
    if result is None:
        return f"No weather data for {city}. Known cities: Austin, Denver, Seattle."
    return f"{result} in {city}"


def run(question: str) -> str:
    """Ask Claude the question using the tool runner and return the final text."""
    runner = client.beta.messages.tool_runner(
        model="claude-opus-5-6",
        max_tokens=16000,
        tools=[get_weather],
        messages=[{"role": "user", "content": question}],
    )
    final = runner.until_done()
    return "".join(block.text for block in final.content if block.type == "text")


if __name__ == "__main__":
    print(run("What should I wear in Austin today?"))
