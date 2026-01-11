import csv
from datetime import date
from models.operation import Operation, Category

def save_operation(operation: Operation):
    """
    Сохраняет операцию, созданную при заполнении формы.

    operation: созданная операция
    """
    try:
        with open('data/operations.csv', "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                operation.category.is_spending,
                operation.amount,
                operation.category.name,
                operation.date.isoformat(),
                operation.comment
            ])

    except Exception as e:
        print(f"Ошибка при сохранении: {e}")

def load_operations():
    """
    Выгружаем операции из .csv и создаем строки для таблицы
    """
    operations = []

    try:
        with open('data/operations.csv', "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    category = Category(
                        name=row["category"],
                        is_spending=row["is_spending"] == "True"
                    )

                    operation = Operation(
                        amount=float(row["amount"]),
                        category=category,
                        date=date.fromisoformat(row["date"]),
                        comment=row["comment"]
                    )

                    operations.append(operation)

                except Exception as e_row:
                    print(f"Ошибка при чтении строки {row}: {e_row}")

    except FileNotFoundError:
        print(f"Файл {'data/operations.csv'} не найден.")
        
    except Exception as e_file:
        print(f"Ошибка при загрузке файла {'data/operations.csv'}: {e_file}")

    return operations