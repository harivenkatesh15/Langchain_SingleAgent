import streamlit as st

from agent import agent_executor

st.set_page_config(
    page_title="AI Agent",
    page_icon="🌤",
    layout="wide"
)

st.title("🌤 Weather AI Agent")

st.write(
    "Ask anything. The agent can search the web and fetch live weather."
)

question = st.text_input(
    "Enter your question"
)

if st.button("Ask"):

    with st.spinner("Thinking..."):

        response = agent_executor.invoke(
            {
                "input": question
            }
        )

        st.success(response["output"])