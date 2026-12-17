"""Quick exact probe of monic degree-n Binary Goldbach P + Q = N over F_3[T].

Checks:
1. Exact counts R(N) = #{(P, Q) monic irred deg n : P + Q = N} for n = 5, 6, 7, 8.
2. Normalized ratio R(N) / (main_factor * S(N)) where S(N) is the Hardy-Littlewood
   singular series truncated at prime degree <= n // 2 (and also exact local product
   at deg <= 3).
3. Stingiest and richest normalized targets, and whether N' = 0 (N in F_3[T^3])
   shows any systematic bias when 3 | n (n = 6) or when deg(N') is small.
4. Fourier transform of the residual R(N) - expected(N) over the additive group
   of degree < n polynomials, bucketed by exact Hankel rank of the dual functional z.
"""

from collections import defaultdict
import math


def poly_mod_deg(a):
    return len(a) - 1


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_add(a, b):
    m = max(len(a), len(b))
    res = [0] * m
    for i in range(len(a)):
        res[i] = (res[i] + a[i]) % 3
    for i in range(len(b)):
        res[i] = (res[i] + b[i]) % 3
    return trim(res)


def poly_sub(a, b):
    m = max(len(a), len(b))
    res = [0] * m
    for i in range(len(a)):
        res[i] = (res[i] + a[i]) % 3
    for i in range(len(b)):
        res[i] = (res[i] - b[i]) % 3
    return trim(res)


def poly_mul(a, b):
    if a == [0] or b == [0]:
        return [0]
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % 3
    return trim(res)


def poly_rem(a, b):
    a = list(a)
    db = len(b) - 1
    inv_lb = b[-1]  # in F_3*, x^{-1} = x
    while len(a) - 1 >= db and a != [0]:
        shift = len(a) - 1 - db
        coef = (a[-1] * inv_lb) % 3
        for i in range(db + 1):
            a[shift + i] = (a[shift + i] - coef * b[i]) % 3
        trim(a)
    return a


def poly_gcd(a, b):
    while b != [0]:
        a, b = b, poly_rem(a, b)
    # make monic
    if a != [0]:
        inv = a[-1]
        a = [(x * inv) % 3 for x in a]
    return a


def poly_powmod(base, exp, mod):
    res = [1]
    b = poly_rem(base, mod)
    while exp > 0:
        if exp & 1:
            res = poly_rem(poly_mul(res, b), mod)
        b = poly_rem(poly_mul(b, b), mod)
        exp >>= 1
    return res


def is_irred(f):
    d = len(f) - 1
    if d <= 0:
        return False
    if d == 1:
        return True
    # Rabin irreducibility test over F_3
    # Compute distinct prime divisors of d
    primes = []
    tmp = d
    p = 2
    while p * p <= tmp:
        if tmp % p == 0:
            primes.append(p)
            while tmp % p == 0:
                tmp //= p
        p += 1
    if tmp > 1:
        primes.append(tmp)

    # Check T^{3^d} == T mod f
    # Do iterative cubing mod f
    x = [0, 1]
    cur = list(x)
    pows = {}
    needed = set(d // q for q in primes)
    for step in range(1, d + 1):
        cur = poly_powmod(cur, 3, f)
        if step in needed:
            pows[step] = list(cur)
    if poly_sub(cur, x) != [0]:
        return False
    for m in needed:
        g = poly_gcd(poly_sub(pows[m], x), f)
        if len(g) > 1:
            return False
    return True


def int_to_coeffs(idx, n, lc=1):
    # idx in 0..3^n - 1 -> [c_0, ..., c_{n-1}, lc]
    c = [0] * (n + 1)
    v = idx
    for i in range(n):
        c[i] = v % 3
        v //= 3
    c[n] = lc
    return c


def coeffs_to_int(c, n):
    v = 0
    for i in range(n - 1, -1, -1):
        v = v * 3 + c[i]
    return v


def deriv_deg(c):
    # c has length n+1, derivative has coeff i*c_i at T^{i-1}
    d = -1
    for i in range(1, len(c)):
        if (i * c[i]) % 3 != 0:
            d = i - 1
    return d


def poly_str(c):
    terms = []
    for i in range(len(c) - 1, -1, -1):
        v = c[i]
        if v == 0:
            continue
        if i == 0:
            terms.append(str(v))
        elif i == 1:
            terms.append("T" if v == 1 else "2T")
        else:
            terms.append(f"T^{i}" if v == 1 else f"2T^{i}")
    return " + ".join(terms) if terms else "0"


def all_monic_irreds(deg):
    res = []
    for idx in range(3 ** deg):
        c = int_to_coeffs(idx, deg, lc=1)
        if is_irred(c):
            res.append((idx, c))
    return res


def hankel_rank_f3(seq):
    # Compute exact rank over F_3 of the Hankel matrix H_{i,j} = seq[i+j]
    # for 0 <= i, j < m where m = (len(seq) + 1) // 2.
    n = len(seq)
    rows = n // 2
    cols = n - rows
    # Build rows x cols matrix over F_3
    mat = [[seq[i + j] % 3 for j in range(cols)] for i in range(rows)]
    rank = 0
    for col in range(cols):
        pivot = -1
        for r in range(rank, rows):
            if mat[r][col] != 0:
                pivot = r
                break
        if pivot == -1:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        inv = mat[rank][col]  # in F_3*
        for r in range(rank + 1, rows):
            if mat[r][col] != 0:
                fac = (mat[r][col] * inv) % 3
                for c in range(col, cols):
                    mat[r][c] = (mat[r][c] - fac * mat[rank][c]) % 3
        rank += 1
    return rank


def singular_series_table(n, small_primes):
    # Singular series S(N) for monic P + Q = N over F_3[T]:
    # S(N) = prod_{P} (1 - (|P|-1)^{-2})^{-1} * prod_{P | N} ...
    # Exact local factor at prime P of norm q_P = 3^{deg P}:
    # random pair in (F_3[T]/P)^* has size (q_P - 1)^2.
    # Solutions to x + y = N mod P with x, y != 0:
    #   if P | N: q_P - 1 solutions (ratio to uniform q_P^{-1}: q_P / (q_P - 1))
    #   if P not| N: q_P - 2 solutions (ratio: q_P (q_P - 2) / (q_P - 1)^2)
    # Wait: base density of (P, Q) is pi(n)^2 / 3^n, so local factor is
    #   if P | N: q_P / (q_P - 1)
    #   if P not| N: q_P * (q_P - 2) / (q_P - 1)^2
    base = 1.0
    for _, pc in small_primes:
        qp = 3 ** (len(pc) - 1)
        base *= qp * (qp - 2) / ((qp - 1) ** 2)
    ratios = []
    for _, pc in small_primes:
        qp = 3 ** (len(pc) - 1)
        # multiplier when P | N vs P not| N is (q_P - 1) / (q_P - 2)
        ratios.append((pc, (qp - 1.0) / (qp - 2.0)))

    total = 3 ** n
    S = [base] * total
    for idx in range(total):
        c = int_to_coeffs(idx, n, lc=2)
        val = base
        for pc, mult in ratios:
            if poly_rem(c, pc) == [0]:
                val *= mult
        S[idx] = val
    return S


def run_probe(n):
    irreds = all_monic_irreds(n)
    pi_n = len(irreds)
    total = 3 ** n
    counts = [0] * total
    # Fast vector addition in base 3 using coefficients
    coeff_list = [c[:n] for _, c in irreds]
    # Precompute base-3 powers
    p3 = [3 ** i for i in range(n)]
    # Count ordered pairs (P, Q)
    for i in range(pi_n):
        ci = coeff_list[i]
        # diagonal i == i
        idx_d = 0
        for k in range(n):
            idx_d += ((2 * ci[k]) % 3) * p3[k]
        counts[idx_d] += 1
        for j in range(i + 1, pi_n):
            cj = coeff_list[j]
            idx = 0
            for k in range(n):
                idx += ((ci[k] + cj[k]) % 3) * p3[k]
            counts[idx] += 2

    # Small primes up to deg min(4, n // 2 + 1)
    small_primes = []
    max_d = min(4, n - 1)
    for d in range(1, max_d + 1):
        small_primes.extend(all_monic_irreds(d))
    S = singular_series_table(n, small_primes)

    mean_count = (pi_n * pi_n) / total
    ratios = []
    by_ddeg = defaultdict(list)
    for idx in range(total):
        c = int_to_coeffs(idx, n, lc=2)
        exp_val = mean_count * S[idx]
        r = counts[idx] / exp_val
        dd = deriv_deg(c)
        ratios.append((r, counts[idx], exp_val, dd, idx, c))
        by_ddeg[dd].append((r, counts[idx], exp_val))

    ratios.sort()
    print(f"=== F_3[T], degree n = {n}, pi(n) = {pi_n}, mean R(N) = {mean_count:.2f} ===")
    print("  5 STINGIEST normalized targets (R(N) / (mean * S(N))):")
    for r, cnt, ev, dd, idx, c in ratios[:5]:
        print(f"    ratio={r:.4f}  R={cnt:5d}  exp={ev:7.2f}  deg(N')={dd:2d}  N={poly_str(c)}")
    print("  5 RICHEST normalized targets:")
    for r, cnt, ev, dd, idx, c in ratios[-5:]:
        print(f"    ratio={r:.4f}  R={cnt:5d}  exp={ev:7.2f}  deg(N')={dd:2d}  N={poly_str(c)}")
    print("  Mean normalized ratio by deg(N'):")
    for dd in sorted(by_ddeg.keys()):
        vals = by_ddeg[dd]
        avg_r = sum(v[0] for v in vals) / len(vals)
        min_r = min(v[0] for v in vals)
        max_r = max(v[0] for v in vals)
        print(f"    deg(N')={dd:2d} (count={len(vals):4d}): mean_ratio={avg_r:.4f}  min={min_r:.4f}  max={max_r:.4f}")

    # For n <= 6, also compute exact F_3 Fourier transform of R(N) - exp(N)
    # and group L2 energy by Hankel rank of frequency z
    if n <= 6:
        import cmath
        w = cmath.exp(2j * cmath.pi / 3.0)
        # Fast Walsh-Hadamard-like radix-3 FFT over F_3^n
        arr = [complex(counts[idx] - mean_count * S[idx], 0.0) for idx in range(total)]
        # Also raw R(N)
        raw = [complex(counts[idx], 0.0) for idx in range(total)]
        for target_arr, label in [(arr, "residual R-exp"), (raw, "raw R")]:
            a = list(target_arr)
            step = 1
            for _ in range(n):
                for base in range(0, total, 3 * step):
                    for k in range(step):
                        x0 = a[base + k]
                        x1 = a[base + k + step]
                        x2 = a[base + k + 2 * step]
                        a[base + k] = x0 + x1 + x2
                        a[base + k + step] = x0 + w * x1 + (w * w) * x2
                        a[base + k + 2 * step] = x0 + (w * w) * x1 + w * x2
                step *= 3
            energy_by_rank = defaultdict(float)
            count_by_rank = defaultdict(int)
            max_by_rank = defaultdict(float)
            top_freqs = []
            for zidx in range(total):
                # digits of zidx give functional z_0..z_{n-1}
                zseq = int_to_coeffs(zidx, n, lc=0)[:n]
                rk = hankel_rank_f3(zseq)
                mag = abs(a[zidx])
                energy_by_rank[rk] += mag * mag
                count_by_rank[rk] += 1
                if mag > max_by_rank[rk]:
                    max_by_rank[rk] = mag
                top_freqs.append((mag, rk, zseq))
            tot_e = sum(energy_by_rank.values())
            print(f"  Fourier L2 energy of {label} by Hankel rank (total E={tot_e:.2e}):")
            for rk in sorted(energy_by_rank.keys()):
                frac = energy_by_rank[rk] / tot_e if tot_e > 0 else 0.0
                print(f"    rank={rk} (#z={count_by_rank[rk]:4d}): L2_frac={frac:.4f}  max|hat|={max_by_rank[rk]:.2f}")
            top_freqs.sort(reverse=True)
            print(f"  Top 5 frequencies of {label}:")
            for mag, rk, zseq in top_freqs[:5]:
                print(f"    |hat|={mag:8.2f}  rank={rk}  z={zseq}")


if __name__ == "__main__":
    for deg in [5, 6, 7]:
        run_probe(deg)
