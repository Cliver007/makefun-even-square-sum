import sys

def main() -> None:
    data = sys.stdin.buffer.read().split()
    total = 0
    for token in data:
        n = int(token)
        if n % 2 == 0:
            total += n * n
    sys.stdout.write(str(total))

if __name__ == "__main__":
    main()
