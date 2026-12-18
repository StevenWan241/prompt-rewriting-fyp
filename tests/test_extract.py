from llm.extract import extract_code

def test_returns_code_from_a_python_fence():
    reply = "Sure! Here you go:\n```python\ndef add(a, b):\n    return a + b\n```\nHope that helps."
    assert extract_code(reply) == "def add(a, b):\n    return a + b\n"

def test_reply_without_a_fence_is_returned_unchanged():
    reply = "def add(a, b):\n    return a + b"
    assert extract_code(reply) == "def add(a, b):\n    return a + b"

def test_takes_the_first_block_when_there_are_two():
    reply = "```python\nx = 1\n```\nand also\n```python\ny = 2\n```"
    assert extract_code(reply) == "x = 1\n"