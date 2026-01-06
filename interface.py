import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from analysis import calculate_summary
from models import Category, Operation
from storage import save_operation, load_operations
from analysis import spending_by_category
import pandas as pd
from analysis import summary_by_period
from tkinter import messagebox
from analysis import plot_spending_by_category, plot_top_expenses
from utils import validate_category, validate_comment

class FinanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Финансовый планер")
        self.root.geometry("700x500")

        self.create_widgets()
        self.refresh_table()

    def create_widgets(self):
        ttk.Label(self.root, text="Сумма:").pack(pady=5)
        self.amount_entry = ttk.Entry(self.root)
        self.amount_entry.pack(fill="x", padx=10)

        ttk.Label(self.root, text="Категория:").pack(pady=5)
        self.category_entry = ttk.Entry(self.root)
        self.category_entry.pack(fill="x", padx=10)

        self.is_spending_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            self.root,
            text="Расход",
            variable=self.is_spending_var
        ).pack(pady=5)

        ttk.Label(self.root, text="Комментарий:").pack(pady=5)
        self.comment_entry = ttk.Entry(self.root)
        self.comment_entry.pack(fill="x", padx=10)

        tk.Button(
            self.root,
            text="Добавить",
            command=self.add_operation,
            bg="lightgreen"
        ).pack(fill="x", padx=10, pady=5)

        tk.Button(
            self.root,
            text="Удалить",
            command=self.delete_operation,
            bg="lightcoral"
        ).pack(fill="x", padx=10, pady=5)

        tk.Button(
            self.root,
            text="Очистить поля",
            command=self.clear_fields
        ).pack(fill="x", padx=10, pady=5)
        tk.Button(
            self.root,
            text="Посчитать баланс",
            command=self.show_summary,
            bg="khaki"
        ).pack(fill="x", padx=10, pady=5)
        tk.Button(
            self.root,
            text="Расходы по категориям",
            command=self.show_spending_by_category,
            bg="lightblue"
        ).pack(fill="x", padx=10, pady=5)

        ttk.Label(self.root, text="Дата начала (YYYY-MM-DD):").pack(pady=(10, 0))
        self.start_date_entry = ttk.Entry(self.root)
        self.start_date_entry.pack(fill="x", padx=10)

        ttk.Label(self.root, text="Дата конца (YYYY-MM-DD):").pack(pady=(5, 0))
        self.end_date_entry = ttk.Entry(self.root)
        self.end_date_entry.pack(fill="x", padx=10)
        tk.Button(
            self.root,
            text="Анализ за период",
            command=self.show_summary_by_period,
            bg="khaki"
        ).pack(fill="x", padx=10, pady=5)

        tk.Button(self.root, text="Круговая диаграмма расходов", command=plot_spending_by_category, bg="lightgreen").pack(fill="x", padx=10, pady=5)
        tk.Button(self.root, text="ТОП расходов", command=lambda: plot_top_expenses(5), bg="lightcoral").pack(fill="x", padx=10, pady=5)


        self.summary_label = ttk.Label(self.root, text="")
        self.summary_label.pack(pady=10)


        self.table = ttk.Treeview(
            self.root,
            columns=("date", "category", "amount", "type", "comment"),
            show="headings"
        )

        self.table.heading("date", text="Дата")
        self.table.heading("category", text="Категория")
        self.table.heading("amount", text="Сумма")
        self.table.heading("type", text="Тип")
        self.table.heading("comment", text="Комментарий")

        self.table.pack(fill="both", expand=True, padx=10, pady=10)

    def clear_fields(self):
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.comment_entry.delete(0, tk.END)
        self.is_spending_var.set(True)

    def refresh_table(self):
        for row in self.table.get_children():
            self.table.delete(row)

        for op in load_operations():
            operation_type = "Расход" if op.category.is_spending else "Доход"
            self.table.insert(
                "",
                "end",
                values=(
                    op.date,
                    op.category.name,
                    op.amount,
                    operation_type,
                    op.comment
                )
            )

    def add_operation(self):
        try:
            amount = float(self.amount_entry.get())
        except ValueError:
            messagebox.showwarning("Ошибка", "Сумма должна быть числом")
            return

        category_name = self.category_entry.get()
        if not category_name:
            messagebox.showwarning("Ошибка", "Введите категорию")
            return

        # Проверка через регулярные выражения
        if not validate_category(category_name):
            messagebox.showwarning("Ошибка", "Категория содержит недопустимые символы")
            return

        comment_text = self.comment_entry.get()
        if not validate_comment(comment_text):
            messagebox.showwarning("Ошибка", "Комментарий содержит недопустимые символы или слишком длинный")
            return

        is_spending = self.is_spending_var.get()
        if is_spending:
            amount = -abs(amount)
        else:
            amount = abs(amount)

        category = Category(name=category_name, is_spending=is_spending)

        operation = Operation(
            amount=amount,
            category=category,
            date=date.today(),
            comment=comment_text
        )

        save_operation(operation)
        self.refresh_table()
        self.clear_fields()

    def delete_operation(self):
        selected = self.table.focus()
        if not selected:
            messagebox.showwarning("Ошибка", "Выберите операцию для удаления")
            return

        index = self.table.index(selected)

        operations = load_operations()
        operations.pop(index)

        from functions.storage import FILE_PATH
        import csv

        with open(FILE_PATH, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["is_spending", "amount", "category", "date", "comment"])

            for op in operations:
                writer.writerow([
                    op.category.is_spending,
                    op.amount,
                    op.category.name,
                    op.date.isoformat(),
                    op.comment
                ])

        self.refresh_table()

    def show_summary(self):
        operations = load_operations()
        summary = calculate_summary(operations)

        text = (
            f"Баланс: {summary['balance']}\n"
            f"Доходы: {summary['income']}\n"
            f"Расходы: {summary['spending']}"
        )

        self.summary_label.config(text=text)

    def show_spending_by_category(self):
        result = spending_by_category()

        text = "Расходы по категориям:\n"
        for category, amount in result.items():
            text += f"{category}: {amount}\n"

        self.summary_label.config(text=text)

    def show_summary_by_period(self):
        try:
            start = pd.to_datetime(self.start_date_entry.get())
            end = pd.to_datetime(self.end_date_entry.get())
        except Exception:
            messagebox.showwarning("Ошибка", "Неверный формат даты")
            return

        result = summary_by_period(start, end)

        text = (
            f"Анализ за период:\n"
            f"Доходы: {result['income']}\n"
            f"Расходы: {result['spending']}"
        )

        self.summary_label.config(text=text)