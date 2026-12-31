import csv
import tempfile

import requests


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