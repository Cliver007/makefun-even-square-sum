import os
import sys


def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        # Parity from the last digit avoids converting huge odd integers.
        if token[-1:] in b"02468":
            n = int(token)
            total += n * n
    return total


def main() -> None:
    input_dir = "/input"
    if os.path.isdir(input_dir):
        names = sorted(os.listdir(input_dir))
        if names:
            name = names[0]
            with open(os.path.join(input_dir, name), "rb") as f:
                data = f.read()
            os.makedirs("/output", exist_ok=True)
            out_name = os.path.splitext(name)[0] + ".out"
            with open(os.path.join("/output", out_name), "w") as f:
                f.write(str(solve(data)) + "\n")
            return
    data = sys.stdin.buffer.read()
    sys.stdout.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
