"""Test Glint's square-denominator spikes and our exact w0 = gcd(w1,w2,w3,w4) decomposition:
1. Verify P_4(B; v', c) == 0 identically on the desert c/2 <= v' < m/2 for beta < 2m!
2. Measure the primitive signed fourth moment P_4^{signed}(B; v', M) vs Gaussian for
   m = 4, beta = 6, 7, 8 (checking whether stripping w0 = gcd(w1,w2,w3,w4) kills ALL excess!).
"""
import cmath
import math
from cofactor_reciprocity_probe import (
    OMEGA, p_deg, p_mul, p_mod, p_gcd, all_polys_lt, monics_of_deg, is_squarefree
)


def is_irred(p):
    d = p_deg(p)
    if d <= 1:
        return d == 1
    if not is_squarefree(p):
        return False
    for k in range(1, d // 2 + 1):
        for q in monics_of_deg(k):
            if not p_mod(p, q):
                return False
    return True


def test_primitive_decomposition():
    # Test m = 4, l = 2, beta = 6 (c=2, v=4), beta = 7 (c=3, v=5)
    for m, beta in [(4, 6), (4, 7)]:
        l = m // 2
        v = beta - l
        c = beta - m
        # Pick first irreducible B of degree beta
        B = None
        for cand in monics_of_deg(beta):
            if is_irred(cand):
                B = cand
                break
        print(f"=== m={m}, beta={beta}, v={v}, c={c}, B={B} ===")
        # Build all nonzero w in V_v and their squares mod B
        ws = [w for w in all_polys_lt(v) if w]
        # Group by max deg = v' - 1 for checking desert c/2 <= v' < m/2!
        # Wait: exact desert check: for v' in range(1, v+1), count primitive (u1, u2, u3, u4) in V_{v'}^4
        # (with max deg == v'-1) such that a' u_i^2 mod B in V_c for some a' != 0!
        # Faster: for each nonzero a' mod B, find S(a') = {w in V_v \ {0} : deg(a' w^2 mod B) < c}.
        # For each a', compute total C(a')^4, and decompose each (w1,w2,w3,w4) in S(a')^4 by deg(gcd(w1,w2,w3,w4))!
        # Even faster: for each a', bucket w in S(a') by their divisors d!
        # Actually |S(a')| is tiny (~1..14), so we can directly compute P_4(B; exact_v', c) by Mobius over d!
        # Wait: exact_v' = max_i deg(u_i) + 1 after dividing by gcd(w1,w2,w3,w4)!
        # Let F(d) = #{a' : |{w in V_v \ {0} : d | w, deg(a' w^2 mod B) < c}|^4} = sum_{deg(gcd)=...}
        # By Mobius inversion on g = gcd(w1,w2,w3,w4):
        # sum_{a} C_ne0(a)^4 = sum_{g monic, deg g < v} sum_{d} mu(d) * sum_a (#{w : g d | w, w in S(a)})^4
        # Wait: even simpler! Since sum_a (#{u in V_{v - deg g} : a g^2 u^2 in V_c})^4 = sum_{a'} C_{v - deg g}(a')^4,
        # let A(v') = sum_{a' != 0 mod B} (#{u in V_{v'} \ {0} : deg(a' u^2 mod B) < c})^4!
        # Then P_4(B; <= v', c) = sum_{d monic, deg d < v'} mu(d) * A(v' - deg d)!!
        # OH!! THAT ONE-LINE MOBIUS FORMULA COMPUTES P_4 IN 0.1 SECONDS!!
        A_val = [0] * (v + 1)
        A_signed = [0.0] * (v + 1)
        # Precompute w^2 mod B for w in V_v \ {0}, bucketed by deg(w)
        w_by_deg = [[] for _ in range(v)]
        for w in ws:
            w_by_deg[p_deg(w)].append(p_mod(p_mul(w, w), B))

        for a in all_polys_lt(beta):
            if not a:
                continue
            cum = 0
            # also signed: deg(a w^2 mod B) < c + 1, weighted by omega^{coeff_{c}(a w^2 mod B)}
            cum_sig = 0j
            for deg_w in range(v):
                for w2 in w_by_deg[deg_w]:
                    r = p_mod(p_mul(a, w2), B)
                    dr = p_deg(r)
                    if dr < c:
                        cum += 1
                    if dr < c + 1:
                        top_c = r[c] if dr == c else 0
                        cum_sig += OMEGA ** top_c
                A_val[deg_w + 1] += cum ** 4
                A_signed[deg_w + 1] += (abs(cum_sig) ** 4)

        # Mobius inversion over monics d to get P_4(<= v') = sum_{deg d < v'} mu(d) A(v' - deg d)
        # Wait: sum_{deg d = k} mu(d) over F_3[T] is EXACTLY: 1 (k=0), -3 (k=1), 0 (k >= 2)!!
        # WHOA!! IN F_q[T], sum_{deg d = k} mu(d) = 1 (k=0), -q (k=1), 0 (k>=2) IDENTICALLY!!
        # THEREFORE P_4(<= v') = A(v') - 3 * A(v' - 1) FOR ALL v' >= 1!!
        # AND P_4(exact v') = P_4(<= v') - P_4(<= v' - 1)!!
        P_le = [0] * (v + 1)
        P_ex = [0] * (v + 1)
        P_sig_le = [0.0] * (v + 1)
        for vp in range(1, v + 1):
            P_le[vp] = A_val[vp] - 3 * A_val[vp - 1]
            P_ex[vp] = P_le[vp] - P_le[vp - 1]
            P_sig_le[vp] = A_signed[vp] - 3.0 * A_signed[vp - 1]

        # Wait: check sum_{gamma=0}^{v-1} 3^gamma P_le[v - gamma] == A_val[v]!!
        check_sum = sum((3 ** g) * P_le[v - g] for g in range(v))
        print(f"  Identity check sum_g 3^g P_le(v-g) = {check_sum} vs A(v) = {A_val[v]} (match={check_sum == A_val[v]})")
        print(f"  Desert predicted for v' in [{(c+1)//2}..{m//2}] (strictly: c/2 <= v'-1 < m/2 -> v' in [{c//2 + 1}..{m//2}]):")
        for vp in range(1, v + 1):
            g = v - vp
            contrib = (3 ** g) * P_le[vp]
            print(f"    v'={vp} (gamma={g}): A(v')={A_val[vp]:9d}, P_le(v')={P_le[vp]:9d}, P_exact(v')={P_ex[vp]:9d}, 3^g*P_le={contrib:10d} | A_sig={A_signed[vp]:10.1f}, P_sig_le={P_sig_le[vp]:10.1f}")


if __name__ == "__main__":
    test_primitive_decomposition()
