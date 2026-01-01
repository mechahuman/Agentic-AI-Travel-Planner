from langchain.tools import Tool
import json
from core.hotel_logic import get_hotels_by_city


def _hotel_fn(input: str):
    try:
        data = json.loads(input)
    except json.JSONDecodeError:
        # fallback for malformed JSON from LLM
        input = input.replace("city:", "\"city\":")
        data = json.loads(input)

    return get_hotels_by_city(city=data["city"])


hotel_recommendation_tool = Tool(
    name="Hotel Recommendation",
    func=_hotel_fn,
    description="Get hotels by city. Input JSON: {\"city\": \"Goa\"}"
)
