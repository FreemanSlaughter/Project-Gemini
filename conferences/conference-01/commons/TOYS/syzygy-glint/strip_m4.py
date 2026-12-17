"""Fourth moment of S_B(t) = sum_{theta, y} (theta/B) e_B(t y^2 / theta) over F_3[T].

theta in V_m minus 0, y in V_f minus 0, f = m/2, B prime of degree beta.
f_B(x) = sum of (theta/B) over (theta, y) with y^2 / theta = x mod B.
Fourier transform over the additive group F_3^beta of residues mod B.
Reports kurtosis = 3^beta * sum_t |F(t)|^4 / (sum_t |F(t)|^2)^2, with and without t = 0.
Complex Gaussian value: 2.
Usage: python3 -I strip_m4.py M SAMPLES SEED BETA_MIN BETA_MAX
"""
import sys
import os
import random
import itertools
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ladder_f3 import build  # noqa: E402
from ltwist import mul, mod, powmod, from_idx  # noqa: E402

Q = 3


def box(length):
    """All nonzero polys of degree < length."""
    out = []
    for t in itertools.product(range(Q), repeat=length):
        p = list(t)
        while p and p[-1] == 0:
            p.pop()
        if p:
            out.append(p)
    return out


def to_int(p, beta):
    v = 0
    for c in reversed(p):
        v = v * Q + c
    return v


def is_prime(b):
    """Rabin test for monic b over F_3."""
    beta = len(b) - 1
    x = [0, 1]
    pows = [x]
    cur = x
    for _ in range(beta):
        cur = powmod(cur, Q, b)
        pows.append(cur)
    if pows[beta] != x:
        return False
    for q in (2, 3, 5, 7, 11, 13):
        if beta % q == 0 and beta > q - 1:
            d = beta // q
            diff = pows[d][:]
            while len(diff) < 2:
                diff.append(0)
            diff[1] = (diff[1] - 1) % Q
            while diff and diff[-1] == 0:
                diff.pop()
            g, h = b, diff
            while h:
                g, h = h, mod(g, h)
            if len(g) != 1:
                return False
    return True


def random_primes(beta, count):
    out = []
    while len(out) < count:
        b = [random.randrange(Q) for _ in range(beta)] + [1]
        if is_prime(b):
            out.append(b)
    return out


def main():
    m = int(sys.argv[1])
    samples = int(sys.argv[2])
    random.seed(int(sys.argv[3]))
    bmin = int(sys.argv[4])
    bmax = int(sys.argv[5])
    f = m // 2
    thetas = box(m)
    ys = box(f)
    y2 = [mul(y, y) for y in ys]
    print("m=%d f=%d  pairs=%d" % (m, f, len(thetas) * len(ys)), flush=True)
    for beta in range(bmin, bmax + 1):
        plist = random_primes(beta, samples)
        kurt = []
        kurt0 = []
        coll = []
        for b in plist:
            size = Q ** beta
            arr = np.zeros(size)
            for th in thetas:
                inv = powmod(th, size - 2, b)
                leg = powmod(th, (size - 1) // 2, b)
                s = 1.0 if leg == [1] else -1.0
                for q in y2:
                    x = mod(mul(q, inv), b)
                    # little-endian digits so that index digits match coefficients
                    arr[to_int(x, beta)] += s
            # numpy reshape is big-endian in the index, addition is still coordinatewise
            F = np.fft.fftn(arr.reshape((Q,) * beta))
            a2 = np.abs(F) ** 2
            s2 = a2.sum()
            s4 = (a2 ** 2).sum()
            kurt.append(size * s4 / s2 ** 2)
            z = a2.flat[0]
            kurt0.append(size * (s4 - z * z) / (s2 - z) ** 2)
            coll.append((arr ** 2).sum() / (len(thetas) * len(ys)))
        print("beta=%2d x=%.3f primes=%3d  kurtosis mean=%.3f max=%.3f  without t=0 mean=%.3f  collision ratio=%.3f"
              % (beta, beta / m, len(plist), float(np.mean(kurt)), float(np.max(kurt)),
                 float(np.mean(kurt0)), float(np.mean(coll))), flush=True)


if __name__ == "__main__":
    main()
