# Вариант 5
from lexer import Lexer, LexError


def run_positive_tests():
    print("Позитивные тесты\n")
    cases = [
        ("Степень **", "y = x ** 2;"),
        ("Диапазон целых 1..5", "r = 1..5;"),
        ("Диапазон вещественных 1.5..3.5", "r = 1.5..3.5;"),
        ("Три звездочки *** -> ** и *", "a = b *** c;"),
        ("Шестнадцатеричное и двоичное", "a = 0x1F + 0b1010;"),
        ("Экспонента и строка", 's = "привет\\n"; eps = 1e-5;'),
        ("Комментарии // и /* */", "x = 10; /* блок */ // строка\ny = 20;"),
    ]

    for title, src in cases:
        tokens = Lexer(src).tokenize()
        short = [f"{t.type}({t.value!r})" for t in tokens if t.type != "EOF"]
        print(f"[OK] {title}: {src!r}")
        print("    ->", ", ".join(short))


def run_negative_tests():
    print("\nНегативные тесты\n")
    bad_cases = [
        ("Одинокая точка после идентификатора", "счёт."),
        ("Две точки в одном числе 1.5.", "x = 1.5.;"),
        ("Две точки в числе 1.5.2", "x = 1.5.2;"),
        ("Префикс 0x без цифр", "x = 0x;"),
        ("Экспонента без цифр", "x = 2.5e+;"),
        ("Незакрытая строка", 's = "текст;'),
        ("Незакрытый блочный комментарий", "x = 1; /* комментарий"),
        ("Недопустимый символ @", "x = @y;"),
    ]

    for title, src in bad_cases:
        try:
            Lexer(src).tokenize()
            print(f"[FAIL] Ошибка НЕ поймана для: {title} ({src!r})")
        except LexError as err:
            print(f"[OK] {title}: {err}")


if __name__ == "__main__":
    run_positive_tests()
    run_negative_tests()
