Insert_Expense="""
    Insert into expenses (title , amount , category , expense_date)
    values (%s ,%s ,%s ,%s)
"""

Show_all="""
    Select * from expenses
    order by expense_date desc
"""

total_expense="""
    select coalesce(sum(amount),0)
    from expenses
"""

sum_by_category="""
    select category , sum(amount) as total
    from expenses
    group by category
    order by total desc
"""

select_by_category="""
    select category , sum(amount) as total
    from expenses
    where category=(%s)
    group by category
"""