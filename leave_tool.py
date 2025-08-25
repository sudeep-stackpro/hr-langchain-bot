import ast
from pydantic import BaseModel
from langchain.tools import tool


class LeaveRequestSchema(BaseModel):
    employee_name: str
    reason: str
    from_date: str
    to_date: str


@tool("leave_request_tool")
def leave_request_tool(data):
    """
    data: dictionary or string representation of a dictionary
    """
    if isinstance(data, str):
        try:
            data = ast.literal_eval(data)
        except Exception as e:
            return {"error": f"Failed to parse input string to dict: {e}"}
    parsed_data = LeaveRequestSchema(**data)
    return {
        "employee_name": parsed_data.employee_name,
        "reason": parsed_data.reason,
        "from_date": parsed_data.from_date,
        "to_date": parsed_data.to_date,
    }
