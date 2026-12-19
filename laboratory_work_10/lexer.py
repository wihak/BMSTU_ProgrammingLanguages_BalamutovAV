# Вариант 5
from tokens import Token, KEYWORDS, SEPARATORS, SINGLE_OPS, DOUBLE_OPS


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


class Lexer:
    def __init__(self, source):
        self.src = source
        self.pos = 0
        self.line = 1
        self.col = 1

    def advance(self):
        ch = self.src[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line += 1
            self.col = 1
        elif ch == "\t":
            self.col += 4
        else:
            self.col += 1
        return ch

    def peek(self, offset=0):
        i = self.pos + offset
        if i < len(self.src):
            return self.src[i]
        return ""

    def tokenize(self):
        tokens = []
        while self.pos < len(self.src):
            ch = self.peek()

            if ch.isspace():
                self.advance()
            elif ch == "/" and self.peek(1) == "/":
                self.skip_line_comment()
            elif ch == "/" and self.peek(1) == "*":
                self.skip_block_comment()
            elif ch.isdigit():
                tokens.append(self.read_number())
            elif ch.isalpha() or ch == "_":
                tokens.append(self.read_identifier())
            elif ch == '"':
                tokens.append(self.read_string())
            elif ch == ".":
                if self.peek(1) == ".":
                    line, col = self.line, self.col
                    self.advance()
                    self.advance()
                    tokens.append(Token("OP", "..", line, col))
                else:
                    raise LexError("одиночная точка '.' недопустима", self.line, self.col)
            elif ch in SINGLE_OPS:
                tokens.append(self.read_operator())
            elif ch in SEPARATORS:
                line, col = self.line, self.col
                tokens.append(Token("SEP", self.advance(), line, col))
            else:
                raise LexError(f"недопустимый символ {ch!r}", self.line, self.col)

        tokens.append(Token("EOF", "", self.line, self.col))
        return tokens

    def tokenize_all(self):
        tokens = []
        errors = []
        while self.pos < len(self.src):
            try:
                ch = self.peek()
                if ch.isspace():
                    self.advance()
                elif ch == "/" and self.peek(1) == "/":
                    self.skip_line_comment()
                elif ch == "/" and self.peek(1) == "*":
                    self.skip_block_comment()
                elif ch.isdigit():
                    tokens.append(self.read_number())
                elif ch.isalpha() or ch == "_":
                    tokens.append(self.read_identifier())
                elif ch == '"':
                    tokens.append(self.read_string())
                elif ch == ".":
                    if self.peek(1) == ".":
                        line, col = self.line, self.col
                        self.advance()
                        self.advance()
                        tokens.append(Token("OP", "..", line, col))
                    else:
                        line, col = self.line, self.col
                        self.advance()
                        raise LexError("одиночная точка '.' недопустима", line, col)
                elif ch in SINGLE_OPS:
                    tokens.append(self.read_operator())
                elif ch in SEPARATORS:
                    line, col = self.line, self.col
                    tokens.append(Token("SEP", self.advance(), line, col))
                else:
                    line, col = self.line, self.col
                    bad = self.advance()
                    raise LexError(f"недопустимый символ {bad!r}", line, col)
            except LexError as err:
                errors.append(err)

        tokens.append(Token("EOF", "", self.line, self.col))
        return tokens, errors

    def skip_line_comment(self):
        while self.peek() not in ("", "\n"):
            self.advance()

    def skip_block_comment(self):
        line, col = self.line, self.col
        self.advance()
        self.advance()
        while self.peek() != "":
            if self.peek() == "*" and self.peek(1) == "/":
                self.advance()
                self.advance()
                return
            self.advance()
        raise LexError("незакрытый блочный комментарий", line, col)

    def read_operator(self):
        line, col = self.line, self.col
        one = self.advance()
        two = one + self.peek()
        if two in DOUBLE_OPS:
            self.advance()
            return Token("OP", two, line, col)
        return Token("OP", one, line, col)

    def read_number(self):
        line, col, start = self.line, self.col, self.pos

        if self.peek() == "0" and self.peek(1) in "xXbB":
            prefix = self.advance() + self.advance()
            if prefix.lower() == "0x":
                digits = "0123456789abcdefABCDEF"
            else:
                digits = "01"
            if self.peek() not in digits:
                raise LexError(f"ожидаются цифры после {prefix!r}", line, col)
            while self.peek() in digits:
                self.advance()
        else:
            while self.peek().isdigit():
                self.advance()

            is_float = False
            if self.peek() == "." and self.peek(1).isdigit():
                is_float = True
                self.advance()
                while self.peek().isdigit():
                    self.advance()

            if is_float and self.peek() == "." and self.peek(1) != ".":
                err_line, err_col = self.line, self.col
                self.advance()
                raise LexError("две точки в одном вещественном числе", err_line, err_col)

            if self.peek() in ("e", "E"):
                self.advance()
                if self.peek() in ("+", "-"):
                    self.advance()
                if not self.peek().isdigit():
                    raise LexError("ожидаются цифры в экспоненте", self.line, self.col)
                while self.peek().isdigit():
                    self.advance()

        lexeme = self.src[start:self.pos]
        is_real = ("." in lexeme) or ("e" in lexeme) or ("E" in lexeme)
        kind = "FLOAT" if is_real else "INT"
        return Token(kind, lexeme, line, col)

    def read_identifier(self):
        line, col, start = self.line, self.col, self.pos
        while self.peek().isalnum() or self.peek() == "_":
            self.advance()
        lexeme = self.src[start:self.pos]
        if lexeme in KEYWORDS:
            kind = "KW"
        else:
            kind = "ID"
        return Token(kind, lexeme, line, col)

    def read_string(self):
        line, col = self.line, self.col
        self.advance()
        parts = []
        escapes = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}

        while True:
            ch = self.peek()
            if ch == "":
                raise LexError("строка не закрыта до конца файла", line, col)
            if ch == "\n":
                self.advance()
                raise LexError("перевод строки внутри строкового литерала", line, col)
            if ch == '"':
                self.advance()
                return Token("STR", "".join(parts), line, col)
            if ch == "\\":
                esc_line, esc_col = self.line, self.col
                self.advance()
                esc = self.peek()
                if esc == "":
                    raise LexError("строка не закрыта до конца файла", line, col)
                if esc not in escapes:
                    self.advance()
                    raise LexError(f"неизвестная escape-последовательность \\{esc}", esc_line, esc_col)
                parts.append(escapes[esc])
                self.advance()
            else:
                parts.append(self.advance())
