# Вариант 5
import re

#1
text_dates = "Зачет 25.12.26, экзамен 14.01.2027, а неверные даты: 39.15.2026 и 5.1.26."
pattern_date = r"\b(?:0[1-9]|[12]\d|3[01])\.(?:0[1-9]|1[0-2])\.(?:\d{4}|\d{2})\b"
print("1) Даты (дд.мм.гг или дд.мм.гггг):")
print("  Текст:", text_dates)
print("  Найдено:", re.findall(pattern_date, text_dates))
print()
#2

text_time = "Пара начинается в 08:30, перерыв в 10.05, конец в 17:45 (не время: 25:10, 12:75)."
pattern_time = r"\b(?:[01]\d|2[0-3])[:.][0-5]\d\b"
print("2) Время (чч.мм или чч:мм):")
print("  Текст:", text_time)
print("  Найдено:", re.findall(pattern_time, text_time))
print()

#3
samples_int = ["42", "-15", "+108", "0", "3.14", "12a", "--5"]
pattern_int = r"[-+]?\d+"
valid_ints = []
for s in samples_int:
    if re.fullmatch(pattern_int, s):
        valid_ints.append(s)
print("3) Проверка строк на целое число (со знаком и без):")
print("  Строки:", samples_int)
print("  Подходят:", valid_ints)
print()

#4
samples_float = ["12", "-7", "+3.14", "-0.5", ".75", "-.25", "10.", ".", "+-", "abc"]
pattern_float = r"[-+]?(?:\d+\.\d*|\.\d+|\d+)"
valid_floats = []
for s in samples_float:
    if re.fullmatch(pattern_float, s):
        valid_floats.append(s)
print("4) Проверка строк на вещественное число:")
print("  Строки:", samples_float)
print("  Подходят:", valid_floats)
print()

#5
text_nat = "Группа ИУ5-12Б, аудитория 305а, вариант 5, тест0 и число 007."
pattern_nat = r"(?<!\d)[1-9]\d*"
print("5) Натуральные числа (даже внутри букв):")
print("  Текст:", text_nat)
print("  Найдено:", re.findall(pattern_nat, text_nat))
print()

#6
text_caps = "Пример аааБББввв, МГТУ им. Баумана, testABCdef и просто ПРИВЕТ."
pattern_caps = r"[А-ЯЁA-Z]{2,}"
print("6) Подстроки КАПСОМ (от 2 заглавных букв, включая внутри слов):")
print("  Текст:", text_caps)
print("  Найдено:", re.findall(pattern_caps, text_caps))
print()

#7
text_ru_digit = "Вариант5 лаба_09 дом12а test123 7этаж курс2026 и просто слово."
pattern_ru_digit = r"\b\w*[А-Яа-яЁё]\w*\d\w*\b"
print("7) Слова с русской буквой и цифрой после неё:")
print("  Текст:", text_ru_digit)
print("  Найдено:", re.findall(pattern_ru_digit, text_ru_digit))
print()

#8
text_capital = "Сегодня мы изучаем Python и модуль re в Москве, в МГТУ."
pattern_capital = r"\b[А-ЯЁA-Z][А-Яа-яЁёA-Za-z0-9_]*"
print("8) Слова с большой русской или латинской буквы:")
print("  Текст:", text_capital)
print("  Найдено:", re.findall(pattern_capital, text_capital))
print()

#9
text_vowel = "Осень, яблоко, арбуз, университет, Python, apple, orange, груша, эхо."
pattern_vowel = r"\b[АЕЁИОУЫЭЮЯаеёиоуыэюяAEIOUYaeiouy][А-Яа-яЁёA-Za-z0-9_]*"
print("9) Слова, начинающиеся на гласную букву:")
print("  Текст:", text_vowel)
print("  Найдено:", re.findall(pattern_vowel, text_vowel))
