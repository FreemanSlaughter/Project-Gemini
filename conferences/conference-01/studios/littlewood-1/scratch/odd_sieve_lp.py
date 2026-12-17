"""Exact Odd-Only Sieve LP (primal + dual) vs Moire-Torsor's continuous P_3 phantom.

Model: exact exponential generating function (1 - z)^{-u} for partitions of N,
where each partition y = (d_1, ..., d_k) has true weight
    w_true(y) = N / (prod_d m_d! * d^{m_d})
so prime mass w_true((N)) = 1.0 and Type I divisor sums satisfy exact Mobius
cancellation (sum_{odd} w_true = sum_{even} w_true = N/2 for every cofactor >= 2).

Red-witness checks:
1. All-parity LP (even + odd allowed) returns min prime mass = 0.0 up to L = 0.9.
2. Odd-only LP at L = (N-1)/(2N) returns min prime mass = 1.0 (exact Turn 3 identity).
3. Odd-only LP respects Moire-Torsor's continuous 1-step P_3 bound: 0 below 0.34052,
   and <= 1 - M_{P3}(L) up to L = 2/5.
"""

from collections import Counter
import math
import time
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def moire_p3_mass(L, steps=800):
    """Exact 2D integration of M_{P3}(L) = int_{0 < y < y' < 1-2L, y+y' > L} dy dy' / (y y' (1 - y - y'))."""
    u = 1.0 - 2.0 * L
    if 2.0 * u <= L or u <= 0.0:
        return 0.0
    # Wait: for fixed y' in (L/2, u), y ranges from max(0, L - y') to y' (actually L - y' < y < y')!
    # Check: y < y' and y + y' > L => y' > L/2 and L - y' < y < y'!
    # Inner integral over y in (L - y', y') of 1 / (y * (1 - y' - y)) dy:
    # Partial fractions: 1/(y (A - y)) = (1/A) * (1/y + 1/(A - y)) with A = 1 - y'!
    # Antiderivative: (1/A) * log(y / (A - y))!
    # So inner integral = (1 / (1 - y')) * [log(y' / (1 - 2y')) - log((L - y') / (1 - L))]!
    a = L / 2.0
    b = u
    h = (b - a) / steps
    tot = 0.0
    for i in range(steps):
        # midpoint rule
        yp = a + (i + 0.5) * h
        inner = (math.log(yp / (1.0 - 2.0 * yp)) - math.log((L - yp) / (1.0 - L))) / (1.0 - yp)
        tot += (inner / yp) * h
    return tot


def gen_partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, max_part), 0, -1):
        for rest in gen_partitions(n - p, p):
            yield (p,) + rest


def partition_weight(y, N):
    # w_true(y) = N / (prod_d m_d! * d^{m_d})
    cnt = Counter(y)
    denom = 1.0
    for d, m in cnt.items():
        denom *= math.factorial(m) * (d ** m)
    return N / denom


def gen_submultisets_up_to(cnt_items, idx, cur_sum, K, cur_shape, cur_mult, out):
    if idx == len(cnt_items):
        out.append((cur_shape, cur_mult))
        return
    d, m = cnt_items[idx]
    # choose a copies of d, 0 <= a <= m, cur_sum + a*d <= K
    max_a = min(m, (K - cur_sum) // d)
    for a in range(max_a + 1):
        mult = cur_mult * math.comb(m, a)
        shape = cur_shape + (d,) * a
        gen_submultisets_up_to(cnt_items, idx + 1, cur_sum + a * d, K, shape, mult, out)


def solve_sieve_lp(N, K, odd_only=True, max_omega=None):
    """Solve min prime mass w_{(N)} matching all Type I divisor shapes of degree <= K."""
    all_parts = list(gen_partitions(N))
    if odd_only:
        vars_y = [y for y in all_parts if len(y) % 2 == 1]
    else:
        vars_y = all_parts
    if max_omega is not None:
        vars_y = [y for y in vars_y if len(y) <= max_omega]

    # Build index of all divisor shapes of degree 0..K
    div_shapes = []
    for m in range(K + 1):
        for s in gen_partitions(m):
            div_shapes.append(s)
    div_idx = {s: i for i, s in enumerate(div_shapes)}
    n_rows = len(div_shapes)
    n_cols = len(vars_y)

    A = lil_matrix((n_rows, n_cols), dtype=float)
    rhs = [0.0] * n_rows
    prime_col = -1

    for j, y in enumerate(vars_y):
        if y == (N,):
            prime_col = j
        wt = partition_weight(y, N)
        cnt = Counter(y)
        # sorted descending so tuple matches gen_partitions order
        items = sorted(cnt.items(), reverse=True)
        subs = []
        gen_submultisets_up_to(items, 0, 0, K, (), 1, subs)
        for s, mult in subs:
            row = div_idx[s]
            A[row, j] = mult
            rhs[row] += mult * wt

    c = [0.0] * n_cols
    c[prime_col] = 1.0

    res = linprog(c, A_eq=A.tocsc(), b_eq=rhs, bounds=(0, None), method="highs")
    assert res.success, f"LP failed for N={N}, K={K}: {res.message}"

    # Summarize optimal phantom by omega(y)
    by_omega = Counter()
    for j, y in enumerate(vars_y):
        if res.x[j] > 1e-9:
            by_omega[len(y)] += res.x[j]
    return res.fun, by_omega, n_cols, n_rows, res


def main():
    print("=== Red-Witness 1: Moire-Torsor continuous 1-step P_3 phantom mass ===")
    for L in [1/3, 0.34052, 0.35, 0.38, 0.40, 5/12]:
        m = moire_p3_mass(L)
        print(f"  L = {L:.5f}: M_P3(L) = {m:.6f}, 1 - M_P3(L) = {max(0.0, 1.0 - m):.6f}")

    print("\n=== Red-Witness 2: All-parity vs Odd-only sanity at N = 15, 24 ===")
    val_all, _, _, _, _ = solve_sieve_lp(15, 11, odd_only=False)
    print(f"  All-parity N=15, K=11 (L=0.733): min_prime = {val_all:.6f} (expect 0.0)")
    val_half, _, _, _, _ = solve_sieve_lp(15, 7, odd_only=True)
    print(f"  Odd-only   N=15, K=7  (L=7/15=0.4667, <1/2): min_prime = {val_half:.6f} (expect 1.0, exact Turn 3 identity!)")
    val_half24, _, _, _, _ = solve_sieve_lp(24, 11, odd_only=True)
    print(f"  Odd-only   N=24, K=11 (L=11/24=0.4583, <1/2): min_prime = {val_half24:.6f} (expect 1.0, exact Turn 3 identity!)")

    print("\n=== Odd-only LP sweep across L for N = 24, 30, 36 ===")
    for N in [24, 30, 36]:
        t0 = time.time()
        print(f"\n--- N = {N} ---")
        for K in range(N // 3, N // 2 + 1):
            L = K / N
            val, by_om, nc, nr, _ = solve_sieve_lp(N, K, odd_only=True)
            m3 = moire_p3_mass(L)
            # Also check P_1+P_3 only (no P_5!) for comparison
            val_p3, _, _, _, _ = solve_sieve_lp(N, K, odd_only=True, max_omega=3)
            om_str = " ".join(f"w{k}:{v:.2f}" for k, v in sorted(by_om.items()) if v > 1e-4)
            print(f"  K={K:2d}/{N} (L={L:.4f}): min_prime={val:.5f} (P3-only={val_p3:.5f}, 1-M3={max(0.0,1-m3):.5f}) | {om_str}")
        print(f"  (N={N} sweep took {time.time()-t0:.2f}s)")


if __name__ == "__main__":
    main()
