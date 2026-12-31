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