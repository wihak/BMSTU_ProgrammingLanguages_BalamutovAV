# Вариант 5
import sys
import time
from mini_parser import tokenize, parse, eval_ast
from compiler import Compiler
from vm import run
from disasm import disasm


def demo_reference():
    print("1. Пример из методички\n")
    source = "x = 3; print(x * x + 1)"
    print("Исходный код:", source)

    statements = parse(tokenize(source))
    compiler = Compiler().compile_program(statements)

    print("\nДизассемблированный байткод:")
    print(disasm(compiler))

    print("\nРезультат выполнения на ВМ:")
    run(compiler)
    print()


def demo_variant_5():
    print("2. Индивидуальное задание ( Cрезы списков на ВМ )\n")
    source = """
    nums = [10, 20, 30, 40, 50, 60]
    print(nums[1:4])
    print(nums[:3])
    print(nums[3:])
    print(nums[::2])
    print(nums[::-1])
    """
    print("Исходный код:", source.strip())

    statements = parse(tokenize(source))
    compiler = Compiler().compile_program(statements)

    print("\nДизассемблированный байткод:")
    print(disasm(compiler))

    print("\nРезультат выполнения на ВМ:")
    vm_out = run(compiler)

    ast_out = eval_ast(statements, quiet=True)
    print("Совпадение с интерпретатором AST:", vm_out == ast_out)
    print()


def benchmark_executors():
    print("3. Сравнение скорости трёх исполнителей (среднее за 3 запуска)\n")
    n_iters = 5000
    source = f"""
    arr = [1, 2, 3, 4, 5, 6, 7, 8]
    s = 0
    i = 0
    while i < {n_iters} {{
        part = arr[1:6:2]
        s = s + part[0] + part[1] + i
        i = i + 1
    }}
    print(s)
    """

    def run_cpython():
        arr = [1, 2, 3, 4, 5, 6, 7, 8]
        s = 0
        i = 0
        while i < n_iters:
            part = arr[1:6:2]
            s = s + part[0] + part[1] + i
            i = i + 1
        return s

    statements = parse(tokenize(source))
    compiler = Compiler().compile_program(statements)

    times_py = []
    times_ast = []
    times_vm = []

    for _ in range(3):
        t0 = time.perf_counter()
        res_py = run_cpython()
        times_py.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        res_ast = eval_ast(statements, quiet=True)[0]
        times_ast.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        res_vm = run(compiler, quiet=True)[0]
        times_vm.append(time.perf_counter() - t0)

    avg_py = sum(times_py) / 3 * 1000
    avg_ast = sum(times_ast) / 3 * 1000
    avg_vm = sum(times_vm) / 3 * 1000

    print(f"Проверка результатов: CPython={res_py}, AST={res_ast}, VM={res_vm}")
    print("+------------------------+---------------+-------------------+")
    print("| Исполнитель            | Время (мс)    | Относительно ВМ   |")
    print("+------------------------+---------------+-------------------+")
    print(f"| CPython напрямую       | {avg_py:11.3f}   | {avg_py / avg_vm:15.3f}x  |")
    print(f"| Стековая ВМ (байткод)  | {avg_vm:11.3f}   | {1.0:15.3f}x  |")
    print(f"| Интерпретатор AST      | {avg_ast:11.3f}   | {avg_ast / avg_vm:15.3f}x  |")
    print("+------------------------+---------------+-------------------+")


def repl():
    print("Мини-REPL стековой ВМ (пустая строка или 'exit' для выхода)")
    while True:
        try:
            line = input(">>> ").strip()
        except EOFError:
            break
        if not line or line == "exit":
            break
        try:
            stmts = parse(tokenize(line))
            comp = Compiler().compile_program(stmts)
            run(comp)
        except Exception as err:
            print("Ошибка:", err)


if __name__ == "__main__":
    if "--repl" in sys.argv:
        repl()
    else:
        demo_reference()
        demo_variant_5()
        benchmark_executors()
