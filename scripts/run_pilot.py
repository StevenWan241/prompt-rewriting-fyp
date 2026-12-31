import os
import sys

from datasets import load_dataset

from harness.pilot import humaneval_task, mbpp_task, run_pilot
from harness.solve import solve_task

HUMANEVAL_IDS = [
    "HumanEval/99",
    "HumanEval/123",
    "HumanEval/103",
    "HumanEval/161",
    "HumanEval/154",
]
MBPP_IDS = [113, 61, 274, 257, 245]


def load_tasks():
    humaneval = load_dataset("openai/openai_humaneval")["test"]
    mbpp = load_dataset("google-research-datasets/mbpp", "sanitized")["test"]
    tasks = [humaneval_task(row) for row in humaneval if row["task_id"] in HUMANEVAL_IDS]
    tasks += [mbpp_task(row) for row in mbpp if row["task_id"] in MBPP_IDS]
    return tasks


def main():
    seeds = range(1, int(sys.argv[1]) + 1)
    tasks = load_tasks()
    print(f"{len(tasks)} tasks, {len(seeds)} seeds")
    os.makedirs("results", exist_ok=True)
    run_pilot(tasks, seeds, "results/pilot.csv", solve_task)


if __name__ == "__main__":
    main()