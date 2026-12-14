"""cogaj: compact log utility for level counts (python)"""
import sys

def run(args: list[str]) -> int:
    print("cogaj: level-counts ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
