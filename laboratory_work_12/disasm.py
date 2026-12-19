# Вариант 5
def disasm(compiler):
    index_to_name = {}
    for name, idx in compiler.names.items():
        index_to_name[idx] = name

    lines = []
    for index, instr in enumerate(compiler.code):
        arg_str = "" if instr.arg is None else f"{instr.arg:<4d}"
        comment = ""

        if instr.op == "LOAD_CONST" and instr.arg is not None:
            comment = f"; {compiler.consts[instr.arg]!r}"
        elif instr.op in ("LOAD_VAR", "STORE_VAR") and instr.arg is not None:
            comment = f"; {index_to_name.get(instr.arg, '?')}"
        elif instr.op in ("JUMP_IF_FALSE", "JUMP_FWD", "LOOP") and instr.arg is not None:
            comment = f"; -> {instr.arg}"
        elif instr.op == "BUILD_LIST" and instr.arg is not None:
            comment = f"; список из {instr.arg} элем."

        if comment:
            line = f"{index:2d}  {instr.op:<14}  {arg_str}  {comment}"
        elif arg_str:
            line = f"{index:2d}  {instr.op:<14}  {arg_str}".rstrip()
        else:
            line = f"{index:2d}  {instr.op}"
        lines.append(line)

    return "\n".join(lines)
