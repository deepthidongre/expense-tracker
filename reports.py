import pandas as pd
from db import get_connection

def load_expenses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT amount, category, description, expense_date FROM expenses")
    rows = cursor.fetchall()
    conn.close()

    df = pd.DataFrame(rows)
    if not df.empty:
        df["amount"] = df["amount"].astype(float)
        df['expense_date'] = pd.to_datetime(df['expense_date'])          
    return df

def category_report():
    df = load_expenses()
    if df.empty:
        print("No expenses to show")
        return
    
    totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    print("=====Spending by category=====")
    print(totals)


def monthly_report():
    df = load_expenses()
    if df.empty:
        print("No expenses to show")
        return

    df["month"] = df["expense_date"].dt.strftime("%Y-%m")
    totals = df.groupby("month")["amount"].sum()
    print("=====Spending by month=====")
    print(totals)

if __name__ == "__main__":
    category_report()
    print("==================")
    monthly_report()