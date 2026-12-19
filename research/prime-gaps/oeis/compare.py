"""Pair distances from OEIS around powers and cross-check the gap-list snapshots.

Run python3 oeis/compare.py > oeis/paired.tsv from the workspace root.
Use --verify-sieve to validate every nonzero witness in binary18.csv.gz
and binary19.csv.gz. This does not establish primality or exhaustively
certify interior compositeness. Source b-files use the URL pattern
https://oeis.org/A058220/b058220.txt, with each sequence's own six digits.
"""
import argparse
import csv
import gzip
import math
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent


def terms(seq):
    result = {}
    for line in (HERE / f"b{seq[1:]}.txt").read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        index, value = map(int, line.split())
        if index in result:
            raise ValueError(f"Duplicate {seq} index {index}")
        result[index] = value
    return result


def compare_catalogs(folder):
    # Parse only the gap length, without executing downloaded SQL.
    sql = set()
    for line in (folder / "allgaps.sql").open():
        if line.startswith("INSERT INTO gaps "):
            match = re.match(r"INSERT INTO gaps VALUES\((\d+),", line)
            if not match:
                raise ValueError(f"Unexpected format {line[:60]}")
            sql.add(int(match[1]))
    text = {int(line.split()[0]) for line in (folder / "merits.txt").open()
            if line.strip()}
    if min(len(sql), len(text)) < 100000:
        raise ValueError("Incomplete catalogs")
    print(f"Distinct lengths in allgaps.sql = {len(sql)}, merits.txt = {len(text)}", file=sys.stderr)
    return sql, text


def verify_sieve(index, exponent, left, right):
    # Check that every nonzero entry is a proper divisor of the stated
    # interior number. Neither endpoint should have a reported divisor.
    count = 0
    with gzip.open(HERE / f"binary{index}.csv.gz", "rt") as f:
        rows = csv.reader(f)
        if next(rows) != ["offset", "smallest_factor"]:
            raise ValueError("Unexpected columns")
        for expected in range(-left, right + 1):
            offset, factor = map(int, next(rows))
            if offset != expected:
                raise ValueError(f"Missing row {expected}")
            if factor == 0:
                continue
            if not (1 < factor <= 1_000_000_000 and -left < offset < right
                    and (pow(2, exponent, factor) + offset) % factor == 0):
                raise ValueError(f"Invalid divisor {factor} at {offset}")
            count += 1
        if next(rows, None) is not None:
            raise ValueError("Unexpected extra row")
    print(f"n={index} verified {count} composite witnesses, "
          f"{left + right - 1 - count} interior numbers unresolved by sieve",
          file=sys.stderr)


def pairs():
    for base, lowseq, highseq in [(2, "A058220", "A129786"), (10, "A340902", "A096548")]:
        lower, upper = terms(lowseq), terms(highseq)
        for n in sorted(lower.keys() & upper.keys()):
            exponent = base**n - int(base == 10)
            yield base, exponent, lowseq, highseq, n, lower[n], upper[n]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=Path, default=HERE.parent / "records")
    parser.add_argument("--verify-sieve", action="store_true")
    args = parser.parse_args()
    sql, merits = compare_catalogs(args.records)
    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow(["n", "lower_OEIS", "upper_OEIS", "lower", "upper", "gap",
                     "merit", "in_allgaps", "in_merits"])
    for base, exponent, lo, hi, n, a, b in pairs():
        gap = a + b
        center = f"{base}^{exponent}"
        merit = gap / math.log(base**exponent - a)
        output.writerow([n, lo, hi, f"{center}-{a}", f"{center}+{b}", gap,
                         f"{merit:.12f}", int(gap in sql), int(gap in merits)])
        if args.verify_sieve and base == 2 and n in (18, 19):
            verify_sieve(n, exponent, a, b)


if __name__ == "__main__":
    main()
