import re

def validate_category(category: str) -> bool:
    """
    Проверка верно введенной строки для категории. Позволяем только цифры, слова и дефис.
    """
    pattern = r"^[\w\s\-]+$"
    return bool(re.match(pattern, category))

def validate_comment(comment: str) -> bool:
    """
    Проверка верно введенной строки для комментария. Позволяем цифры, слова, базовые символы и ограничиваем длину до 100 символов.
    """
    pattern = r"^[\w\s.,!?:;'-]{0,100}$"
    return bool(re.match(pattern, comment))