from database.append_db import *

def show_all():
    return show_all_expenses()

def get_total_expense():
    return total_exp()

def summarize_by_category():
    return sum_by_cat()

def insert_db():
    title=input("Enter Title: ")
    amount=int(input("Enter Amount: "))
    category=input("Enter Category: ")
    expense_date=input("Enter Date: ")

    insert_to_db(title , category , amount , expense_date)

def get_by_category():
    print("Select Category: You have (Utilities , Food ,Entertainment , Transport)")
    category=input("Enter Category: ")
    result=select_category(category)

    if result:
        print(f"Category: {result[0]} , Total: {result[1]}")

    else:
        print("Category Not Found")


if __name__=="__main__":
    print(summarize_by_category())

