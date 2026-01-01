from langchain.tools import Tool
import json
from core.flight_logic import search_flights

def flight_tool(input: str):
    data = json.loads(input)
    return search_flights(
        source=data["source"],
        destination=data["destination"]
    )

flight_search_tool = Tool(
    name="Search Flight",
    func=flight_tool,
    description="Search flights. Input must be JSON with keys: source, destination"
)
