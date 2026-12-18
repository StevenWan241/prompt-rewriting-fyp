from llm.extract import extract_code

def test_returns_code_from_a_python_fence():
    reply = "Sure! Here you go:\n```python\ndef add(a, b):\n    return a + b\n```\nHope that helps."
    assert extract_code(reply) == "def add(a, b):\n    return a + b\n"

def test_reply_without_a_fence_is_returned_unchanged():
    reply = "def add(a, b):\n    return a + b"
    assert extract_code(reply) == "def add(a, b):\n    return a + b"