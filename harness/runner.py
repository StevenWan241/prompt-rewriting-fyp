import os
import subprocess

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
    if exit_code == 125:
        raise RuntimeError("Docker could not run the sandbox")
    return "fail"

def run_tests(task_dir):
    command = build_docker_command(os.path.abspath(task_dir))
    finished = subprocess.run(command, capture_output=True)
    return read_result(finished.returncode)

def write_solution(code, task_dir):
    path = os.path.join(task_dir, "solution.py")
    with open(path, "w", encoding="utf-8") as file:
        file.write(code)