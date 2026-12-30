from harness import solve

def test_solve_task_runs_the_whole_pipeline(tmp_path, monkeypatch):
    def fake_generate(prompt, seed):
        return "```python\ndef add(a, b):\n    return a + b\n```"

    monkeypatch.setattr(solve, "generate", fake_generate)
    monkeypatch.setattr(solve, "run_tests", lambda task_dir: "pass")

    result = solve.solve_task("write add", 1, "TEST CODE", tmp_path)

    assert result == "pass"
    assert (tmp_path / "solution.py").read_text() == "def add(a, b):\n    return a + b\n"
    assert (tmp_path / "test_solution.py").read_text() == "TEST CODE"