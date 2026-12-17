"""Check the hook-ladder identity on every cycle type of S_n, n <= 12.

Claim: with h_k = chi_{(n-k,1^k)}(sigma) and cycle lengths l_i,
  sum_k h_k t^k = prod_i (1 - (-t)^{l_i}) / (1 + t),
  sum_k (-1)^k h_k = n if sigma is an n-cycle, else 0,
  h_{n-1} = sign(sigma) = (-1)^(n - #cycles).
The generating function is checked against Murnaghan-Nakayama independently.
"""
from functools import lru_cache


def parts(n, m=None):
    m = n if m is None else m
    if n == 0:
        yield ()
        return
    for a in range(min(n, m), 0, -1):
        for r in parts(n - a, a):
            yield (a,) + r


def hooks_gf(ls):
    p = [1]
    for l in ls:
        q = p + [0] * l
        s = -((-1) ** l)
        for i, c in enumerate(p):
            q[i + l] += s * c
        p = q
    out, r = [], 0
    for c in p[:-1]:
        r = c - r
        out.append(r)
    assert p[-1] - r == 0
    return out


@lru_cache(maxsize=None)
def mn_hook(a, b, ls):
    """Character of hook (a+1, 1^b) (arm a, leg b) at cycle type ls, by Murnaghan-Nakayama."""
    if not ls:
        return 1 if (a == 0 and b == 0) else 0
    l, rest = ls[0], ls[1:]
    n = a + b + 1
    if l == n:
        return (-1) ** b
    tot = 0
    if a >= l:
        tot += mn_hook(a - l, b, rest)
    if b >= l:
        tot += (-1) ** (l - 1) * mn_hook(a, b - l, rest)
    return tot


def main():
    ok_gf = ok_alt = ok_top = ok_flip = True
    count = 0
    for n in range(1, 13):
        for ls in parts(n):
            count += 1
            h = hooks_gf(ls)
            assert len(h) == n
            mn = [mn_hook(n - 1 - k, k, ls) for k in range(n)]
            ok_gf &= h == mn
            alt = sum((-1) ** k * c for k, c in enumerate(h))
            ok_alt &= alt == (n if len(ls) == 1 else 0)
            sgn = (-1) ** (n - len(ls))
            ok_top &= h[n - 1] == sgn
            ok_flip &= all(h[n - 1 - k] == sgn * h[k] for k in range(n))
    print("cycle types checked:", count)
    print("generating function matches Murnaghan-Nakayama:", ok_gf)
    print("alternating sum is n * [n-cycle]:", ok_alt)
    print("top rung is sign:", ok_top)
    print("rung n-1-k is sign times rung k:", ok_flip)


if __name__ == "__main__":
    main()
