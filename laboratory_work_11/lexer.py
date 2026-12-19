# Вариант 5
from tokens import KW, ID, INT, FLOAT, STR, OP, SEP, EOF, KEYWORDS


class Token:
    def __init__(self, kind, value, line, col):
        self.kind = kind
        self.value = value
        self.line = line
        self.col = col

    def __repr__(self):
        return f"{self.kind}:{self.value!r}@{self.line}:{self.col}"


class LexError(Exception):
    def __init__(self, msg, line, col):
        super().__init__(msg)
        self.msg = msg
        self.line = line
        self.col = col

    def where(self):
        return f"[{self.line}:{self.col}]"

    def __str__(self):
        return f"LexError {self.where()}: {self.msg}"


TWO_OPS = {"==", "!=", "<=", ">=", "&&", "||", "+=", "-=", "**", ".."}
SINGLES = set("+-*/%=<>!(){};:,")
PUNCT = set(";:,{}")


def tokenize(src):
    toks = []
    i = 0
    n = len(src)
    line = 1
    col = 1

    def adv(k=1):
        nonlocal i, line, col
        for _ in range(k):
            if i < n and src[i] == "\n":
                line += 1
                col = 1
            else:
                col += 1
            i += 1

    while i < n:
        c = src[i]

        if c in " \t\r\n":
            adv()
            continue

        if c == "#" or (c == "/" and i + 1 < n and src[i + 1] == "/"):
            while i < n and src[i] != "\n":
                adv()
            continue

        if c.isdigit():
            sl, sc = line, col

            if c == "0" and i + 1 < n and src[i + 1] in "xX":
                adv(2)
                d0 = i
                while i < n and src[i] in "0123456789abcdefABCDEF":
                    adv()
                if i == d0:
                    raise LexError("ожидалась шестнадцатеричная цифра", line, col)
                if i < n and (src[i].isalnum() or src[i] == "_"):
                    raise LexError("недопустимый литерал", line, col)
                toks.append(Token(INT, str(int(src[d0:i], 16)), sl, sc))
                continue

            if c == "0" and i + 1 < n and src[i + 1] in "bB":
                adv(2)
                d0 = i
                while i < n and src[i] in "01":
                    adv()
                if i == d0:
                    raise LexError("ожидалась двоичная цифра", line, col)
                if i < n and (src[i].isalnum() or src[i] == "_"):
                    raise LexError("недопустимый литерал", line, col)
                toks.append(Token(INT, str(int(src[d0:i], 2)), sl, sc))
                continue

            d0 = i
            while i < n and src[i].isdigit():
                adv()
            isfloat = False
            if i + 1 < n and src[i] == "." and src[i + 1].isdigit():
                isfloat = True
                adv()
                while i < n and src[i].isdigit():
                    adv()
            if i < n and src[i] in "eE":
                j = i + 1
                if j < n and (
                    src[j].isdigit()
                    or (src[j] in "+-" and j + 1 < n and src[j + 1].isdigit())
                ):
                    isfloat = True
                    adv()
                    if src[i] in "+-":
                        adv()
                    while i < n and src[i].isdigit():
                        adv()
            toks.append(Token(FLOAT if isfloat else INT, src[d0:i], sl, sc))
            continue

        if src[i:i + 2] in TWO_OPS:
            toks.append(Token(OP, src[i:i + 2], line, col))
            adv(2)
            continue

        if c in SINGLES:
            kind = SEP if c in PUNCT else OP
            toks.append(Token(kind, c, line, col))
            adv()
            continue

        if c == '"':
            sl, sc = line, col
            adv()
            buf = []
            escapes = {"n": "\n", "t": "\t", "\\": "\\", '"': '"'}
            while i < n and src[i] != '"':
                if src[i] == "\n":
                    raise LexError("незакрытый строковый литерал", line, col)
                if src[i] == "\\":
                    if i + 1 >= n:
                        raise LexError("незакрытый строковый литерал", line, col)
                    e = src[i + 1]
                    if e not in escapes:
                        raise LexError(f"недопустимая escape-последовательность '\\{e}'", line, col)
                    buf.append(escapes[e])
                    adv(2)
                    continue
                buf.append(src[i])
                adv()
            if i >= n:
                raise LexError("незакрытый строковый литерал", line, col)
            adv()
            toks.append(Token(STR, "".join(buf), sl, sc))
            continue

        if c.isalpha() or c == "_":
            s0 = i
            sl, sc = line, col
            while i < n and (src[i].isalnum() or src[i] == "_"):
                adv()
            text = src[s0:i]
            kind = KW if text in KEYWORDS else ID
            toks.append(Token(kind, text, sl, sc))
            continue

        raise LexError(f"неизвестный символ '{c}'", line, col)

    toks.append(Token(EOF, "", line, col))
    return toks
