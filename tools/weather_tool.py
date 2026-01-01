from langchain.tools import Tool
import json
from core.weather_logic import get_weather

def weather_tool_fn(input: str):
    data = json.loads(input)
    return get_weather(
        city=data["city"],
        num_days=data["num_days"]
    )

weather_tool = Tool(
    name="Weather Forecast",
    func=weather_tool_fn,
    description="Weather forecast. Input JSON: {city, num_days}"
)
