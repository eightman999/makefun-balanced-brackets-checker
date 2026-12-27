# Split the input text on LF characters only; never use splitlines(), which
# would also break at vertical tabs and Unicode line separators. Collect each
# line's bracket characters with a compiled regular expression, then walk them
# using a list as a stack: push every opener, and on a closer pop and require
# the matching kind.
# The empty piece that splitting leaves after the final LF is dropped, because it is not a line, while an empty line inside the file is kept and reported as balanced.
import os
import re
import sys

BRACKET_CHARS = re.compile(r"[()\[\]{}]")
MATCHING_CLOSE = {"(": ")", "[": "]", "{": "}"}
OPENERS = frozenset("([{")


def line_is_balanced(line):
    found = BRACKET_CHARS.findall(line)
    stack = []
    for char in found:
        if char in OPENERS:
            stack.append(char)
        else:
            if not stack:
                return False
            if MATCHING_CLOSE[stack.pop()] != char:
                return False
    return not stack


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(input_dir))
    if not names:
        return
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        text = handle.read().decode("utf-8")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    answers = []
    for line in lines:
        answers.append("true" if line_is_balanced(line) else "false")
    output_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, output_name), "wb") as handle:
        handle.write(("\n".join(answers) + "\n").encode("utf-8"))


if __name__ == "__main__":
    sys.exit(main())
