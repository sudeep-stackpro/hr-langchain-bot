import sqlite3
from langchain.tools import tool


@tool("leave_balance_tool")
def leave_balance_tool(employee_id: str) -> str:
    """
    Queries the HR leave balance database for the given employee ID and returns available leaves.
    """

    conn = sqlite3.connect("hr_database.db")
    cursor = conn.cursor()
    try:
        cursor.execute(
            "SELECT leave_balance FROM leave_balances WHERE employee_id = ?",
            (employee_id.strip(),),
        )
        row = cursor.fetchone()
        if row:
            balance = row[0]
            return f"Employee {employee_id} has {balance} leave days remaining."
        else:
            return f"No leave balance record found for employee ID: {employee_id}."
    except Exception as e:
        return f"Error fetching leave balance"
    finally:
        conn.close()
