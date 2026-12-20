"""Sum of squares of the even integers in the single input line.

Grader contract (program/v1): the test line is the only file in /input
(<id>.in); the answer goes to /output/<id>.out. Integers may have up to
1,000 digits, so exact Python integers are used. Parity is read from the
last digit, so odd integers (however large) are never converted.
"""
import os


def solve(data: bytes) -> int:
    total = 0
    for tok in data.split():
        if tok[-1] & 1 == 0:  # last digit even (ASCII digit parity)
            x = int(tok)
            total += x * x
    return total


def main() -> None:
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    answer = str(solve(data)).encode() + b"\n"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
        f.write(answer)


if __name__ == "__main__":
    main()
