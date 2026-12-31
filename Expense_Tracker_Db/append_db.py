import psycopg
from database.queries import *

def get_conn():
    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname="expense_tracker",
        user="postgres",
        password="Your_Postgres_Password"
    )

def show_all_expenses():
    with get_conn() as conn:
        with conn.cursor() as cursor:
            cursor.execute(Show_all)
            result=cursor.fetchall()

    return result

def total_exp():
    with get_conn() as conn:
        with conn.cursor() as cursor:
            cursor.execute(total_expense)
            result=cursor.fetchone()

    return result[0] if result[0] is not None else 0


def sum_by_cat():
    with get_conn() as conn:
        with conn.cursor() as cursor:
            cursor.execute(sum_by_category)
            result=cursor.fetchall()
    return result

def insert_to_db(title , category , amount , expense_date):
    with get_conn() as conn:
        with conn.cursor() as cursor:
            cursor.execute(Insert_Expense,(title , amount ,category, expense_date))
            conn.commit()

    print("Successfully Added")

def select_category(category):
    with get_conn() as conn:
        with conn.cursor() as cursor:
            cursor.execute(select_by_category,(category,))
            result=cursor.fetchone()

    
    return result



