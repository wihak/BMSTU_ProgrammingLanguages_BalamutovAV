# Вариант 5
UNINITIALIZED = object()


def run(compiler, quiet=False):
    stack = []
    variables = [UNINITIALIZED] * len(compiler.names)
    index_to_name = {}
    for name, idx in compiler.names.items():
        index_to_name[idx] = name

    raw_code = [(ins.op, ins.arg) for ins in compiler.code]
    consts = compiler.consts
    ip = 0
    outputs = []
    halted = False

    try:
        while ip < len(raw_code):
            op, arg = raw_code[ip]
            ip += 1

            if op == "LOAD_CONST":
                stack.append(consts[arg])

            elif op == "LOAD_VAR":
                val = variables[arg]
                if val is UNINITIALIZED:
                    var_name = index_to_name.get(arg, str(arg))
                    raise RuntimeError(f"Чтение необъявленной переменной: {var_name}")
                stack.append(val)

            elif op == "STORE_VAR":
                variables[arg] = stack.pop()

            elif op == "ADD":
                right = stack.pop()
                left = stack.pop()
                stack.append(left + right)

            elif op == "SUB":
                right = stack.pop()
                left = stack.pop()
                stack.append(left - right)

            elif op == "MUL":
                right = stack.pop()
                left = stack.pop()
                stack.append(left * right)

            elif op == "DIV":
                right = stack.pop()
                left = stack.pop()
                if right == 0:
                    raise ZeroDivisionError("деление на ноль в ВМ")
                stack.append(left / right)

            elif op == "UMINUS":
                stack.append(-stack.pop())

            elif op == "LT":
                right = stack.pop()
                left = stack.pop()
                stack.append(left < right)

            elif op == "EQ":
                right = stack.pop()
                left = stack.pop()
                stack.append(left == right)

            elif op == "NE":
                right = stack.pop()
                left = stack.pop()
                stack.append(left != right)

            elif op == "GT":
                right = stack.pop()
                left = stack.pop()
                stack.append(left > right)

            elif op == "LE":
                right = stack.pop()
                left = stack.pop()
                stack.append(left <= right)

            elif op == "GE":
                right = stack.pop()
                left = stack.pop()
                stack.append(left >= right)

            elif op == "JUMP_IF_FALSE":
                if not stack.pop():
                    ip = arg

            elif op == "JUMP_FWD" or op == "LOOP":
                ip = arg

            elif op == "BUILD_LIST":
                if arg == 0:
                    stack.append([])
                else:
                    items = stack[-arg:]
                    del stack[-arg:]
                    stack.append(items)

            elif op == "GET_INDEX":
                index = stack.pop()
                target = stack.pop()
                if not isinstance(target, list):
                    raise TypeError("Индексация применима только к списку")
                stack.append(target[index])

            elif op == "SLICE":
                step = stack.pop()
                stop = stack.pop()
                start = stack.pop()
                target = stack.pop()
                if not isinstance(target, list):
                    raise TypeError("Срез применим только к списку")
                if step == 0:
                    raise ValueError("шаг среза не может быть равен 0")
                stack.append(target[slice(start, stop, step)])

            elif op == "PRINT":
                val = stack.pop()
                outputs.append(val)
                if not quiet:
                    print(val)

            elif op == "HALT":
                halted = True
                break

            else:
                raise RuntimeError(f"Неизвестная инструкция ВМ: {op}")
    except IndexError:
        raise RuntimeError("Нарушен инвариант стека: попытка чтения из пустого стека")

    if not halted:
        raise RuntimeError("В байткоде отсутствует завершающая инструкция HALT")

    if len(stack) != 0:
        raise RuntimeError(f"Нарушен инвариант стека: после HALT в стеке осталось {len(stack)} знач.")

    return outputs
