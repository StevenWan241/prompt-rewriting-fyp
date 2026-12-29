from harness.tasks import function_name, make_test_file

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