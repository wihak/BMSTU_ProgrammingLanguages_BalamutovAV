# Вариант 5
class Number:
    def __init__(self, value):
        self.value = value


class Variable:
    def __init__(self, name):
        self.name = name


class UnaryOp:
    def __init__(self, op, operand):
        self.op = op
        self.operand = operand


class BinOp:
    def __init__(self, op, left, right):
        self.op = op
        self.left = left
        self.right = right


class ListLiteral:
    def __init__(self, elements):
        self.elements = elements


class IndexAccess:
    def __init__(self, target, index):
        self.target = target
        self.index = index


class SliceAccess:
    def __init__(self, target, start, stop, step):
        self.target = target
        self.start = start
        self.stop = stop
        self.step = step


class Assign:
    def __init__(self, name, expr):
        self.name = name
        self.expr = expr


class Print:
    def __init__(self, expr):
        self.expr = expr


class If:
    def __init__(self, condition, then_body, else_body):
        self.condition = condition
        self.then_body = then_body
        self.else_body = else_body


class While:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body


class Token:
    def __init__(self, kind, value, pos):
        self.kind = kind
        self.value = value
        self.pos = pos

    def __repr__(self):
        return f"Token({self.kind}, {self.value!r})"


KEYWORDS = {"print", "if", "else", "while"}
TWO_CHAR_OPS = {"==", "!=", "<=", ">="}
ONE_CHAR_TOKENS = set("+-*/=<>(){}[],;:")


def tokenize(source):
    tokens = []
    i = 0
    n = len(source)

    while i < n:
        ch = source[i]

        if ch in " \t\r":
            i += 1
            continue

        if ch == "#":
            while i < n and source[i] != "\n":
                i += 1
            continue

        if ch == "\n" or ch == ";":
            tokens.append(Token("SEP", ch, i))
            i += 1
            continue

        if source[i:i + 2] in TWO_CHAR_OPS:
            tokens.append(Token("OP", source[i:i + 2], i))
            i += 2
            continue

        if ch.isdigit():
            start = i
            while i < n and source[i].isdigit():
                i += 1
            tokens.append(Token("NUMBER", int(source[start:i]), start))
            continue

        if ch.isalpha() or ch == "_":
            start = i
            while i < n and (source[i].isalnum() or source[i] == "_"):
                i += 1
            word = source[start:i]
            if word in KEYWORDS:
                tokens.append(Token("KW", word, start))
            else:
                tokens.append(Token("IDENT", word, start))
            continue

        if ch in ONE_CHAR_TOKENS:
            tokens.append(Token("SYM", ch, i))
            i += 1
            continue

        raise SyntaxError(f"Неизвестный символ {ch!r} на позиции {i}")

    tokens.append(Token("EOF", None, n))
    return tokens


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self, offset=0):
        idx = self.pos + offset
        if idx < len(self.tokens):
            return self.tokens[idx]
        return self.tokens[-1]

    def advance(self):
        tok = self.peek()
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def skip_seps(self):
        while self.peek().kind == "SEP":
            self.advance()

    def expect_sym(self, value):
        tok = self.peek()
        if tok.value != value:
            raise SyntaxError(f"Ожидалось {value!r}, получено {tok.value!r}")
        return self.advance()

    def parse_program(self):
        stmts = []
        self.skip_seps()
        while self.peek().kind != "EOF":
            stmts.append(self.parse_stmt())
            self.skip_seps()
        return stmts

    def parse_block(self):
        self.skip_seps()
        self.expect_sym("{")
        self.skip_seps()
        body = []
        while self.peek().kind != "EOF" and self.peek().value != "}":
            body.append(self.parse_stmt())
            self.skip_seps()
        self.expect_sym("}")
        return body

    def parse_stmt(self):
        tok = self.peek()

        if tok.kind == "KW" and tok.value == "print":
            self.advance()
            self.expect_sym("(")
            expr = self.parse_expr()
            self.expect_sym(")")
            return Print(expr)

        if tok.kind == "KW" and tok.value == "if":
            self.advance()
            cond = self.parse_expr()
            then_body = self.parse_block()
            self.skip_seps()
            else_body = []
            if self.peek().kind == "KW" and self.peek().value == "else":
                self.advance()
                else_body = self.parse_block()
            return If(cond, then_body, else_body)

        if tok.kind == "KW" and tok.value == "while":
            self.advance()
            cond = self.parse_expr()
            body = self.parse_block()
            return While(cond, body)

        if tok.kind == "IDENT":
            name = self.advance().value
            self.expect_sym("=")
            expr = self.parse_expr()
            return Assign(name, expr)

        raise SyntaxError(f"Неожиданный токен {tok} в начале оператора")


    def parse_expr(self):
        return self.parse_comparison()

    def parse_comparison(self):
        node = self.parse_sum()
        while self.peek().value in ("==", "!=", "<", ">", "<=", ">="):
            op = self.advance().value
            right = self.parse_sum()
            node = BinOp(op, node, right)
        return node

    def parse_sum(self):
        node = self.parse_term()
        while self.peek().value in ("+", "-"):
            op = self.advance().value
            right = self.parse_term()
            node = BinOp(op, node, right)
        return node

    def parse_term(self):
        node = self.parse_unary()
        while self.peek().value in ("*", "/"):
            op = self.advance().value
            right = self.parse_unary()
            node = BinOp(op, node, right)
        return node

    def parse_unary(self):
        if self.peek().value == "-":
            self.advance()
            return UnaryOp("-", self.parse_unary())
        return self.parse_postfix()

    def parse_postfix(self):
        node = self.parse_primary()
        while self.peek().value == "[":
            self.advance()
            start = None
            stop = None
            step = None

            if self.peek().value == ":":
                self.advance()
                if self.peek().value not in (":", "]"):
                    stop = self.parse_expr()
                if self.peek().value == ":":
                    self.advance()
                    if self.peek().value != "]":
                        step = self.parse_expr()
                self.expect_sym("]")
                node = SliceAccess(node, start, stop, step)
            else:
                first_expr = self.parse_expr()
                if self.peek().value == ":":
                    start = first_expr
                    self.advance()
                    if self.peek().value not in (":", "]"):
                        stop = self.parse_expr()
                    if self.peek().value == ":":
                        self.advance()
                        if self.peek().value != "]":
                            step = self.parse_expr()
                    self.expect_sym("]")
                    node = SliceAccess(node, start, stop, step)
                else:
                    self.expect_sym("]")
                    node = IndexAccess(node, first_expr)
        return node

    def parse_primary(self):
        tok = self.peek()

        if tok.kind == "NUMBER":
            self.advance()
            return Number(tok.value)

        if tok.kind == "IDENT":
            self.advance()
            return Variable(tok.value)

        if tok.value == "(":
            self.advance()
            expr = self.parse_expr()
            self.expect_sym(")")
            return expr

        if tok.value == "[":
            self.advance()
            elements = []
            if self.peek().value != "]":
                elements.append(self.parse_expr())
                while self.peek().value == ",":
                    self.advance()
                    elements.append(self.parse_expr())
            self.expect_sym("]")
            return ListLiteral(elements)

        raise SyntaxError(f"Ожидалось выражение, получено {tok}")


def parse(tokens):
    return Parser(tokens).parse_program()


def eval_expr(node, env):
    if isinstance(node, Number):
        return node.value

    if isinstance(node, Variable):
        if node.name not in env:
            raise RuntimeError(f"Необъявленная переменная: {node.name}")
        return env[node.name]

    if isinstance(node, UnaryOp):
        val = eval_expr(node.operand, env)
        if node.op == "-":
            return -val
        raise RuntimeError(f"Неизвестный унарный оператор: {node.op}")

    if isinstance(node, BinOp):
        left = eval_expr(node.left, env)
        right = eval_expr(node.right, env)
        if node.op == "+":
            return left + right
        if node.op == "-":
            return left - right
        if node.op == "*":
            return left * right
        if node.op == "/":
            if right == 0:
                raise ZeroDivisionError("деление на ноль")
            return left / right
        if node.op == "==":
            return left == right
        if node.op == "!=":
            return left != right
        if node.op == "<":
            return left < right
        if node.op == ">":
            return left > right
        if node.op == "<=":
            return left <= right
        if node.op == ">=":
            return left >= right
        raise RuntimeError(f"Неизвестный оператор: {node.op}")

    if isinstance(node, ListLiteral):
        res = []
        for elem in node.elements:
            res.append(eval_expr(elem, env))
        return res

    if isinstance(node, IndexAccess):
        target = eval_expr(node.target, env)
        index = eval_expr(node.index, env)
        return target[index]

    if isinstance(node, SliceAccess):
        target = eval_expr(node.target, env)
        start = eval_expr(node.start, env) if node.start is not None else None
        stop = eval_expr(node.stop, env) if node.stop is not None else None
        step = eval_expr(node.step, env) if node.step is not None else None
        if step == 0:
            raise ValueError("шаг среза не может быть равен 0")
        return target[slice(start, stop, step)]

    raise TypeError(f"Неизвестный узел выражения: {node}")


def eval_stmts(statements, env, outputs, quiet=False):
    for stmt in statements:
        if isinstance(stmt, Assign):
            env[stmt.name] = eval_expr(stmt.expr, env)
        elif isinstance(stmt, Print):
            val = eval_expr(stmt.expr, env)
            outputs.append(val)
            if not quiet:
                print(val)
        elif isinstance(stmt, If):
            if eval_expr(stmt.condition, env):
                eval_stmts(stmt.then_body, env, outputs, quiet)
            else:
                eval_stmts(stmt.else_body, env, outputs, quiet)
        elif isinstance(stmt, While):
            while eval_expr(stmt.condition, env):
                eval_stmts(stmt.body, env, outputs, quiet)
        else:
            raise TypeError(f"Неизвестный оператор AST: {stmt}")


def eval_ast(statements, quiet=False):
    env = {}
    outputs = []
    eval_stmts(statements, env, outputs, quiet=quiet)
    return outputs
