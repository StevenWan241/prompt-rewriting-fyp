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