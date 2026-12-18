import re

FENCE = re.compile(r"```(?:python)?\n(.*?)```", re.DOTALL)

def extract_code(reply):
    match = FENCE.search(reply)
    return match.group(1)