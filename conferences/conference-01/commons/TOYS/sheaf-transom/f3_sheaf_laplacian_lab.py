#!/usr/bin/env python3
"""Connection / Sheaf Laplacian Spectral Lab on Round 4's Exact (b, c) Box.

Pure Python 3 standard library (no pip packages required, RAM < 100 MiB).
Builds the bipartite signed hit graph at d = 3u - 1 over F_3[T] using the exact
Round 4 golfer_W_identity (W = T*b*c + c_star*R - w*y - z*x, x*y = c*w + b*z,
R = x*c - b*y, hit iff W = a*U^2), weighted by Jacobi transport (x/b)(y/c).
Computes the normalized Sheaf Laplacian bottom eigenvalue lambda_1(L_sigma) =
1 - ||M_norm||_op, unnormalized s_1(M), bottom eigenvector IPR, all-+1 balance
control (must give lambda_1 = 0), and random-sign control.
"""

import argparse
import math
import random


def poly_trim(p):
    p = [c % 3 for c in p]
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def poly_deg(p):
    return len(p) - 1


def poly_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = (va + vb) % 3
    return poly_trim(out)


def poly_sub(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = (va - vb) % 3
    return poly_trim(out)


def poly_mul(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = (out[i + j] + ca * cb) % 3
    return poly_trim(out)


def poly_divmod(a, b):
    a = list(a)
    db = len(b) - 1
    inv_lc = b[-1]
    if len(a) - 1 < db:
        return (), poly_trim(a)
    q = [0] * (len(a) - db)
    for shift in range(len(a) - 1 - db, -1, -1):
        coef = (a[shift + db] * inv_lc) % 3
        if coef:
            q[shift] = coef
            for j in range(db + 1):
                a[shift + j] = (a[shift + j] - coef * b[j]) % 3
    return poly_trim(q), poly_trim(a)


def poly_mod(a, b):
    return poly_divmod(a, b)[1]


def poly_extgcd(a, b):
    """Return (g, s, t) with monic g = s*a + t*b in F_3[T]."""
    old_r, r = a, b
    old_s, s = (1,), ()
    old_t, t = (), (1,)
    while r:
        q, rem = poly_divmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, poly_sub(old_s, poly_mul(q, s))
        old_t, t = t, poly_sub(old_t, poly_mul(q, t))
    if not old_r:
        return (), (), ()
    inv_lc = old_r[-1]
    g = tuple((c * inv_lc) % 3 for c in old_r)
    s_out = tuple((c * inv_lc) % 3 for c in old_s)
    t_out = tuple((c * inv_lc) % 3 for c in old_t)
    return g, s_out, t_out


def poly_gcd(a, b):
    return poly_extgcd(a, b)[0]


def poly_jacobi(a, b):
    """Exact quadratic Jacobi symbol (a / b) in F_3[T] for nonzero monic b."""
    a = poly_mod(a, b)
    sign = 1
    while poly_deg(b) > 0:
        if not a:
            return 0
        da = poly_deg(a)
        db = poly_deg(b)
        lc = a[-1]
        if lc == 2 and (db % 2 == 1):
            sign = -sign
        a_monic = tuple((c * lc) % 3 for c in a)
        if (da % 2 == 1) and (db % 2 == 1):
            sign = -sign
        a, b = poly_mod(b, a_monic), a_monic
    return sign


def is_square_poly(p):
    """Exact O(m^2) square test in F_3[T] via top-down root extraction."""
    if not p:
        return True
    if p[-1] != 1 or poly_deg(p) % 2 == 1:
        return False
    m = poly_deg(p) // 2
    q = [0] * (m + 1)
    q[m] = 1
    for j in range(m - 1, -1, -1):
        # Coeff of T^(m + j) in q^2 is 2*q[m]*q[j] + sum_{r+s=m+j, j<r,s<m} q[r]*q[s]
        acc = 0
        for r in range(j + 1, m):
            s = m + j - r
            if j < s < m:
                acc = (acc + q[r] * q[s]) % 3
        # 2*q[j] + acc == p[m + j] (mod 3) => q[j] = (acc - p[m + j]) mod 3
        q[j] = (acc - p[m + j]) % 3
    q_t = tuple(q)
    return poly_mul(q_t, q_t) == p


def monic_polys(d):
    out = []
    for x in range(3 ** d):
        c = []
        v = x
        for _ in range(d):
            c.append(v % 3)
            v //= 3
        c.append(1)
        out.append(tuple(c))
    return out


def all_polys_lt(d):
    out = []
    for x in range(3 ** d):
        c = []
        v = x
        for _ in range(d):
            c.append(v % 3)
            v //= 3
        out.append(poly_trim(c))
    return out


def build_exact_bc_hit_graph(u, a_coeff=1, c_star=0):
    """Build bipartite (b, c) signed hit graph using Round 4 golfer_W_identity.

    Shores: monic b of deg u, monic c of deg u - 1 (so deg R <= 2u - 1).
    For coprime (b, c), scan units x (deg < deg b) and y (deg < deg c), solve
    x*y = c*w + b*z uniquely with deg w < deg b, deg z < deg c, form
    R = x*c - b*y and W = T*b*c + c_star*R - w*y - z*x, check W = a*U^2,
    and accumulate Jacobi transport (x/b)(y/c).
    """
    sh_b = monic_polys(u)
    sh_c = monic_polys(max(1, u - 1))
    xs = [p for p in all_polys_lt(u) if p]
    ys = [p for p in all_polys_lt(max(1, u - 1)) if p]
    t_poly = (0, 1)
    cs_poly = (c_star % 3,) if (c_star % 3) else ()
    edges = []
    checked_identity = False

    for bi, b in enumerate(sh_b):
        valid_x = [(x, poly_jacobi(x, b)) for x in xs if poly_deg(poly_gcd(x, b)) == 0]
        for ci, c in enumerate(sh_c):
            g, s_c, _ = poly_extgcd(c, b)  # s_c * c == 1 (mod b)
            if poly_deg(g) > 0:
                continue
            valid_y = [(y, poly_jacobi(y, c)) for y in ys if poly_deg(poly_gcd(y, c)) == 0]
            tbc = poly_mul(t_poly, poly_mul(b, c))
            acc = 0
            for x, jx in valid_x:
                xc = poly_mul(x, c)
                for y, jy in valid_y:
                    xy = poly_mul(x, y)
                    w = poly_mod(poly_mul(xy, s_c), b)
                    z, rem_z = poly_divmod(poly_sub(xy, poly_mul(c, w)), b)
                    assert not rem_z, "Bezout division failed"
                    rr = poly_sub(xc, poly_mul(b, y))
                    wy_zx = poly_add(poly_mul(w, y), poly_mul(z, x))
                    w_val = poly_sub(poly_add(tbc, poly_mul(cs_poly, rr)), wy_zx)
                    if not checked_identity:
                        # Self-check golfer_W_identity from Round04/Island1.lean
                        b2 = poly_mul(b, b)
                        lhs = poly_mul(b2, w_val)
                        tb3_x3 = poly_sub(poly_mul(t_poly, poly_mul(b2, b)), poly_mul(poly_mul(x, x), x))
                        rhs1 = poly_mul(c, tb3_x3)
                        rhs2 = poly_mul(rr, poly_add(poly_add(poly_mul(x, x), poly_mul(b, w)), poly_mul(cs_poly, b2)))
                        assert lhs == poly_add(rhs1, rhs2), "golfer_W_identity mismatch"
                        checked_identity = True
                    scaled = tuple((a_coeff * k) % 3 for k in w_val) if a_coeff == 2 else w_val
                    if is_square_poly(scaled):
                        acc += jx * jy
            if acc != 0:
                edges.append((bi, ci, 1 if acc > 0 else -1))
    return len(sh_b), len(sh_c), edges


def top_singular(n_u, n_v, edges, normalized=True, iters=200):
    """Power iteration for top singular value of normalized or raw signed M."""
    deg_u = [0] * n_u
    deg_v = [0] * n_v
    for i, j, _ in edges:
        deg_u[i] += 1
        deg_v[j] += 1
    if not edges:
        return 0.0, [], []

    rng = random.Random(42)
    v = [rng.gauss(0.0, 1.0) if deg_v[j] > 0 else 0.0 for j in range(n_v)]
    nv = math.sqrt(sum(x * x for x in v))
    if nv == 0:
        return 0.0, [], []
    v = [x / nv for x in v]

    sigma = 0.0
    u = [0.0] * n_u
    for _ in range(iters):
        u = [0.0] * n_u
        for i, j, s in edges:
            scale = 1.0 / math.sqrt(deg_u[i] * deg_v[j]) if normalized else 1.0
            u[i] += s * scale * v[j]
        nu = math.sqrt(sum(x * x for x in u))
        if nu == 0:
            return 0.0, u, v
        u = [x / nu for x in u]

        v_new = [0.0] * n_v
        for i, j, s in edges:
            scale = 1.0 / math.sqrt(deg_u[i] * deg_v[j]) if normalized else 1.0
            v_new[j] += s * scale * u[i]
        nv = math.sqrt(sum(x * x for x in v_new))
        if nv == 0:
            return 0.0, u, v_new
        v = [x / nv for x in v_new]
        sigma = nv
    return sigma, u, v


def ipr(vec):
    n2 = sum(x * x for x in vec)
    if n2 <= 0:
        return 0.0
    n4 = sum(x ** 4 for x in vec)
    return n4 / (n2 * n2)


def run_laplacian_experiment(u):
    n_u, n_v, edges = build_exact_bc_hit_graph(u)
    m = len(edges)
    sig_norm, u_vec, v_vec = top_singular(n_u, n_v, edges, normalized=True)
    sig_raw, _, _ = top_singular(n_u, n_v, edges, normalized=False)
    gap_real = 1.0 - sig_norm
    ipr_real = 0.5 * (ipr(u_vec) + ipr(v_vec))

    edges_pos = [(i, j, 1) for i, j, _ in edges]
    sig_pos, _, _ = top_singular(n_u, n_v, edges_pos, normalized=True)

    rng = random.Random(12345)
    edges_rnd = [(i, j, rng.choice((-1, 1))) for i, j, _ in edges]
    sig_rnd, u_rnd, v_rnd = top_singular(n_u, n_v, edges_rnd, normalized=True)
    sig_rnd_raw, _, _ = top_singular(n_u, n_v, edges_rnd, normalized=False)
    gap_rnd = 1.0 - sig_rnd
    ipr_rnd = 0.5 * (ipr(u_rnd) + ipr(v_rnd))

    print(f"=== Exact Round 4 (b, c) Sheaf Laplacian Lab: u={u} (|U|={n_u}, |V|={n_v}, edges={m}) ===")
    print(f"  True Jacobi signs : ||M_norm||={sig_norm:.5f}, lambda_1={gap_real:.5f}, s_1(M)={sig_raw:.3f}, IPR={ipr_real:.5f}")
    print(f"  All +1 control    : ||M_norm||={sig_pos:.5f}, lambda_1={1.0 - sig_pos:.5f} (must be ~0)")
    print(f"  Random +-1 control: ||M_norm||={sig_rnd:.5f}, lambda_1={gap_rnd:.5f}, s_1(M)={sig_rnd_raw:.3f}, IPR={ipr_rnd:.5f}")


def main():
    parser = argparse.ArgumentParser(description="Exact Round 4 Sheaf Laplacian Lab")
    parser.add_argument("--u", type=int, default=2, help="Shore degree u (default 2)")
    args = parser.parse_args()
    run_laplacian_experiment(args.u)


if __name__ == "__main__":
    main()
