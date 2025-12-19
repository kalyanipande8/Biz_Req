import streamlit as st
from src.gpt_handler import GPTHandler
from src.data_handler import DataHandler
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def main():
    st.set_page_config(page_title="GenAI Requirements Gathering", layout="wide")
    
    st.title("GenAI-Based Business Requirements Automation Platform")
    st.markdown("### Automated Business Requirements Gathering for Pharmaceutical Workflows")

    # Sidebar for configuration
    with st.sidebar:
        st.header("Configuration")
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            api_key = st.text_input("Enter OpenAI API Key", type="password")
        
        if not api_key:
            st.warning("Please provide an OpenAI API Key to proceed.")
            return

    # Initialize handlers
    gpt_handler = GPTHandler(api_key)
    data_handler = DataHandler()

    # Main interaction area
    st.subheader("Stakeholder Interview")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Describe your requirement or workflow..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = gpt_handler.generate_response(st.session_state.messages)
            st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})

    # Requirements Analysis Section
    st.divider()
    st.subheader("Requirements Analysis")
    if st.button("Analyze Gathered Requirements"):
        if st.session_state.messages:
            analysis = gpt_handler.analyze_requirements(st.session_state.messages)
            st.write(analysis)
            data_handler.save_requirements(analysis)
            st.success("Requirements analyzed and saved.")
        else:
            st.warning("No conversation history to analyze.")

if __name__ == "__main__":
    main()
