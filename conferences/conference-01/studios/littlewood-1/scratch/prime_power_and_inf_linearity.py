"""Red-witness check of two char-3 exact miracles:
1. Prime-power Salie sum S_{P^e}(a y^2, beta) for e = 2, 3, 4:
   - Vanishes identically when P | beta!
   - Equals eps * |P|^{e/2} * sum_{w^2 = a beta mod P^e} (beta/P)^e * e(2 y w / P^e) (100% linear in y, NO (y/P) left over!).
2. Infinity local-ring Kloosterman sum S_K(lam, (1 + eta_y)^2 * mu):
   - Phase is 100% linear in (1 + eta_y), i.e., |S_K| is independent of eta_y and
     S_K(lam, (1 + eta_y)^2 mu) / S_K(lam, mu) == omega^{[x^K](2 w_inf * eta_y)} where w_inf^2 = lam * mu mod x^{K+1}!
"""
import cmath
import math
from cofactor_reciprocity_probe import (
    OMEGA, p_deg, p_mul, p_add, p_mod, p_inv_mod, p_gcd, jacobi, e_frac, all_polys_lt
)
from local_kloosterman_check import poly_inv_mod_xk


def poly_pow(a, e):
    res = [1]
    for _ in range(e):
        res = p_mul(res, a)
    return res


def test_prime_power_salie():
    # Test P = T (deg 1) for e = 2, 3, 4 and P = T^2 + 1 (irred deg 2) for e = 2!
    for P, e in [([0, 1], 2), ([0, 1], 3), ([0, 1], 4), ([1, 0, 1], 2)]:
        Pe = poly_pow(P, e)
        d = p_deg(Pe)
        units = [x for x in all_polys_lt(d) if x and p_deg(p_gcd(x, P)) == 0]
        # 1. Check P | beta => S_{P^e}(a, beta) == 0 for (a, P) = 1
        a = [1]
        zero_ok = True
        for beta in all_polys_lt(d):
            if p_mod(beta, P):
                continue
            tot = 0j
            for x in units:
                invx = p_inv_mod(x, Pe)
                chi = (jacobi(x, P) ** e)
                num = p_add(p_mul(a, invx), p_mul(beta, x))
                tot += chi * e_frac(num, Pe)
            if abs(tot) > 1e-6:
                zero_ok = False
                break
        # 2. Check exact bound <= 2 * 3^{d/2} and exact y-linearity for (beta, P)=1
        max_mag = 0.0
        lin_ok = True
        # Pick one unit a, one unit beta such that a*beta is a square mod P^e
        w0 = [1, 1] if p_deg(p_gcd([1, 1], P)) == 0 else [2, 1]
        a_test = [1]
        beta_test = p_mod(p_mul(w0, w0), Pe)
        # Find all square roots w mod P^e of a_test * beta_test (should be +- w0)
        roots = [w for w in units if p_mod(p_mul(w, w), Pe) == beta_test]
        # Compute S_{P^e}(a_test * y^2, beta_test) for several units y and check ratio against sum_w e(2 y w / Pe)
        ref_phase = None
        for y in units[:15]:
            y2 = p_mod(p_mul(y, y), Pe)
            alpha = p_mod(p_mul(a_test, y2), Pe)
            tot = 0j
            for x in units:
                invx = p_inv_mod(x, Pe)
                chi = (jacobi(x, P) ** e)
                num = p_add(p_mul(alpha, invx), p_mul(beta_test, x))
                tot += chi * e_frac(num, Pe)
            if abs(tot) > max_mag:
                max_mag = abs(tot)
            # Predicted linear-in-y sum: sum_{w in roots} e(2 * y * w / Pe)
            pred = sum(e_frac(p_mul([2], p_mul(y, w)), Pe) for w in roots)
            if abs(pred) > 1e-6:
                ratio = tot / pred
                if ref_phase is None:
                    ref_phase = ratio
                elif abs(ratio - ref_phase) > 1e-5:
                    lin_ok = False
        # Also verify |ref_phase| == 3^{d/2}
        mag_ok = (ref_phase is not None) and (abs(abs(ref_phase) - 3.0 ** (0.5 * d)) < 1e-5)
        print(f"P={P}, e={e} (deg={d}): P|beta=>0: {zero_ok}, linear_in_y: {lin_ok}, |const|==3^(d/2): {mag_ok} (max_mag/3^(d/2)={max_mag/3**(0.5*d):.4f})")


def poly_mul_mod_xk(a, b, K):
    res = [0] * (K + 1)
    for i in range(K + 1):
        if a[i]:
            for j in range(K + 1 - i):
                if b[j]:
                    res[i + j] = (res[i + j] + a[i] * b[j]) % 3
    return res


def test_infinity_linearity():
    for K in [2, 3, 4, 5]:
        # Precompute u and (1+u)^{-1} mod x^{K+1}
        us = []
        invs = []
        for mask in range(3 ** K):
            u = [0] * (K + 1)
            x = mask
            for j in range(1, K + 1):
                u[j] = x % 3
                x //= 3
            us.append(u)
            invs.append(poly_inv_mod_xk(u, K))

        # Pick lam = w^2 / mu mod x^{K+1} where w = 1 + x + 2 x^2 + ... and mu = 1 + 2 x + ...
        w = [1] + [(j % 2) + 1 for j in range(1, K + 1)]
        w2 = poly_mul_mod_xk(w, w, K)
        mu = [1] + [2 if j == 1 else (j % 3) for j in range(1, K + 1)]
        # lam = w^2 * inv(mu) mod x^{K+1}
        mu_u = [0] + mu[1:]
        inv_mu = poly_inv_mod_xk(mu_u, K)
        lam = poly_mul_mod_xk(w2, inv_mu, K)

        # Evaluate S_K(lam, (1 + eta)^2 * mu) for 15 different eta in x F_3[x]/(x^{K+1})
        def eval_SK(lam_p, mu_p):
            tot = 0j
            for u, inv in zip(us, invs):
                c = sum(lam_p[j] * u[K - j] for j in range(K)) + sum(mu_p[j] * inv[K - j] for j in range(K + 1))
                tot += OMEGA ** (c % 3)
            return tot

        base = eval_SK(lam, mu)
        lin_ok = True
        for mask in range(1, min(20, 3 ** K)):
            eta = [0] * (K + 1)
            x = mask
            for j in range(1, K + 1):
                eta[j] = x % 3
                x //= 3
            one_plus_eta = [1] + eta[1:]
            sq = poly_mul_mod_xk(one_plus_eta, one_plus_eta, K)
            mu_y = poly_mul_mod_xk(sq, mu, K)
            val = eval_SK(lam, mu_y)
            # Predicted ratio: omega^{[x^K](2 * w * eta)} (or -2 * w * eta depending on sign of w!)
            # Check coeff of x^K in (2 * w * eta)
            c_plus = sum(2 * w[j] * eta[K - j] for j in range(K)) % 3
            pred_plus = base * (OMEGA ** c_plus)
            pred_minus = base * (OMEGA ** ((3 - c_plus) % 3))
            if abs(val - pred_plus) > 1e-5 and abs(val - pred_minus) > 1e-5:
                lin_ok = False
                break
        print(f"Infinity linearity K={K}: |base|={abs(base):.4f} (3^((K+1)/2)={3**(0.5*(K+1)):.4f}), linear_in_eta_y={lin_ok}")


if __name__ == "__main__":
    test_prime_power_salie()
    print()
    test_infinity_linearity()
