import pytest
from harness.runner import build_docker_command, read_result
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