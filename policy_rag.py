from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)
from langchain.tools import tool
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from context_retreiver import get_retreiver
from llm import load_llm


system_message = SystemMessagePromptTemplate.from_template(
    """
You are a company policy Q&A bot
Use the given context to answer the question.
If you're unsure or coundn't fint the context, say that you don't know and tell the user to contact the HR.
Keep it concise, 3 sentences max.
Context:{context}
"""
)
user_message = HumanMessagePromptTemplate.from_template("{question}")


system_prompt = """
You are a company policy Q&A bot
Use the given context to answer the question.
If you're unsure or coundn't fint the context, say that you don't know and tell the user to contact the HR.
Keep it concise, 3 sentences max.
If you need context use get_context tool
"""
prompt = ChatPromptTemplate.from_messages([system_message, user_message])

retriever = get_retreiver()

llm = load_llm()

rag_chain = (
    {
        "context": retriever
        | (
            lambda docs: "\n".join(
                [
                    f"{d.page_content} [" + d.metadata.get("source", "KB") + "]"
                    for d in docs
                ]
            )
        ),
        "question": RunnablePassthrough(),
    }
    | prompt
    | llm
    | StrOutputParser()
)


@tool("policy_search", return_direct=False)
def policy_search_tool(q: str) -> str:
    """Answer HR policy questions grounded in the policy vector DB, with citations."""
    return rag_chain.invoke(q)
