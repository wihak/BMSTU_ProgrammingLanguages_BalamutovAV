# Вариант 5
import random
import sys
from mini_parser import tokenize, parse, eval_ast
from compiler import Compiler, Instruction
from vm import run

PASSED = 0
FAILED = 0


def check(name, condition):
    global PASSED, FAILED
    if condition:
        PASSED += 1
        print(f"[PASS] {name}")
    else:
        FAILED += 1
        print(f"[FAIL] {name}")


def execute_vm(source):
    stmts = parse(tokenize(source))
    comp = Compiler().compile_program(stmts)
    return run(comp, quiet=True), comp


def execute_both(source):
    stmts = parse(tokenize(source))
    ast_res = eval_ast(stmts, quiet=True)
    comp = Compiler().compile_program(stmts)
    vm_res = run(comp, quiet=True)
    return ast_res, vm_res


out, comp = execute_vm("x = 3; print(x * x + 1)")
ops = [(ins.op, ins.arg) for ins in comp.code]
expected_ops = [
    ("LOAD_CONST", 0),
    ("STORE_VAR", 0),
    ("LOAD_VAR", 0),
    ("LOAD_VAR", 0),
    ("MUL", None),
    ("LOAD_CONST", 1),
    ("ADD", None),
    ("PRINT", None),
    ("HALT", None),
]
check("1. Эталонный байткод x = 3; print(x * x + 1)", ops == expected_ops and out == [10])

out, _ = execute_vm("a = 20; b = 5; print(a - b); print(a / b); print(-a + b)")
check("2. Порядок операндов SUB, DIV и UMINUS", out == [15, 4.0, -15])

src_loops = """
s = 0
i = 1
while i <= 4 {
    j = 1
    while j <= 3 {
        if i == j {
            s = s + 10
        } else {
            s = s + 1
        }
        j = j + 1
    }
    i = i + 1
}
print(s)
"""
ast_out, vm_out = execute_both(src_loops)
check("3. Ветвление if/else и вложенный while", vm_out == [39] and ast_out == vm_out)

caught_zero = False
try:
    execute_vm("x = 10; y = 0; print(x / y)")
except ZeroDivisionError:
    caught_zero = True
check("4. Обработка деления на ноль", caught_zero)

caught_undef = False
try:
    execute_vm("x = 5; print(x + y)")
except RuntimeError:
    caught_undef = True
check("5. Обработка чтения необъявленной переменной", caught_undef)

caught_invariant = False
bad_comp = Compiler()
bad_comp.code = [
    Instruction("LOAD_CONST", bad_comp.const_index(42)),
    Instruction("HALT"),
]
try:
    run(bad_comp, quiet=True)
except RuntimeError:
    caught_invariant = True
check("6. Инвариант стека после HALT", caught_invariant)

src_slices_1 = """
a = [10, 20, 30, 40, 50]
print(a[1:4])
print(a[:2])
print(a[3:])
print(a[:])
"""
ast_out, vm_out = execute_both(src_slices_1)
check(
    "7. Вариант 5: срезы [1:4], [:2], [3:], [:]",
    vm_out == [[20, 30, 40], [10, 20], [40, 50], [10, 20, 30, 40, 50]] and ast_out == vm_out
)

src_slices_2 = """
a = [1, 2, 3, 4, 5, 6]
k = 2
print(a[0:6:k])
print(a[-4:-1])
print(a[::-1])
print(a[1:5][::-1])
"""
ast_out, vm_out = execute_both(src_slices_2)
check(
    "8. Вариант 5: срезы с шагом, отриц. индексами и [::-1]",
    vm_out == [[1, 3, 5], [3, 4, 5], [6, 5, 4, 3, 2, 1], [5, 4, 3, 2]] and ast_out == vm_out
)

caught_zero_step = False
try:
    execute_vm("a = [1, 2, 3]; print(a[::0])")
except ValueError:
    caught_zero_step = True
check("9. Вариант 5: ошибка при шаге среза 0", caught_zero_step)

rng = random.Random(2026)
all_50_match = True
for idx in range(50):
    a_val = rng.randint(-20, 20)
    b_val = rng.randint(1, 15)
    elems = [rng.randint(-10, 50) for _ in range(7)]
    s_start = rng.choice(["", "0", "1", "2", "-4"])
    s_stop = rng.choice(["", "4", "6", "-1"])
    s_step = rng.choice(["1", "2", "-1"])

    prog = f"""
    x = {a_val}
    y = {b_val}
    arr = {elems}
    sub = arr[{s_start}:{s_stop}:{s_step}]
    if x < y {{
        res = x * 3 - y
    }} else {{
        res = y * 2 + x
    }}
    print(res)
    print(sub)
    """
    ast_r, vm_r = execute_both(prog)
    if ast_r != vm_r:
        all_50_match = False
        print(f"Расхождение на программе #{idx}: AST={ast_r}, VM={vm_r}")
        break

check("10. Совпадение AST и ВМ на 50 случайных программах со срезами", all_50_match)

print(f"\nИтог тестов: {PASSED}/{PASSED + FAILED}")
sys.exit(0 if FAILED == 0 else 1)
