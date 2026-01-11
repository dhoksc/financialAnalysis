import pandas as pd
import matplotlib.pyplot as plt

def calculate_summary(operations):
    """
    Вывод сумм расходов, доходов и баланса

    operations: Финансовые операции
    """

    total_income = 0
    total_expenses = 0

    try:
        for op in operations:
            try:
                if op.category.is_spending:
                    total_expenses += abs(op.amount)
                else:
                    total_income += op.amount
            except Exception as e_op:
                print(f"Ошибка при обработке операции {op}: {e_op}")

        balance = total_income - total_expenses

        return {
            "income": total_income,
            "spending": total_expenses,
            "balance": balance
        }

    except Exception as e_summary:
        print(f"Ошибка: {e_summary}")
        return {
            "income": 0,
            "spending": 0,
            "balance": 0
        }


def spending_by_category():
    """
    Вывод сумм расходов по категориям
    """

    df = pd.read_csv("data/operations.csv")

    expenses_df = df[df["is_spending"] == True]

    result = (
        expenses_df
        .groupby("category")["amount"]
        .sum()
        .abs()
    )

    return result

def summary_by_period(start_date, end_date):
    """
    Вывод сумм расходов по заданному периоду

    start_date: начало периода
    end_date: конец периода
    """

    df = pd.read_csv("data/operations.csv")
    df["date"] = pd.to_datetime(df["date"])

    period_df = df[
        (df["date"] >= start_date) &
        (df["date"] <= end_date)
    ]

    income = period_df[period_df["is_spending"] == False]["amount"].sum()
    expenses = period_df[period_df["is_spending"] == True]["amount"].abs().sum()

    return {
        "income": income,
        "expenses": expenses
    }

def plot_spending_by_category():
    """
    Вывод сумм расходов по категориям
    """
        
    df = pd.read_csv("data/operations.csv")
    spending_df = df[df["is_spending"]==True]

    category_sums = spending_df.groupby("category")["amount"].sum().abs()

    plt.figure(figsize=(7,7))
    category_sums.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Расходы по категориям")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

def plot_top_expenses(top_n=5):
    """
    Вывод самых больших расходов

    top_n: Количество (по умолчанию 5)
    """

    df = pd.read_csv("data/operations.csv")
    spending_df = df[df["is_spending"]==True]

    top = spending_df.sort_values("amount")[:top_n]

    plt.figure(figsize=(10,5))
    plt.barh(top["category"] + " " + top["comment"], top["amount"].abs(), color="coral")
    plt.title(f"ТОП-{top_n} расходов")
    plt.xlabel("Сумма")
    plt.ylabel("Категория / Комментарий")
    plt.tight_layout()
    plt.show()