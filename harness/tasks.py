def make_test_file(entry_point, test):
    return (
        f"from solution import {entry_point}\n\n"
        f"{test}\n\n"
        f"def test_solution():\n    check({entry_point})\n"
    )