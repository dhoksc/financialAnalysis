from datetime import date

class Category:       
    def __init__(self, name: str, is_spending: bool = True):
        self.name = name
        self.is_spending = is_spending

class Operation:
    def __init__(
        self,
        amount: float,
        category: Category,
        date: date,
        comment: str = ""
    ):
        self.amount = amount
        self.category = category
        self.date = date
        self.comment = comment