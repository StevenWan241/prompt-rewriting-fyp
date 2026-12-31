import csv
import tempfile
import requests

from harness.tasks import (
    add_function_name,
    function_name,
    make_mbpp_test_file,
    make_test_file,
)

def run_pilot(tasks, seeds, csv_path, solve):
    with open(csv_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["task_id", "seed", "result"])

        for task_id, prompt, test_code in tasks:
            for seed in seeds:
                task_dir = tempfile.mkdtemp()
                try:
                    result = solve(prompt, seed, test_code, task_dir)
                except requests.exceptions.Timeout:
                    result = "model_timeout"
                writer.writerow([task_id, seed, result])
                file.flush()

def humaneval_task(row):
    test_code = make_test_file(row["entry_point"], row["test"])
    return row["task_id"], row["prompt"], test_code


def mbpp_task(row):
    name = function_name(row["code"], row["test_list"])
    prompt = add_function_name(row["prompt"], name)
    test_code = make_mbpp_test_file(name, row["test_imports"], row["test_list"])
    return row["task_id"], prompt, test_code