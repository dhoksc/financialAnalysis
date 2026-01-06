import re

def validate_category(category: str) -> bool:
    pattern = r"^[\w\s\-]+$"
    return bool(re.match(pattern, category))

def validate_comment(comment: str) -> bool:
    pattern = r"^[\w\s.,!?:;'-]{0,100}$"
    return bool(re.match(pattern, comment))