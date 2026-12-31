import os

from harness.runner import run_tests, write_solution
from llm.client import generate
from llm.extract import extract_code


def solve_task(prompt, seed, test_code, task_dir):
    reply = generate(prompt, seed)
    code = extract_code(reply)
    write_solution(code, task_dir)

    test_path = os.path.join(task_dir, "test_solution.py")
    with open(test_path, "w", encoding="utf-8") as file:
        file.write(test_code)

    return run_tests(task_dir)