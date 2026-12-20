"""Create or check a certificate for a single gap between consecutive primes.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
"""
import argparse
from decimal import Decimal, localcontext
import json
from math import isqrt
from pathlib import Path

FORMAT = "prime-gap-lucas-1"
DIRECT = 65536


def require(test, message):
    if not test:
        raise ValueError(message)


def integer(n, name):
    require(type(n) is int, "Expected an integer for " + name)
    return n


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def strong_witness(n, base):
    """True only when base proves odd n composite by a strong test."""
    if n < 5 or n % 2 == 0 or not 2 <= base < n:
        return False
    d = n - 1
    while d % 2 == 0:
        d //= 2
    x = pow(base, d, n)
    if x == 1:
        return False
    while d < n - 1:
        if x == n - 1:
            return False
        x = x * x % n
        d *= 2
    return True


def prove_prime(n, certs, proved):
    """Check that the supplied unit has order n-1 in (Z/nZ)*."""
    if n <= DIRECT:
        require(small_prime(n), f"Composite leaf {n}")
        return
    proof = certs.pop(str(n), None)
    require(type(proof) is dict and set(proof) == {"base", "factors"}, f"Bad proof for {n}")
    a = integer(proof["base"], "base")
    factors = proof["factors"]
    require(type(factors) is list and factors, f"Missing factors for {n}")
    require(1 < a < n and pow(a, n - 1, n) == 1, f"Fermat test failed for {n}")
    rest = n - 1
    previous = 1
    for q in factors:
        integer(q, "factor")
        require(previous < q <= rest and rest % q == 0, f"Bad factor of {n}-1")
        # Each distinct prime factor need only appear once.
        if q not in proved:
            prove_prime(q, certs, proved)
            proved.add(q)
        require(pow(a, (n - 1) // q, n) != 1, f"Order test failed for {n} at {q}")
        while rest % q == 0:
            rest //= q
        previous = q
    require(rest == 1, f"Incomplete factorization of {n}-1")


def check(data):
    """Verify endpoints and every interior offset, returning (lower prime, upper prime)."""
    require(type(data) is dict and set(data) == {"format", "lower", "upper", "primes", "interior"},
            "Unexpected certificate fields")
    require(data["format"] == FORMAT, "Unknown certificate format")
    p = integer(data["lower"], "lower")
    q = integer(data["upper"], "upper")
    require(2 <= p < q, "Invalid endpoint order")
    certs = data["primes"]
    inside = data["interior"]
    require(type(certs) is dict, "Invalid prime proof data")
    require(type(inside) is list and len(inside) == q - p - 1, "Incorrect interior length")
    unused = certs.copy()
    proved = set()
    for endpoint in (p, q):
        prove_prime(endpoint, unused, proved)
        proved.add(endpoint)
    require(not unused, "Unused prime proof data")
    for n, w in enumerate(inside, p + 1):
        integer(w, "witness")
        valid = (1 < w < n and n % w == 0) if w > 0 else strong_witness(n, -w)
        require(valid, f"Bad witness at {n}")
    return p, q


def create(p, gap):
    """SymPy helps construct certificates. The checker never imports it."""
    from sympy import factorint, isprime, primerange
    q = p + gap
    require(gap > 0 and p >= 2 and isprime(p) and isprime(q), "Endpoints must be prime")
    proofs = {}

    def build(n):
        if n <= DIRECT or str(n) in proofs:
            return
        factors = sorted(map(int, factorint(n - 1)))
        for r in factors:
            build(r)
        for a in range(2, n):
            if pow(a, n - 1, n) != 1:
                raise ValueError(f"Composite endpoint or factor {n}")
            if all(pow(a, (n - 1) // r, n) != 1 for r in factors):
                proofs[str(n)] = {"base": a, "factors": factors}
                return
        raise ValueError(f"No Lucas witness for {n}")

    build(p)
    build(q)
    inside = [0] * (gap - 1)
    for r in primerange(2, 4096):
        r = int(r)
        first = max(r * r, p + 1 + (-p - 1) % r)
        for j in range(first - p - 1, len(inside), r):
            if inside[j] == 0:
                inside[j] = r
    for j, w in enumerate(inside):
        if w:
            continue
        n = p + 1 + j
        for a in range(2, min(n, 1024)):
            if strong_witness(n, a):
                inside[j] = -a
                break
        else:
            raise ValueError(f"Interior prime or unresolved integer {n}")
    return {"format": FORMAT, "lower": p, "upper": q, "primes": proofs, "interior": inside}


def unique(items):
    d = dict(items)
    require(len(d) == len(items), "Duplicate JSON field")
    return d


def report(filename):
    data = json.loads(filename.read_text(), object_pairs_hook=unique)
    p, q = check(data)
    count = sum(w > 0 for w in data["interior"])
    print(f"Lower prime {p}")
    print(f"Upper prime {q}")
    with localcontext() as ctx:
        ctx.prec = 48
        print(f"Gap {q-p} merit {Decimal(q-p)/Decimal(p).ln():.15f}")
    print(f"Interior composites {q-p-1} divisors {count} strong witnesses {q-p-1-count}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="action", required=True)
    new = sub.add_parser("create", help="Construct and check a new certificate")
    new.add_argument("lower", type=int)
    new.add_argument("gap", type=int)
    new.add_argument("output", type=Path)
    verify = sub.add_parser("verify", help="Check existing certificates using the standard library")
    verify.add_argument("files", type=Path, nargs="+")
    opt = cli.parse_args()
    if opt.action == "create":
        data = create(opt.lower, opt.gap)
        check(data)
        opt.output.write_text(json.dumps(data, separators=(",", ":")) + "\n")
        report(opt.output)
    else:
        for filename in opt.files:
            report(filename)


if __name__ == "__main__":
    main()
