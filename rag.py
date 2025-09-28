# rag.py
from langchain.agents import initialize_agent, AgentType, Tool
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

from file_reader import process_file

load_dotenv()
openrouter_api_key = os.getenv("openrouter_llm_key")

llm = ChatOpenAI(
    api_key=openrouter_api_key,
    model="deepseek/deepseek-chat-v3.1:free",
    openai_api_base="https://openrouter.ai/api/v1",
    temperature=0.7,
)

memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# Define a tool that retrieves chunks
def retrieve_tool(query: str, file_path: str):
    chunks, _ = process_file(file_path)
    return "\n".join(chunks[:3]) if chunks else "No content found."

tools = [
    Tool(
        name="RetrieveFromPDF",
        func=lambda q: retrieve_tool(q, global_file_path),  # will set global_file_path per query
        description="Retrieve relevant context from the uploaded PDF"
    )
]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    memory=memory,
    verbose=True,
)

# wrapper
def rag_agent(query: str, file_path: str) -> str:
    global global_file_path
    global_file_path = file_path
    result = agent.invoke({"input": query})
    return result["output"]
