# Вариант 5
KEYWORDS = {
    "если", "иначе", "пока", "возврат", "функция",
    "истина", "ложь", "программа"
}

SEPARATORS = set("(){}[],;:")

SINGLE_OPS = set("+-*/%=<>!")

DOUBLE_OPS = {
    "==", "!=", "<=", ">=", "+=", "-=",
    "&&", "||", "++", "**", ".."
}


class Token:
    def __init__(self, token_type, value, line, col):
        self.type = token_type
        self.value = value
        self.line = line
        self.col = col

    def __repr__(self):
        return f"{self.type}({self.value!r}) [{self.line}:{self.col}]"
