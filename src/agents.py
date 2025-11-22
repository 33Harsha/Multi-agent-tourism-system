import os
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import Tool
from langchain import hub
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from src.tools import get_weather, get_tourist_places

@st.cache_resource
def create_agent_executor():
    """
    Initializes the Tourism AI Agent using a modern Tool Calling approach.
    This is efficient, reliable, and follows the multi-agent architecture.
    """
    llm = ChatGoogleGenerativeAI(model="models/gemini-pro-latest", temperature=0)

    tools = [
        Tool(
            name="Weather_Agent",
            func=get_weather,
            description="Use this tool to get the current weather for a specific location."
        ),
        Tool(
            name="Places_Agent",
            func=get_tourist_places,
            description="Use this tool to get a list of tourist attractions for a specific location."
        ),
    ]

    
    prompt_text = (
        "You are a Tourism AI Agent. Your purpose is to be direct and factual, providing information from your tools."
        "Based on the user's query, you will first identify the name of the place and then decide whether to call the Weather_Agent, the Places_Agent, or both."
        "\n\nSTRICT RULES:"
        "1. From the user's query, you MUST extract only the name of the place. For example, from 'i want the best places in bangalore', you must extract 'bangalore'."
        "2. If the user's query contains 'plan' or 'visit', you will call the Places_Agent. If the query ALSO asks for weather, you will call both tools."
        "3. If the user's query ONLY contains 'temperature' or 'weather', you will ONLY call the Weather_Agent."
        "4. If a tool returns 'Error: Location not found', your final answer MUST be the exact phrase: 'I don't know this place exists.' and you must stop."
        "5. Combine the tool outputs into a final answer that matches the examples. For example: 'In Bangalore it's currently 24°C... And these are the places you can go: ...'"
        "\n\nHuman: {input}"
        "\n\n{agent_scratchpad}"
    )

    prompt = ChatPromptTemplate.from_template(prompt_text)
    agent = create_tool_calling_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)
    return agent_executor

def get_response(agent_executor, user_input: str):
    """
    Entry point for the UI to interact with the Agent.
    """
    try:
        response = agent_executor.invoke({"input": user_input})
        return response.get("output", "I'm sorry, I couldn't process that request.")
    except Exception as e:
        
        if isinstance(e, ValueError) and "Location not found" in str(e):
            return "I don't know this place exists."
        
        if "Location not found" in str(e):
            return "I don't know this place exists."
        return f"An unexpected error occurred: {e}"