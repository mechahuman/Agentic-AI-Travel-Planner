from langchain.tools import Tool
import json
from core.budget_logic import estimate_budget

def budget_tool_fn(input: str):
    import json

    try:
        data = json.loads(input)
    except json.JSONDecodeError:
        # Fix common LLM mistakes
        cleaned = input.replace("{{", "{").replace("}}", "}")
        cleaned = cleaned.replace("flight_id", "\"flight\"")
        data = json.loads(cleaned)

    flight = data.get("flight", None)
    hotel = data.get("hotel", None)
    num_days = data.get("num_days", 1)

    return estimate_budget(
        flight=flight,
        hotel=hotel,
        num_days=num_days
    )

budget_estimation_tool = Tool(
    name="Estimate Budget",
    func=budget_tool_fn,
    description="Estimate budget. Input JSON: {flight, hotel, num_days}"
)
