import streamlit as st
from agent.travel_agent import agent_executor


# Page Configuration
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🌍",
    layout="centered"
)


# App Header
st.title("AI Travel Planner")
st.subheader("Plan your trip with an intelligent agent")

st.markdown(
    """
    Enter your travel query below.  
    **Examples:**
    - *Plan a 3-day trip to Goa from Delhi*
    - *Plan a 2 day trip to Mumbai and also the flight details from Hyderabad to Mumbai*
    """
)


# User Input
query = st.text_input(
    "Enter your travel query:",
    placeholder="e.g., Plan a 2 day trip to Mumbai from Hyderabad"
)


# Run Agent
if st.button("Generate Travel Plan"):
    if not query.strip():
        st.warning("Please enter a travel query.")
    else:
        with st.spinner("Planning your trip..."):
            try:
                result = agent_executor.invoke({
                    "input": query
                })

                st.success("Trip plan generated successfully!")

                # Display Output
                st.markdown("### Travel Plan")
                st.markdown(result["output"])

            except Exception as e:
                st.error("Something went wrong while generating the trip plan.")
                st.exception(e)


# Footer
st.markdown("---")
st.caption("Built with LangChain + Ollama (Mistral) | Agentic AI Travel Planner")
