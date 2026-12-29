from harness.tasks import make_test_file

def test_make_test_file_builds_a_pytest_file():
    check = "def check(candidate):\n    assert candidate(2) == 4\n"

    result = make_test_file("double", check)

    assert "from solution import double" in result
    assert check in result
    assert "def test_solution():\n    check(double)" in result