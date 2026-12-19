"""Verify the --vectors stream independently with Python integer arithmetic."""
import sys


def main(lines):
    n_batches = n_passes = 0
    for n_batches, row in enumerate(lines, start=1):
        mask, *values = map(int, row.split())
        if len(values) != 8 or not all(1 < n < 2**517 and n & 1 for n in values):
            raise ValueError(f"Invalid eight-lane batch {n_batches}")
        expected = sum((pow(2, n-1, n) == 1) << i for i, n in enumerate(values))
        if mask != expected:
            raise ValueError(f"Batch {n_batches}, read {mask}, expected {expected}")
        n_passes += bin(mask).count("1")
    if n_batches != 2048:
        raise ValueError(f"Incomplete stream of {n_batches} batches")
    print(f"Python agrees on {8*n_batches} inputs including {n_passes} positives.")


if __name__ == "__main__":
    main(sys.stdin)
