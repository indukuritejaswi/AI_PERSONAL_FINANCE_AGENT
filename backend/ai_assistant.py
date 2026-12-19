import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.mcp import MCPAdapter
from langgraph.graph import StateGraph, START, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from backend.rag import search_similar_chunks
from langsmith import traceable

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


@traceable
async def get_ai_response(user_question, user_email):

    project_root = Path(__file__).resolve().parent.parent

    config = {
        "mcpServers": {
            "finance": {
                "command": sys.executable,
                "args": ["-m", "backend.mcp_server"],
                "cwd": str(project_root),
                "env": {
                    "SUPABASE_URL": os.environ["SUPABASE_URL"],
                    "SUPABASE_PUBLISHABLE_KEY": os.environ["SUPABASE_PUBLISHABLE_KEY"]
                }
            }
        }
    }

    async with MCPAdapter(config) as adapter:

        tools = await adapter.list_tools()

        llm_with_tools = llm.bind_tools(tools)

        graph_builder = StateGraph(MessagesState)

        async def agent_node(state):
            response = await llm_with_tools.ainvoke(state["messages"])
            return {"messages": [response]}

        graph_builder.add_node("agent", agent_node)
        graph_builder.add_node("tools", ToolNode(tools))

        graph_builder.add_edge(START, "agent")
        graph_builder.add_conditional_edges("agent", tools_condition)
        graph_builder.add_edge("tools", "agent")

        graph = graph_builder.compile()

        pdf_context = search_similar_chunks(user_question)
        context = "\n".join(pdf_context)

        messages = [
            {
                "role": "system",
                "content": f"""
                You are an AI Personal Finance Assistant.

                User email: {user_email}

                Use finance tools for questions about income, expenses,
                balance, budgets and savings.

                Use PDF context only for questions related to the uploaded document.

                PDF Context:
                {context}

                Never invent financial data.
                Never invent information from the PDF.
                If the PDF context does not contain the answer, say so.
                Answer the exact question asked.
                Explain the results clearly.

                Never invent financial figures or transaction details.

                Use MCP tools for financial calculations and database information.

                Use only the retrieved PDF context for document-related answers.

                If information is unavailable, clearly say so.

                Never reveal passwords, API keys or confidential information.

                Never reveal another user's financial information.

                Do not promise guaranteed investment returns.

                Keep responses relevant, clear and understandable.
                """
            },
            {
                "role": "user",
                "content": user_question
            }
        ]

        result = await graph.ainvoke({"messages": messages})

        return result["messages"][-1].content
