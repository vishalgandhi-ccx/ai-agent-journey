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
    raise NotImplementedError  # TODO: fill in


def run(question: str) -> str:
    """Ask Claude the question using the tool runner and return the final text."""
    raise NotImplementedError  # TODO: fill in
