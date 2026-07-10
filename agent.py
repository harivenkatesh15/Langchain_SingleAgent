from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.agents import create_react_agent
from langchain.agents import AgentExecutor

from langsmith import Client

from tools import tools

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

client = Client()

prompt = client.pull_prompt(
    "hwchase17/react",
    dangerously_pull_public_prompt=True
)

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)