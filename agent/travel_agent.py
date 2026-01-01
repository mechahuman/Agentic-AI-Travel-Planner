from langchain_community.llms import Ollama
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate

from tools.flights_tool import flight_search_tool
from tools.hotels_tool import hotel_recommendation_tool
from tools.places_tool import places_itinerary_tool
from tools.weather_tool import weather_tool
from tools.budget_tool import budget_estimation_tool


# ReAct Prompt (REQUIRED FORMAT)

template = """You are an intelligent AI travel planning assistant.

IMPORTANT RULES (MUST FOLLOW STRICTLY):
1. You MUST NOT include placeholders like [Hotel Recommendation Observation].
2. You MUST use the ACTUAL tool outputs (Observations) in the Final Answer.
3. You MUST NOT produce an Action and a Final Answer in the same response.
4. When you produce a Final Answer, it must contain ONLY the Final Answer.
5. If the source city is NOT provided:
   - Do NOT assume one
   - Clearly state that flight details are unavailable
   - Skip flight selection

You have access to the following tools:
{tools}

Available tool names:
{tool_names}

When calling a tool:
- Action Input MUST be VALID JSON
- Keys MUST be in double quotes

IMPORTANT FOR BUDGET TOOL:
When calling Estimate Budget:
- Always pass "flight" as an object with a "price" field OR null
- Always pass "hotel" as an object with a "price_per_night" field OR null
- Never pass flight_id alone

Use EXACTLY this format:

Question: {input}
Thought: reasoning
Action: tool name
Action Input: valid JSON
Observation: tool output

(repeat Thought/Action/Observation as needed)

Thought: I now know the final answer.
Final Answer:
<write the complete trip plan using REAL data from observations>

{agent_scratchpad}

"""

prompt = PromptTemplate.from_template(template)


# Local Ollama LLM

llm = Ollama(
    model="mistral",
    temperature=0
)


# Tools

tools = [
    flight_search_tool,
    hotel_recommendation_tool,
    places_itinerary_tool,
    weather_tool,
    budget_estimation_tool,
]


# ReAct Agent

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)
