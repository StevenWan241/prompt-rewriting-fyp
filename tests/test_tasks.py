from harness.tasks import (
    add_function_name,
    function_name,
    make_mbpp_test_file,
    make_test_file,
)

def test_make_test_file_builds_a_pytest_file():
    check = "def check(candidate):\n    assert candidate(2) == 4\n"

    result = make_test_file("double", check)

    assert "from solution import double" in result
    assert check in result
    assert "def test_solution():\n    check(double)" in result

def test_function_name_skips_helpers():
    code = "def helper(x):\n    return x\ndef double(x):\n    return helper(x) * 2\n"
    test_list = ["assert double(2)==4"]

    assert function_name(code, test_list) == "double"

def test_add_function_name_keeps_the_prompt():
    result = add_function_name("Write a function to double a number.", "double")

    assert result.startswith("Write a function to double a number.")
    assert result.endswith("The function must be named double.")

def test_make_mbpp_test_file_runs_every_assert():
    tests = ["assert double(2)==4", "assert double(3)==6"]

    result = make_mbpp_test_file("double", ["import math"], tests)

    assert "from solution import double" in result
    assert "import math" in result
    assert "def test_solution():\n    assert double(2)==4\n    assert double(3)==6" in result