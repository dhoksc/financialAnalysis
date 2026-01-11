from datetime import date

class Category:
    """
    Класс для описания категории доходов/расходов.

    name: Название категории
    is_spending: Определить если операция является расходом/доходом
    """
        
    def __init__(self, name: str, is_spending: bool = True):
        self.name = name
        self.is_spending = is_spending

class Operation:
    """
    Класс для описания финансовой операции.

    amount: Сумма операции
    category: Категория операции
    date: Дата операции
    comment: Комментарий к операции (по обязательно)
    """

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