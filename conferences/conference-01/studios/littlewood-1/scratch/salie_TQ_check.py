"""Red-witness check of the EXACT Salie identity for T_Q(a):
  T_Q(a) == eps_Q * 3^{m+l-q/2} * (a/Q) * M_Q(a) ?
and testing E_a[|T_Q(a)|^4] in the q > m + l (d > 5/12) regime!
"""
import cmath
import math
import random
from cofactor_reciprocity_probe import (
    OMEGA, p_deg, p_mul, p_mod, p_inv_mod, p_gcd, jacobi, e_frac,
    all_polys_lt, monics_of_deg, is_squarefree, p_trim
)


def check_salie_exact():
    for m, l, q in [(2, 1, 4), (2, 1, 5), (2, 1, 6)]:
        Qs = [Q for Q in monics_of_deg(q) if is_squarefree(Q)]
        random.seed(7 + q)
        Q = random.choice(Qs)
        # Note: in 012, theta ranges over ALL deg theta < m (with psi(-theta_{m-1})),
        # NOT just deg theta == m-1! Let's check BOTH deg theta < m AND deg theta == m-1!
        ts_all = [t for t in all_polys_lt(m) if t]
        ys = all_polys_lt(l)
        t_data = []
        for t in ts_all:
            invt = p_inv_mod(t, Q)
            if invt is None:
                continue
            # Use (t / Q) directly (remember by reciprocity (Q / t_mon) = +- (t_mon / Q) for fixed deg t!)
            jq = jacobi(t, Q)
            t_top = t[m - 1] if len(t) == m else 0
            psi = OMEGA ** ((-t_top) % 3)
            vals = [p_mod(p_mul(invt, p_mul(y, y)), Q) for y in ys]
            t_data.append((psi * jq, vals))

        # Now compute T_Q(a) and compare with 3^{m+l-q/2} * M_Q(a)
        # where M_Q(a) = #{deg w < q-l, (w,Q)=1 : (inv(a)*w^2 mod Q) has deg == q-m and lead == 2 (i.e. -1)}
        # Wait: check exact sign of beta! sum_{deg t < m} e(-t_{m-1} + beta t / Q)
        # = sum_{deg t < m} e((beta - T^{q-m}) t / Q) != 0 iff deg(beta - T^{q-m}) < q - m
        # i.e. beta = T^{q-m} + V_{q-m} (monic of deg q-m!! Wait: check sign: -t_{m-1} = -(T^{q-m} t / Q)_{-1}!)
        # Wait: in e(alpha \bar t / Q), Fourier expansion is f(t) = (1/3^q) sum_beta hat_f(beta) e(-beta t / Q),
        # so hat_f(beta) = sum_x (x/Q) e((alpha \bar x + beta x)/Q), and sum_{deg t < m} e((-T^{q-m} - beta) t / Q)
        # vanishes unless beta = -T^{q-m} + V_{q-m} (deg == q-m, lead == 2)!
        s2 = 0.0
        s4 = 0.0
        cnt = 0
        exact_matches = 0
        scale = 3.0 ** (m + l - 0.5 * q)
        ws = [w for w in all_polys_lt(q - l) if w and p_deg(p_gcd(w, Q)) == 0]
        w2s = [p_mod(p_mul(w, w), Q) for w in ws]

        sample_as = [a for a in all_polys_lt(q) if a and p_deg(p_gcd(a, Q)) == 0]
        if len(sample_as) > 120:
            sample_as = random.sample(sample_as, 120)

        for a in sample_as:
            tot = 0j
            for weight, vals in t_data:
                inner = 0j
                for v in vals:
                    inner += e_frac(p_mul(a, v), Q)
                tot += weight * inner
            inva = p_inv_mod(a, Q)
            # Count M_Q(a) for beta = -T^{q-m} + V_{q-m} (lead 2, deg q-m) and +T^{q-m} + V_{q-m} (lead 1, deg q-m)
            # Wait: check whether Salie has v^2 = alpha * beta or -alpha * beta!
            # In F_3, sum_x (x/Q) e((alpha \bar x + beta x)/Q) = eps * 3^{q/2} (beta/Q) sum_{v^2 = alpha beta} e(2v/Q)!
            # Let's check both M_plus (lead 1) and M_minus (lead 2)!
            M_minus = 0
            M_plus = 0
            for w2 in w2s:
                beta = p_mod(p_mul(inva, w2), Q)
                if p_deg(beta) == q - m:
                    if beta[-1] == 2:
                        M_minus += 1
                    elif beta[-1] == 1:
                        M_plus += 1
            mag = abs(tot)
            if abs(mag - scale * M_minus) < 1e-6 or abs(mag - scale * M_plus) < 1e-6:
                exact_matches += 1
            s2 += mag ** 2
            s4 += mag ** 4
            cnt += 1

        avg2 = s2 / cnt
        avg4 = s4 / cnt
        bench_3q2 = (3.0 ** (0.5 * q)) ** 4  # 3^{2q}
        bench_sr = (3.0 ** (m + l)) ** 2     # 3^{2m + 2l} = 3^{3m}
        print(f"m={m}, l={l}, q={q} (q-m-l={q-m-l}): exact_salie_matches={exact_matches}/{cnt} | "
              f"avg|T|^4={avg4:.1f} vs 3^(2q)={bench_3q2:.1f} (ratio={avg4/bench_3q2:.3f}) vs 3^(2m+2l)={bench_sr:.1f} (ratio={avg4/bench_sr:.3f})")


if __name__ == "__main__":
    check_salie_exact()
