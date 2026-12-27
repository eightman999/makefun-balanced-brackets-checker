import os
import sys

OPENING_TO_CLOSING = {"(": ")", "[": "]", "{": "}"}
CLOSING_TO_OPENING = {")": "(", "]": "[", "}": "{"}
BRACKETS = frozenset(OPENING_TO_CLOSING) | frozenset(CLOSING_TO_OPENING)


def line_is_balanced(line):
    stack = []
    for char in line:
        if char not in BRACKETS:
            continue
        if char in OPENING_TO_CLOSING:
            stack.append(char)
        elif not stack or stack.pop() != CLOSING_TO_OPENING[char]:
            return False
    return not stack


def output_name_for_input(input_name):
    if input_name.endswith(".in"):
        return input_name[:-3] + ".out"
    return input_name + ".out"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    input_names = sorted(os.listdir(input_dir))
    if not input_names:
        return

    input_name = input_names[0]
    input_path = os.path.join(input_dir, input_name)
    with open(input_path, "rb") as input_file:
        text = input_file.read().decode("utf-8")

    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()

    results = ["true" if line_is_balanced(line) else "false" for line in lines]

    output_name = output_name_for_input(input_name)

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, output_name)
    with open(output_path, "wb") as output_file:
        output_file.write(("\n".join(results) + "\n").encode("utf-8"))


if __name__ == "__main__":
    sys.exit(main())
