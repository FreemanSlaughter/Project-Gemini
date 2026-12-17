"""Direct statistics of C(a) = #{w in V_v : a w^2 mod B has degree < beta - M} over F_3[T].

B prime of degree beta, a over all nonzero residues, v = beta - Y, Y = M/2 (M = m).
Uniform-string mean b = 3^(v - M). Reports the family mean, and central moments about the
family mean, against the Poisson values (variance b, third b, fourth 3 b^2 + b).
Single process, numpy, chunked. m=6, beta=11 takes about a minute.
Usage: python3 -I ccount.py M BETA SAMPLES SEED
"""
import sys
import os
import random
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ltwist import mod  # noqa: E402
from strip_m4 import random_primes  # noqa: E402

Q = 3


def all_digits(k):
    """(3^k, k) array, row i = base-3 digits of i, low digit first."""
    idx = np.arange(Q ** k, dtype=np.int64)
    out = np.empty((Q ** k, k), dtype=np.float32)
    for i in range(k):
        out[:, i] = idx % Q
        idx //= Q
    return out


def main():
    m = int(sys.argv[1])
    beta = int(sys.argv[2])
    samples = int(sys.argv[3])
    random.seed(int(sys.argv[4]))
    y = m // 2
    v = beta - y
    b = float(Q) ** (v - m)
    w_digits = all_digits(v)
    # convolution coefficients of w^2, degrees 0..2v-2
    conv = np.zeros((Q ** v, 2 * v - 1), dtype=np.float32)
    for i in range(v):
        for j in range(v):
            conv[:, i + j] += w_digits[:, i] * w_digits[:, j]
    conv %= Q
    a_digits = all_digits(beta)[1:]
    chunk = max(1, (1 << 25) // Q ** v)
    rows = []
    for bpoly in random_primes(beta, samples):
        # r[n] = T^n mod B as a length-beta vector
        r = np.zeros((2 * beta - 1, beta), dtype=np.float32)
        for n in range(2 * beta - 1):
            p = mod([0] * n + [1], bpoly)
            for k, c in enumerate(p):
                r[n, k] = c
        sq = (conv @ r[:2 * v - 1]) % Q  # (3^v, beta): w^2 mod B
        counts = np.empty(a_digits.shape[0], dtype=np.int64)
        hs = []
        for pos in range(beta - m, beta):
            h = np.empty((beta, beta), dtype=np.float32)
            for j in range(beta):
                for k in range(beta):
                    h[j, k] = r[j + k, pos]
            hs.append(h)
        for start in range(0, a_digits.shape[0], chunk):
            a = a_digits[start:start + chunk]
            ok = np.ones((a.shape[0], sq.shape[0]), dtype=bool)
            for h in hs:
                x = (a @ h) % Q
                ok &= ((x @ sq.T) % Q) == 0
            counts[start:start + chunk] = ok.sum(axis=1)
        c = counts.astype(np.float64)
        mean = c.mean()
        d = c - mean
        var = (d ** 2).mean()
        m3 = (d ** 3).mean()
        m4 = (d ** 4).mean()
        rows.append((mean, var, m3, m4, c.max()))
    arr = np.array(rows)
    mean, var, m3, m4, cmax = arr.mean(axis=0)
    print("m=%d beta=%d x=%.3f v=%d primes=%d  b=%.4f" % (m, beta, beta / m, v, samples, b))
    print("  family mean=%.4f  mean-b=%.4f" % (mean, mean - b))
    print("  variance=%.4f  Poisson %.4f  ratio %.3f" % (var, b, var / b))
    print("  third central=%.4f  Poisson %.4f  ratio %.3f" % (m3, b, m3 / b))
    print("  fourth central=%.4f  Poisson %.4f  ratio %.3f" % (m4, 3 * b * b + b, m4 / (3 * b * b + b)))
    print("  kurtosis=%.3f  max C=%d" % (m4 / var ** 2, int(cmax)))


if __name__ == "__main__":
    main()
