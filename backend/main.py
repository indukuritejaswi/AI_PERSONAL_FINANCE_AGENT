
from fastapi import FastAPI, UploadFile, File, HTTPException


from backend.database import supabase
from backend.rag import process_pdf
from backend.guardrails_config import validate_question, validate_response
from prometheus_fastapi_instrumentator import Instrumentator
from backend.rag import check_memory

app = FastAPI()
check_memory("FastAPI startup")

Instrumentator().instrument(app).expose(app)

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    pdf_content = await file.read()

    if len(pdf_content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF size must be less than 10 MB"
        )

    total_chunks = process_pdf(pdf_content)

    return {
        "message": "PDF processed successfully",
        "filename": file.filename,
        "total_chunks": total_chunks
    }


@app.post("/ai_assistant")
async def ai_assistant(user_data: dict):

    from backend.ai_assistant import get_ai_response
    user_question = user_data["question"]
    user_email = user_data["user_email"]

    if not validate_question(user_question):
        raise HTTPException(status_code=400, detail="Invalid question")

    answer = await get_ai_response(user_question, user_email)

    if not validate_response(answer):
        raise HTTPException(status_code=500, detail="AI response failed validation")

    return {"answer": answer}


@app.post("/AddSavings")
def AddSavings__(savings_data: dict):
    res = supabase.table("savings").insert(savings_data).execute()

    if res.data:
        return {"message": "Savings goal added successfully"}
    else:
        return {"message": "Failed to add savings goal"}


@app.get("/GetSavings/{user_email}")
def GetSavings__(user_email: str):
    res = (
        supabase.table("savings")
        .select("*")
        .eq("user_email", user_email)
        .execute()
    )
    return res.data


@app.put("/UpdateSavings/{savings_id}")
def UpdateSavings__(savings_id: str, updated_data: dict):
    res = (
        supabase.table("savings")
        .update(updated_data)
        .eq("id", savings_id)
        .execute()
    )

    if res.data:
        return {"message": "Savings goal updated successfully"}
    else:
        return {"message": "Failed to update savings goal"}


@app.delete("/DeleteSavings/{savings_id}")
def DeleteSavings__(savings_id: str):
    res = (
        supabase.table("savings")
        .delete()
        .eq("id", savings_id)
        .execute()
    )

    if res.data:
        return {"message": "Savings goal deleted successfully"}
    else:
        return {"message": "Failed to delete savings goal"}


@app.post("/AddBudget")
def AddBudget__(budget_data: dict):
    res = supabase.table("budgets").insert(budget_data).execute()

    if res.data:
        return {"message": "Budget added successfully"}
    else:
        return {"message": "Failed to add budget"}


@app.get("/GetBudget/{user_email}")
def GetBudget__(user_email: str):
    res = (
        supabase.table("budgets")
        .select("*")
        .eq("user_email", user_email)
        .execute()
    )
    return res.data


@app.put("/UpdateBudget/{budget_id}")
def UpdateBudget__(budget_id: str, updated_data: dict):
    res = (
        supabase.table("budgets")
        .update(updated_data)
        .eq("id", budget_id)
        .execute()
    )

    if res.data:
        return {"message": "Budget updated successfully"}
    else:
        return {"message": "Failed to update budget"}


@app.delete("/DeleteBudget/{budget_id}")
def DeleteBudget__(budget_id: str):
    res = (
        supabase.table("budgets")
        .delete()
        .eq("id", budget_id)
        .execute()
    )

    if res.data:
        return {"message": "Budget deleted successfully"}
    else:
        return {"message": "Failed to delete budget"}


@app.post("/AddExpense")
def AddExpense__(expense_data: dict):
    res = (
        supabase.table("expenses")
        .insert(expense_data)
        .execute()
    )

    if res.data:
        return {"message": "Expense added successfully"}
    else:
        return {"message": "Failed to add expense"}


@app.get("/GetExpense/{user_email}")
def GetExpense__(user_email: str):
    res = (
        supabase.table("expenses")
        .select("*")
        .eq("user_email", user_email)
        .execute()
    )

    return res.data


@app.put("/UpdateExpense/{expense_id}")
def UpdateExpense__(expense_id: str, updated_data: dict):
    res = (
        supabase.table("expenses")
        .update(updated_data)
        .eq("id", expense_id)
        .execute()
    )

    if res.data:
        return {"message": "Expense updated successfully"}
    else:
        return {"message": "Failed to update expense"}


@app.delete("/DeleteExpense/{expense_id}")
def DeleteExpense__(expense_id: str):
    res = (
        supabase.table("expenses")
        .delete()
        .eq("id", expense_id)
        .execute()
    )

    if res.data:
        return {"message": "Expense deleted successfully"}
    else:
        return {"message": "Failed to delete expense"}


@app.post("/AddIncome")
def AddIncome__(incoming_data_from_addincome_form: dict):
    res_from_table = (
        supabase.table("income")
        .insert(incoming_data_from_addincome_form)
        .execute()
    )

    if res_from_table.data:
        return {"message": "Income added successfully"}
    else:
        return {"message": "Failed to add income"}


@app.get("/GetIncome/{user_email}")
def GetIncome__(user_email: str):
    res_from_table = (
        supabase.table("income")
        .select("*")
        .eq("user_email", user_email)
        .execute()
    )

    return res_from_table.data


@app.put("/UpdateIncome/{income_id}")
def UpdateIncome__(income_id: str, updated_data: dict):
    res_from_table = (
        supabase.table("income")
        .update(updated_data)
        .eq("id", income_id)
        .execute()
    )

    if res_from_table.data:
        return {"message": "Income updated successfully"}
    else:
        return {"message": "Failed to update income"}


@app.delete("/DeleteIncome/{income_id}")
def DeleteIncome__(income_id: str):
    res_from_table = (
        supabase.table("income")
        .delete()
        .eq("id", income_id)
        .execute()
    )

    if res_from_table.data:
        return {"message": "Income deleted successfully"}
    else:
        return {"message": "Failed to delete income"}


@app.post("/login")
def login__(incoming_data_from_login_form: dict):
    matched_row_from_table = (
        supabase.table("profiles")
        .select("name, email")
        .eq("email", incoming_data_from_login_form["email"])
        .eq("password", incoming_data_from_login_form["password"])
        .execute()
    )

    list__ = matched_row_from_table.data

    if list__:
        return {
            "message": "login successful",
            "user": list__[0]["name"],
            "email": list__[0]["email"]
        }
    else:
        return {
            "message": "invalid email or password"
        }


@app.post("/registration")
def reg(incoming_data_from_reg_form: dict):
    res_from_table = (
        supabase.table("profiles")
        .insert(incoming_data_from_reg_form)
        .execute()
    )

    if res_from_table.data:
        return {"message": "successfully registered"}
    else:
        return {"message": "registration failed"}
