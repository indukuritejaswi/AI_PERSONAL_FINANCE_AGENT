from fastmcp import FastMCP
from backend.database import supabase

mcp = FastMCP("Personal Finance MCP Server")


@mcp.tool()
def get_income(user_email: str, source: str = "", start_date: str = "", end_date: str = ""):

    query = (
        supabase.table("income")
        .select("*")
        .eq("user_email", user_email)
    )

    if source:
        query = query.eq("source", source)

    if start_date:
        query = query.gte("income_date", start_date)

    if end_date:
        query = query.lte("income_date", end_date)

    result = query.execute()

    return result.data


@mcp.tool()
def get_expenses(user_email: str, category: str = "", start_date: str = "", end_date: str = ""):

    query = (
        supabase.table("expenses")
        .select("*")
        .eq("user_email", user_email)
    )

    if category:
        query = query.eq("category", category)

    if start_date:
        query = query.gte("expense_date", start_date)

    if end_date:
        query = query.lte("expense_date", end_date)

    result = query.execute()

    return result.data

@mcp.tool()
def get_balance(user_email: str):

    income_result = (
        supabase.table("income")
        .select("amount")
        .eq("user_email", user_email)
        .execute()
    )

    expense_result = (
        supabase.table("expenses")
        .select("amount")
        .eq("user_email", user_email)
        .execute()
    )

    total_income = sum(float(item["amount"]) for item in income_result.data)
    total_expenses = sum(float(item["amount"]) for item in expense_result.data)

    balance = total_income - total_expenses

    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": balance
    }

@mcp.tool()
def get_budget(user_email: str, category: str = "", period: str = ""):

    query = (
        supabase.table("budgets")
        .select("*")
        .eq("user_email", user_email)
    )

    if category:
        query = query.eq("category", category)

    if period:
        query = query.eq("period", period)

    result = query.execute()

    return result.data

@mcp.tool()
def get_savings(user_email: str, goal_name: str = ""):

    query = (
        supabase.table("savings")
        .select("*")
        .eq("user_email", user_email)
    )

    if goal_name:
        query = query.eq("goal_name", goal_name)

    result = query.execute()

    return result.data

if __name__ == "__main__":
    mcp.run()