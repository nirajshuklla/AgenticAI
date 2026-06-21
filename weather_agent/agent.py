# pip install -qU langchain langchain-ollama requests
import os
import requests
from langchain.agents import create_agent

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city: str) -> str:
    """Get the current weather for a given city."""

    url = "https://api.openweathermap.org/data/2.5/weather" 
    params = {"q": city, "appid": OPENWEATHER_API_KEY, "units": "metric"}
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
    except requests.RequestException as exc:
        return f"Could not fetch weather for {city}: {exc}"

    data = response.json()
    description = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    return (
        f"Weather in {city}: {description}, {temp}°C "
        f"(feels like {feels_like}°C), humidity {humidity}%."
    )

agent = create_agent(
    model="ollama:gpt-oss:20b",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather in Surat?"}]}
)
print(result["messages"][-1].content_blocks)