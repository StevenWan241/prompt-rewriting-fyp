import pytest
from harness.runner import build_docker_command, read_result, write_solution
from harness import runner

def test_command_locks_down_the_sandbox():
    command = build_docker_command("some_dir")

    assert command[:3] == ["docker", "run", "--rm"]
    assert command[command.index("--network") + 1] == "none"
    assert command[command.index("--memory") + 1] == "256m"

def test_exit_code_becomes_a_result():
    assert read_result(0) == "pass"
    assert read_result(1) == "fail"
    assert read_result(124) == "timeout"

def test_docker_failure_is_not_a_model_failure():
    with pytest.raises(RuntimeError):
        read_result(125)

def test_run_tests_reports_the_result(monkeypatch):
    class Finished:
        returncode = 0
    monkeypatch.setattr(runner.subprocess, "run", lambda *args, **kwargs: Finished())
    assert runner.run_tests("some_dir") == "pass"

def test_write_solution_creates_the_file(tmp_path):
    code = "def add(a, b):\n    return a + b\n"
    write_solution(code, tmp_path)
    assert (tmp_path / "solution.py").read_text() == code