import os
import requests
from dotenv import load_dotenv

from langchain_core.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults

load_dotenv()

search_tool = TavilySearchResults(max_results=2)

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


@tool
def get_weather(city: str) -> str:
    """Returns current weather of a city."""

    url = (
        f"http://api.weatherapi.com/v1/current.json"
        f"?key={WEATHER_API_KEY}&q={city}"
    )

    response = requests.get(url)
    data = response.json()

    if "current" not in data:
        return "Weather not found."

    return (
        f"Temperature : {data['current']['temp_c']}°C\n"
        f"Humidity : {data['current']['humidity']}%\n"
        f"Condition : {data['current']['condition']['text']}"
    )


tools = [search_tool, get_weather]