from agent.travel_agent import agent_executor

query = input("QUERY: ")

result = agent_executor.invoke({
    "input": query
})

print(result["output"])
