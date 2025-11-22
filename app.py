import streamlit as st
from dotenv import load_dotenv
from src.agents import create_agent_executor, get_response


load_dotenv()


st.set_page_config(
    page_title="Inkle Tourism Intern AI",
    page_icon="🌍",
    layout="centered"
)


st.title("🌍Tourism AI Agent")
st.markdown("I can help you plan your trip by checking the **Weather** and suggesting **Places to Visit**.")
st.divider()


agent_executor = create_agent_executor()



if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Ex: I'm going to go to Bangalore, let's plan my trip."):
    
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    st.session_state.messages.append({"role": "user", "content": prompt})

    
    with st.chat_message("assistant"):
        with st.spinner("Consulting Child Agents (Weather & Places)..."):
            try:
                response = get_response(agent_executor, prompt)
                st.markdown(response)
                
                
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"An error occurred: {e}")


with st.sidebar:
    
    st.markdown("""
    Harshith Tourism AI Agent
    
    **Capabilities:**
    1. **Weather Agent:** Checks current temps via Open-Meteo.
    2. **Places Agent:** Suggests attractions via OpenStreetMap.
    
    **Error Handling:**
    If a place doesn't exist, I will explicitly tell you.
    """)
    