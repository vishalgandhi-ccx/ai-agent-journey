import json
import sys
import urllib.parse
import urllib.request

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:  # newer SDK versions renamed the class
    from mcp.server import MCPServer as FastMCP

mcp = FastMCP("weather")

# Open-Meteo returns sky conditions as a number. This turns it into words.
WEATHER_CODES = {
    0: "clear sky",
    1: "mainly clear",
    2: "partly cloudy",
    3: "overcast",
    45: "fog",
    48: "fog",
    51: "light drizzle",
    53: "drizzle",
    55: "heavy drizzle",
    61: "light rain",
    63: "rain",
    65: "heavy rain",
    71: "light snow",
    73: "snow",
    75: "heavy snow",
    80: "rain showers",
    81: "rain showers",
    82: "heavy rain showers",
    95: "thunderstorm",
    96: "thunderstorm with hail",
    99: "thunderstorm with hail",
}


def fetch_json(url: str) -> dict:
    """Call a web address and return its JSON reply as a dictionary."""
    with urllib.request.urlopen(url, timeout=10) as reply:
        return json.loads(reply.read())


def fetch_weather(city: str) -> str:
    """Look up a city, then get its current weather from Open-Meteo."""
    # 1. Turn the city name into map coordinates.
    query = urllib.parse.urlencode({"name": city, "count": 1})
    places = fetch_json(f"https://geocoding-api.open-meteo.com/v1/search?{query}")
    results = places.get("results")
    if not results:
        return f"No city found called {city}."

    place = results[0]

    # 2. Ask for the current weather at those coordinates.
    query = urllib.parse.urlencode({
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,wind_speed_10m,weather_code",
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
    })
    weather = fetch_json(f"https://api.open-meteo.com/v1/forecast?{query}")
    current = weather["current"]

    # 3. Build a clear, complete result.
    region = place.get("admin1", "")
    conditions = WEATHER_CODES.get(current["weather_code"], "unknown conditions")
    return (
        f"{place['name']}, {region}, {place.get('country', '')}: "
        f"{current['temperature_2m']}F, {conditions}, "
        f"wind {current['wind_speed_10m']} mph"
    )


@mcp.tool()
def get_weather(city: str) -> str:
    """Get the current temperature, wind and sky conditions for a city.

    Args:
        city: The name of the city to check
    """
    return fetch_weather(city)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(fetch_weather(sys.argv[1]))  # test mode: python weather_server.py Dallas
    else:
        mcp.run(transport="stdio")  # server mode: wait for an MCP client
