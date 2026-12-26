from harness.runner import build_docker_command


def test_command_locks_down_the_sandbox():
    command = build_docker_command("some_dir")

    assert command[:3] == ["docker", "run", "--rm"]
    assert command[command.index("--network") + 1] == "none"
    assert command[command.index("--memory") + 1] == "256m"