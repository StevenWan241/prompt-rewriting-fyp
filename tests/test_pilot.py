import requests

from harness import pilot


def test_run_pilot_records_a_timeout_and_carries_on(tmp_path):
    def fake_solve(prompt, seed, test_code, task_dir):
        if seed == 1:
            raise requests.exceptions.Timeout
        return "pass"

    csv_path = tmp_path / "results.csv"
    tasks = [("T1", "write add", "TEST CODE")]

    pilot.run_pilot(tasks, [1, 2], csv_path, fake_solve)

    assert csv_path.read_text().splitlines() == [
        "task_id,seed,result",
        "T1,1,model_timeout",
        "T1,2,pass",
    ]

def test_humaneval_task_builds_id_prompt_and_test_file():
    row = {
        "task_id": "HumanEval/1",
        "prompt": "def add(a, b):",
        "entry_point": "add",
        "test": "def check(f):\n    assert f(1, 2) == 3",
    }

    task_id, prompt, test_code = pilot.humaneval_task(row)

    assert task_id == "HumanEval/1"
    assert prompt == "def add(a, b):"
    assert "from solution import add" in test_code


def test_mbpp_task_names_the_function_in_the_prompt():
    row = {
        "task_id": 2,
        "prompt": "Add two numbers.",
        "code": "def add(a, b):\n    return a + b",
        "test_imports": [],
        "test_list": ["assert add(1, 2) == 3"],
    }

    task_id, prompt, test_code = pilot.mbpp_task(row)

    assert task_id == 2
    assert prompt == "Add two numbers.\nThe function must be named add."
    assert "assert add(1, 2) == 3" in test_code