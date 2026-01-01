from langchain.tools import Tool
import json
from core.places_logic import generate_itinerary

def places_tool(input: str):
    data = json.loads(input)
    return generate_itinerary(city=data["city"])

places_itinerary_tool = Tool(
    name="Places Itinerary",
    func=places_tool,
    description="Generate itinerary. Input JSON: {city}"
)
