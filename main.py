import os
import sys


def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        # Parity from the last digit byte avoids converting huge odd
        # integers (up to 1,000 digits) that contribute nothing.
        # ASCII '0' is 48, so even digits have an even byte value.
        if token[-1] % 2 == 0:
            n = int(token)
            total += n * n
    return total


def main() -> None:
    # Grader mode: read /input/<id>.in, write /output/<id>.out.
    # The rules put exactly one file in /input, but handling every
    # .in file costs nothing and cannot write a wrong answer.
    if os.path.isdir("/input"):
        names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
        if names:
            os.makedirs("/output", exist_ok=True)
            for name in names:
                with open(os.path.join("/input", name), "rb") as f:
                    answer = solve(f.read())
                out_path = os.path.join("/output", name[:-3] + ".out")
                with open(out_path, "wb") as f:
                    f.write(str(answer).encode() + b"\n")
            return
    # Local fallback: stdin -> stdout.
    sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
