"""Check every gap witness with Python and optionally validate PARI endpoint proofs."""

import argparse
import json
import sys
from decimal import Decimal, localcontext
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)

# Use the same integer identity with Python alone when PARI is unavailable.
try:
    from cypari2 import Pari
except ImportError:
    pari = None
else:
    pari = Pari()
    pari.allocatemem(64 * 1048576, 512 * 1048576, silent=True)


def passes(n, a):
    """Strong probable prime test for odd n with 2 <= a <= n-2."""
    d = n - 1
    while d % 2 == 0:
        d //= 2
    x = pow(a, d, n) if pari is None else int((pari.Mod(a, n) ** d).lift())
    if x == 1:
        return True
    while d < n - 1:
        if x == n - 1:
            return True
        x = x * x % n
        d *= 2
    return False


def check_interior(path):
    with path.open(encoding="ascii") as f:
        version, start, length = next(f, "").split()
        p, g = int(start), int(length)
        if version != "gap-v1" or p < 2 or g < 1:
            raise ValueError("Invalid header")
        mr = 0
        for i in range(1, g):
            offset, kind, value = next(f, "").split()
            n, a = p + i, int(value)
            if int(offset) != i:
                raise ValueError(f"Missing offset {i}")
            if kind == "D" and 1 < a < n and n % a == 0:
                continue
            if kind == "M" and n % 2 == 1 and 2 <= a <= n - 2 and not passes(n, a):
                mr += 1
                continue
            raise ValueError(f"Invalid witness at offset {i}")
        if f.read(1):
            raise ValueError("Extra certificate data")
    print(f"Proved {g-1} interior composites ({g-1-mr} divisors, {mr} strong witnesses)")
    return p, g


def proof_target(proof):
    # Check the data type before conversion to PARI. Strings can contain GP code.
    if type(proof) is int:
        return proof
    if not isinstance(proof, list) or not proof:
        raise ValueError("Malformed PARI certificate")
    for row in proof:
        if (not isinstance(row, list) or len(row) != 5 or not isinstance(row[4], list)
                or len(row[4]) != 2 or any(type(k) is not int for k in row[:4] + row[4])):
            raise ValueError("Invalid ECPP row")
    return proof[0][0]


def check_ends(p, g, path):
    endpoints = (p, p+g)
    for n in endpoints:
        if n != 2 and (n % 2 == 0 or any(not passes(n, a) for a in BASES if a < n-1)):
            raise ValueError(f"Composite endpoint {n}")
    if path is not None:
        if pari is None:
            raise ValueError("Install cypari2 for endpoint proof validation")
        proofs = json.loads(path.read_text(encoding="ascii"))
        if not isinstance(proofs, list) or len(proofs) != 2:
            raise ValueError("Expected two endpoint proofs")
        for proof, n in zip(proofs, endpoints):
            if proof_target(proof) != n or not pari.primecertisvalid(proof):
                raise ValueError(f"Invalid prime certificate for {n}")
        print("Proved both endpoints prime with PARI primecertisvalid")
    elif p + g < 2**64:
        print("Both endpoints prime by deterministic Miller-Rabin below 2^64")
    else:
        print("Both endpoints pass 16 fixed strong probable-prime tests. No proofs supplied.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("proof", type=Path, nargs="?")
    args = parser.parse_args()
    p, g = check_interior(args.certificate)
    check_ends(p, g, args.proof)
    with localcontext() as ctx:
        ctx.prec = 50
        print(f"P={p}\nQ={p+g}\nG={g}\nMerit={Decimal(g)/Decimal(p).ln():.30f}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        raise SystemExit(f"Rejected: {exc}")
