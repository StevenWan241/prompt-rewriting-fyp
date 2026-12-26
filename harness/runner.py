IMAGE = "fyp-sandbox"


def build_docker_command(task_dir):
    return [
        "docker", "run", "--rm",
        "--network", "none",
        "--memory", "256m",
        "--cpus", "1",
        "-v", f"{task_dir}:/work:ro",
        IMAGE,
        "timeout", "10", "pytest", "-q",
    ]

def read_result(exit_code):
    if exit_code == 0:
        return "pass"
    if exit_code == 124:
        return "timeout"
    return "fail"