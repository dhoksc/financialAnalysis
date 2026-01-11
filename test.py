import unittest
from datetime import date
from models.operation import Category, Operation
from functions.analysis import calculate_summary

class TestFinancialPlanner(unittest.TestCase):

    def test_category_creation(self):
        cat = Category("Еда", is_spending=True)
        self.assertEqual(cat.name, "Еда")
        self.assertTrue(cat.is_spending)

        income_cat = Category("Зарплата", is_spending=False)
        self.assertFalse(income_cat.is_spending)

    def test_operation_creation(self):
        cat = Category("Еда", is_spending=True)
        op = Operation(amount=-350, category=cat, date=date(2026, 1, 5), comment="Обед")
        self.assertEqual(op.amount, -350)
        self.assertEqual(op.category.name, "Еда")
        self.assertEqual(op.comment, "Обед")
        self.assertEqual(op.date, date(2026,1,5))

    def test_calculate_summary(self):
        cat_income = Category("Зарплата", is_spending=False)
        cat_food = Category("Еда", is_spending=True)

        operations = [
            Operation(amount=50000, category=cat_income, date=date.today()),
            Operation(amount=-350, category=cat_food, date=date.today()),
            Operation(amount=-650, category=cat_food, date=date.today()),
        ]

        summary = calculate_summary(operations)

        self.assertEqual(summary["income"], 50000)
        self.assertEqual(summary["spending"], 1000)  # 350+650
        self.assertEqual(summary["balance"], 49000)  # 50000-1000

if __name__ == "__main__":
    unittest.main()