# Вариант 5
from mini_parser import (
    Number, Variable, UnaryOp, BinOp,
    ListLiteral, IndexAccess, SliceAccess,
    Assign, Print, If, While
)


class Instruction:
    def __init__(self, op, arg=None):
        self.op = op
        self.arg = arg

    def __repr__(self):
        if self.arg is None:
            return f"Instruction({self.op!r})"
        return f"Instruction({self.op!r}, {self.arg!r})"


BIN_OP_TO_INSTR = {
    "+": "ADD",
    "-": "SUB",
    "*": "MUL",
    "/": "DIV",
    "==": "EQ",
    "!=": "NE",
    "<": "LT",
    ">": "GT",
    "<=": "LE",
    ">=": "GE",
}


class Compiler:
    def __init__(self):
        self.code = []
        self.consts = []
        self.names = {}

    def emit(self, op, arg=None):
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def const_index(self, value):
        for idx, existing in enumerate(self.consts):
            if type(existing) is type(value) and existing == value:
                return idx
        self.consts.append(value)
        return len(self.consts) - 1

    def var_index(self, name):
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    def compile_expr(self, node):
        if isinstance(node, Number):
            self.emit("LOAD_CONST", self.const_index(node.value))

        elif isinstance(node, Variable):
            self.emit("LOAD_VAR", self.var_index(node.name))

        elif isinstance(node, UnaryOp):
            self.compile_expr(node.operand)
            if node.op == "-":
                self.emit("UMINUS")
            else:
                raise TypeError(f"Неизвестный унарный оператор: {node.op}")

        elif isinstance(node, BinOp):
            self.compile_expr(node.left)
            self.compile_expr(node.right)
            if node.op not in BIN_OP_TO_INSTR:
                raise TypeError(f"Неизвестный бинарный оператор: {node.op}")
            self.emit(BIN_OP_TO_INSTR[node.op])

        elif isinstance(node, ListLiteral):
            for elem in node.elements:
                self.compile_expr(elem)
            self.emit("BUILD_LIST", len(node.elements))

        elif isinstance(node, IndexAccess):
            self.compile_expr(node.target)
            self.compile_expr(node.index)
            self.emit("GET_INDEX")

        elif isinstance(node, SliceAccess):
            self.compile_expr(node.target)

            if node.start is not None:
                self.compile_expr(node.start)
            else:
                self.emit("LOAD_CONST", self.const_index(None))

            if node.stop is not None:
                self.compile_expr(node.stop)
            else:
                self.emit("LOAD_CONST", self.const_index(None))

            if node.step is not None:
                self.compile_expr(node.step)
            else:
                self.emit("LOAD_CONST", self.const_index(None))

            self.emit("SLICE")

        else:
            raise TypeError(f"Неизвестный узел выражения: {node!r}")

    def compile_stmt(self, node):
        if isinstance(node, Assign):
            self.compile_expr(node.expr)
            self.emit("STORE_VAR", self.var_index(node.name))

        elif isinstance(node, Print):
            self.compile_expr(node.expr)
            self.emit("PRINT")

        elif isinstance(node, If):
            self.compile_expr(node.condition)
            patch_then = self.emit("JUMP_IF_FALSE")
            for stmt in node.then_body:
                self.compile_stmt(stmt)

            if node.else_body:
                patch_end = self.emit("JUMP_FWD")
                self.code[patch_then].arg = len(self.code)
                for stmt in node.else_body:
                    self.compile_stmt(stmt)
                self.code[patch_end].arg = len(self.code)
            else:
                self.code[patch_then].arg = len(self.code)

        elif isinstance(node, While):
            loop_start = len(self.code)
            self.compile_expr(node.condition)
            patch_exit = self.emit("JUMP_IF_FALSE")
            for stmt in node.body:
                self.compile_stmt(stmt)
            self.emit("LOOP", loop_start)
            self.code[patch_exit].arg = len(self.code)

        else:
            raise TypeError(f"Неизвестный оператор: {node!r}")

    def compile_program(self, statements):
        for stmt in statements:
            self.compile_stmt(stmt)
        self.emit("HALT")
        return self
