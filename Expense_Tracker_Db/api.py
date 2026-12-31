from fastapi import FastAPI,HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from datetime import date

from expense_tracker import *

app=FastAPI(title="Expense Tracker API")

class ExpenseCreate(BaseModel):
    title:str
    category:str
    amount:float
    expense_date:date

@app.get("/",response_class=HTMLResponse)
def serve_ui():
    with open("index.html","r",encoding="utf-8") as f:
        return f.read()


@app.get("/expenses")
def api_show_all():
    row=show_all()
    return[
        {
            "id":r[0],
            "title":r[1],
            "amount":r[2],
            "category":r[3],
            "date":str(r[4]),

        }
        for r in row
    ]

@app.get("/expenses/total")
def api_get_total():
    total=get_total_expense()
    return {"total":float(total) if total else 0.0}

@app.get("/expenses/summary")
def api_summarize():
    rows = summarize_by_category()
    return [{"category": r[0], "total": float(r[1])} for r in rows]


@app.get("/expenses/category/{category}")
def api_get_by_category(category: str):
    result = select_category(category)
    if not result:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"category": result[0], "total": float(result[1])}


@app.post("/expenses")
def api_insert(expense: ExpenseCreate):
    insert_to_db(
        expense.title,
        expense.category,
        expense.amount,
        str(expense.expense_date),
    )
    return {"message": "Expense added successfully"}