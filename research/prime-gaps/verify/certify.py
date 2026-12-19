"""Make two full PARI primecert certificates, independent of the gap search."""

import argparse
import json
import sys
from pathlib import Path

from cypari2 import Pari

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p", type=int)
    parser.add_argument("g", type=int)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    if args.p < 2 or args.g < 1:
        parser.error("Require p >= 2 and g >= 1")
    pari = Pari()
    pari.allocatemem(64 * 1048576, 512 * 1048576, silent=True)
    print("PARI", ".".join(map(str, pari.version())))
    proofs = []
    for n in (args.p, args.p + args.g):
        proof = pari.primecert(n)
        if not proof or not pari.primecertisvalid(proof):
            raise SystemExit(f"Failed to prove primality of {n}")
        proofs.append(proof.python())
        print(f"Proved {n} prime", flush=True)
    args.file.write_text(json.dumps(proofs) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
