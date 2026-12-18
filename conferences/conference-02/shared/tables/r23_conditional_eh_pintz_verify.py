"""Standalone ZERO-FLOAT exact rational verifier for r23_conditional_eh_pintz.json.
Uses Python standard library ONLY (no numpy, no scipy, no mpmath, no float math).
Recomputes I(f), J_{1, 1-eps}(f), admissibility mod p <= k, all threshold inequalities,
and checks that both red controls explicitly fail.
"""
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, isqrt
from pathlib import Path


def is_prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n) + 1))


def jacobi_coeffs_0_beta(n, beta):
    return [((-1) ** j) * comb(n, j) * comb(n + beta + j, j) for j in range(n + 1)]


def overlap_factorial_sum(p, q, nslots):
    if len(p) > nslots or len(q) > nslots:
        return 0
    cp = Counter(p)
    orb_p = factorial(nslots) // factorial(nslots - len(p))
    for v in cp.values():
        orb_p //= factorial(v)
    lp = len(p)
    q_items = list(Counter(q).items())

    @lru_cache(None)
    def rec(qi, rem_p, rem_zero):
        if qi == len(q_items):
            res = 1
            for v in rem_p:
                res *= factorial(v)
            return res
        qv, qc = q_items[qi]
        total = 0
        nr = len(rem_p)

        def sub(idx, chosen_cnt, prod_fac, new_rem):
            nonlocal total
            if idx == nr:
                z = qc - chosen_cnt
                if z <= rem_zero:
                    total += (
                        comb(rem_zero, z)
                        * prod_fac
                        * (factorial(qv) ** z)
                        * rec(qi + 1, tuple(new_rem), rem_zero - z)
                    )
                return
            sub(idx + 1, chosen_cnt, prod_fac, new_rem + [rem_p[idx]])
            if chosen_cnt < qc:
                sub(
                    idx + 1,
                    chosen_cnt + 1,
                    prod_fac * factorial(rem_p[idx] + qv),
                    new_rem,
                )

        sub(0, 0, 1, [])
        return total

    return orb_p * rec(0, p, nslots - lp)


def verify_row(row):
    k = row["k"]
    H = row["tuple"]
    assert H == sorted(set(H)) and len(H) == k and H[0] == 0 and H[-1] == row["diameter"]
    # Verify admissibility via explicit missing residues for every prime p <= k
    for p in range(2, k + 1):
        if is_prime(p):
            r = row["missing_residues"][str(p)]
            assert 0 <= r < p and all(x % p != r for x in H), f"Admissibility fail mod {p}"

    eps_q = Q(int(row["eps_num"]), int(row["eps_den"]))
    M_lb = Q(int(row["M_lb_num"]), int(row["M_lb_den"]))
    th_safe = Q(int(row["theta_safe_num"]), int(row["theta_safe_den"]))
    rhs = Q(int(row["rhs"]), 1)

    basis = [(a, tuple(lam)) for a, lam in row["basis"]]
    w_int = row["w_jacobi_int"]
    nb = len(basis)
    assert len(w_int) == nb

    # Group by lam and convert integer Jacobi weights exactly to integer monomial coefficients
    blocks = {}
    for idx, (a, lam) in enumerate(basis):
        blocks.setdefault(lam, []).append((idx, a))
    lam_list = list(blocks.keys())

    v_int = [0] * nb
    for lam, items in blocks.items():
        m = len(items)
        for ri, (idx_r, a_r) in enumerate(items):
            wr = w_int[idx_r]
            if wr == 0:
                continue
            cs = jacobi_coeffs_0_beta(a_r, k - 1)
            for cj, cval in enumerate(cs):
                v_int[items[cj][0]] += wr * cval

    max_deg = row["max_deg"]
    max_lam_wt = row["max_lam_wt"]
    lim = 2 * max_deg + 2 * max_lam_wt + 30
    poch_k = [1]
    for d in range(1, lim):
        poch_k.append(poch_k[-1] * (k + d))
    poch_km1 = [1]
    for m in range(1, lim):
        poch_km1.append(poch_km1[-1] * (k + m - 1))

    ov_k = {}
    ov_km1 = {}

    def get_ov(cache, p, q, ns):
        key = (p, q) if p <= q else (q, p)
        if key not in cache:
            cache[key] = overlap_factorial_sum(p, q, ns)
        return cache[key]

    # Exact I_scaled = k! * int_{R_k} f^2
    I_exact = Q(0)
    for bi, l1 in enumerate(lam_list):
        items1 = blocks[l1]
        w1 = sum(l1)
        for bj in range(bi, len(lam_list)):
            l2 = lam_list[bj]
            items2 = blocks[l2]
            w2 = sum(l2)
            ov = get_ov(ov_k, l1, l2, k)
            if ov == 0:
                continue
            blk_sum = Q(0)
            for idx1, a1 in items1:
                v1 = v_int[idx1]
                if v1 == 0:
                    continue
                for idx2, a2 in items2:
                    v2 = v_int[idx2]
                    if v2 == 0:
                        continue
                    blk_sum += Q(v1 * v2 * factorial(a1 + a2), poch_k[w1 + w2 + a1 + a2])
            I_exact += ov * blk_sum if bi == bj else 2 * ov * blk_sum

    # Exact J_scaled = k! * k * (1 + eps) * int_{alpha R_{k-1}} (int_0^{1-S'} f du_k)^2 du'
    U = defaultdict(Q)
    for idx, (a, lam) in enumerate(basis):
        vi = v_int[idx]
        if vi == 0:
            continue
        if len(lam) < k:
            U[(lam, a + 1)] += Q(vi, a + 1)
        for c in set(lam):
            pos = lam.index(c)
            subp = lam[:pos] + lam[pos + 1 :]
            U[(subp, a + c + 1)] += Q(vi * factorial(a) * factorial(c), factorial(a + c + 1))

    U_by_p = defaultdict(list)
    for (p, r), val in U.items():
        if val != 0:
            U_by_p[p].append((r, val))

    al_q = (1 - eps_q) / (1 + eps_q)
    one_m_al_q = 1 - al_q

    @lru_cache(None)
    def inner_exact(r, e):
        tot = Q(0)
        for t in range(r + 1):
            s = r - t
            m = e + s
            rf = Q(k, poch_km1[m]) if m > 0 else Q(k, 1)
            tot += comb(r, t) * (one_m_al_q ** t) * (al_q ** (k - 1 + m)) * factorial(s) * rf
        return tot

    J_sum = Q(0)
    p_list = list(U_by_p.keys())
    for i, p1 in enumerate(p_list):
        e1 = sum(p1)
        for j in range(i, len(p_list)):
            p2 = p_list[j]
            ov = get_ov(ov_km1, p1, p2, k - 1)
            if ov == 0:
                continue
            e = e1 + sum(p2)
            s = Q(0)
            for r1, u1 in U_by_p[p1]:
                for r2, u2 in U_by_p[p2]:
                    s += u1 * u2 * inner_exact(r1 + r2, e)
            J_sum += ov * s if i == j else 2 * ov * s

    J_exact = k * (1 + eps_q) * J_sum
    assert I_exact > 0 and J_exact > 0
    assert J_exact >= M_lb * I_exact, f"{row['row_id']}: J < M_lb * I"
    assert th_safe * M_lb > rhs, f"{row['row_id']}: th_safe * M_lb <= rhs"
    if row["track"] == "EH":
        assert (1 + eps_q) * th_safe < 1, f"{row['row_id']}: (1+eps)*th_safe >= 1"
    elif row["track"] == "GEH":
        assert eps_q < Q(1, k - 1), f"{row['row_id']}: eps >= 1/(k-1)"
    elif row["track"] == "Pintz":
        assert eps_q == 0
    return M_lb, th_safe


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "r23_conditional_eh_pintz.json"
    data = json.loads(path.read_text())
    by_id = {}
    for row in data["rows"]:
        M_lb, th_safe = verify_row(row)
        by_id[row["row_id"]] = (M_lb, th_safe)
        print(f"PASS {row['row_id']:9s} ({row['track']:5s}, k={row['k']:2d}, D={row['diameter']:3d}): M >= {M_lb}, theta > {th_safe}")

    # Verify both red controls FAIL!
    rc1 = data["red_controls"][0]
    eps1 = Q(int(rc1["eps_num"]), int(rc1["eps_den"]))
    th1 = Q(int(rc1["theta_num"]), int(rc1["theta_den"]))
    assert not ((1 + eps1) * th1 < 1), "RED CONTROL 1 UNEXPECTEDLY PASSED!"
    print(f"RED CONTROL 1 REJECTED AS EXPECTED: (1+{eps1})*{th1} = {(1+eps1)*th1} >= 1")

    rc2 = data["red_controls"][1]
    M34, _ = by_id[rc2["row_id"]]
    th2 = Q(int(rc2["theta_num"]), int(rc2["theta_den"]))
    assert not (th2 * M34 > 2), "RED CONTROL 2 UNEXPECTEDLY PASSED!"
    print(f"RED CONTROL 2 REJECTED AS EXPECTED: {th2} * {M34} = {float(th2*M34):.6f} <= 2")
    print(f"ALL {len(data['rows'])} EXACT RATIONAL ROWS + 2 RED CONTROLS VERIFIED GREEN (ZERO FLOATS)!")


if __name__ == "__main__":
    main()
