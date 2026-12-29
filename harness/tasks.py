import re

def make_test_file(entry_point, test):
    return (
        f"from solution import {entry_point}\n\n"
        f"{test}\n\n"
        f"def test_solution():\n    check({entry_point})\n"
    )

def function_name(code, test_list):
    names = re.findall(r"def (\w+)\(", code)
    return next(name for name in names if f"{name}(" in test_list[0])

def add_function_name(prompt, name):
    return f"{prompt}\nThe function must be named {name}."

def make_mbpp_test_file(name, imports, test_list):
    header = "\n".join([f"from solution import {name}", *imports])
    body = "\n".join(f"    {line}" for line in test_list)
    return f"{header}\n\ndef test_solution():\n{body}\n"