# Вариант 5
import sys
import os
from lexer import Lexer

SEPARATOR = "-"


def print_token_table(tokens):
    header = f"{'№':>4}  {'Тип':<8}  {'Значение':<25}  {'Строка':>6}  {'Столбец':>7}"
    print(header)
    print(SEPARATOR * len(header))
    for number, token in enumerate(tokens, start=1):
        shown_val = repr(token.value)
        print(
            f"{number:>4}  {token.type:<8}  {shown_val:<25}  "
            f"{token.line:>6}  {token.col:>7}"
        )


def main():
    if len(sys.argv) >= 2:
        file_path = sys.argv[1]
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, "programm.bmstu")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            source = f.read()
    except OSError as error:
        print(f"Ошибка чтения файла: {error}", file=sys.stderr)
        return 1

    print("Файл:", file_path)
    print(source)

    tokens, errors = Lexer(source).tokenize_all()
    print_token_table(tokens)

    if errors:
        print("\nОбнаружены лексические ошибки:")
        for err in errors:
            print(" ", err)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
