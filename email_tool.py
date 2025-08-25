from langchain.prompts import ChatPromptTemplate
from langchain.tools import tool
from llm import load_llm

email_tone_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an HR assistant that writes and rewrites emails in a professional and polite HR tone.",
        ),
        (
            "human",
            "Draft a polite HR email for the following context:\n"
            "Purpose: {purpose}\n"
            "Recipient: {recipient}\n"
            "Details: {details}",
        ),
    ]
)

llm = load_llm()

tone_chain = email_tone_prompt | llm


@tool("hr_email_tool")
def hr_email_tool(purpose: str, recipient: str = "", details: str = "") -> str:
    """
    Creates a professional HR-style email with polite tone.
    """

    response = tone_chain.invoke(
        {"purpose": purpose, "recipient": recipient, "details": details}
    )
    return response.content if hasattr(response, "content") else str(response)
