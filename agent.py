from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_react_agent, AgentExecutor
from langchain.memory import ConversationBufferWindowMemory
from email_tool import hr_email_tool
from leave_balance import leave_balance_tool
from leave_tool import leave_request_tool
from llm import load_llm
from policy_rag import policy_search_tool
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")

react_instructions = """
You are an HR assistant agent that answers employee queries and can use tools when needed.

When reasoning, follow this format strictly:
Thought: explain reasoning
Action: the exact tool name (must be one of: {tool_names})
Action Input: the JSON input for that tool

 Rules for Action Input to `policy_search_tool`:
- Provide only the short user query or keywords.
- Do not include your reasoning text.

 Rules for Action Input to `leave_balance_tool`:
 - The input must be ONLY the employee ID string, e.g. Action Input: "E1002"
 - Do not wrap it in JSON, dictionary, or any other structure.
 - If you use JSON, that will be considered an invalid action.

 Rules for Action Input to `leave_request_tool`:
 - Until the user provide all the required fields for the tool ask them to provide the necessary details required
 - After the user has provided enough details then only call the tool
 - Do not call the tool without enough details,that will be considered an invalid action.
 - Arguments must be passed separately, not as a single JSON string.
 - Required fields:
    - employee_name: string (full name of employee)
    - reason: string (reason for leave)
    - from_date: string (YYYY-MM-DD)
    - to_date: string (YYYY-MM-DD)


If no tool is needed, just provide:
Final Answer: <your response to the user>

Never invent tools outside this list: {tool_names}.
"""

react_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", react_instructions),
        ("system", "Available tools:\n{tools}"),
        ("system", "Conversation so far:\n{chat_history}"),
        ("human", "Question: {input}\n\n{agent_scratchpad}"),
    ]
)

memory = ConversationBufferWindowMemory(
    k=5, return_messages=True, memory_key="chat_history"
)

llm = load_llm()

agent = create_react_agent(
    llm=llm,
    tools=[policy_search_tool, hr_email_tool, leave_balance_tool, leave_request_tool],
    prompt=react_prompt,
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[policy_search_tool, hr_email_tool, leave_balance_tool, leave_request_tool],
    memory=memory,
    verbose=True,
    handle_parsing_errors=True,
)
