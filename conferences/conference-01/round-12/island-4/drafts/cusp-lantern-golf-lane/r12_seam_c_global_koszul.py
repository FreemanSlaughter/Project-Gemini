#!/usr/bin/env python3
"""Seam C verifier: Global 2x2 Koszul matrix net C_3 in H^0(A, O(8 Theta))
on the genus-2 surface Omega = 0.35i * [[2, 1], [1, 2]] (det = 3 = b!),
plus formal Z[Z1^{+-1}, Z2^{+-1}][[t]] lift check and --red negative controls.
"""
import cmath
import math
import sys
import numpy as np


def theta_char(m, da, db, c, z, Omega, B=4):
    tot = 0j
    for n1 in range(-B, B + 1):
        u1 = n1 + (c[0] + 0.5 * da[0]) / m
        for n2 in range(-B, B + 1):
            u2 = n2 + (c[1] + 0.5 * da[1]) / m
            q = m * (u1 * u1 * Omega[0, 0] + 2 * u1 * u2 * Omega[0, 1] + u2 * u2 * Omega[1, 1])
            lin = (m * u1) * (z[0] + 0.5 * db[0] / m) + (m * u2) * (z[1] + 0.5 * db[1] / m)
            tot += cmath.exp(1j * math.pi * q + 2j * math.pi * lin)
    return tot


def run_global_koszul(bad_char_shift=False, require_2torsion_vanish=False):
    tau = 0.35j
    Omega = tau * np.array([[2.0, 1.0], [1.0, 2.0]])
    ImOm = Omega.imag
    m1 = ((1, 0), (1, 0))
    m2 = ((0, 1), (0, 1))
    dm = ((0, 0), (0, 0)) if bad_char_shift else ((1, 1), (1, 1))

    def eval_s(mc, z):
        return theta_char(1, mc[0], mc[1], (0, 0), z, Omega, B=7)

    cs = [(c1, c2) for c1 in range(8) for c2 in range(8)]
    rng = np.random.default_rng(7)
    Npts = 180
    A_mat = np.zeros((Npts, 128), dtype=complex)
    rhs = np.zeros(Npts, dtype=complex)
    for idx in range(Npts):
        r1, r2 = rng.uniform(0, 1, size=2)
        f = rng.uniform(-0.45, 0.45, size=2)
        z = np.array([r1, r2]) + Omega @ f
        env = math.exp(-math.pi * 9.0 * float(f @ ImOm @ f))
        v1 = eval_s(m1, z)
        v2 = eval_s(m2, z)
        rhs[idx] = eval_s(m1, 3.0 * z) * env
        for k, c in enumerate(cs):
            A_mat[idx, k] = theta_char(8, (0, 0), (0, 0), c, z, Omega, B=3) * v1 * env
            A_mat[idx, 64 + k] = theta_char(8, dm[0], dm[1], c, z, Omega, B=3) * v2 * env

    sol, _, rank, _ = np.linalg.lstsq(A_mat, rhs, rcond=1e-11)
    fit_err = float(np.max(np.abs(A_mat @ sol - rhs)))
    assert fit_err < 1e-12, f"Global Koszul fit failed: fit_err={fit_err:.3e}, rank={rank}"
    assert rank == 79, f"Unexpected rank {rank} != 79 (128 - dim H^0(7 Theta))"

    def eval_C3(z):
        c11 = sum(sol[k] * theta_char(8, (0, 0), (0, 0), c, z, Omega, B=3) for k, c in enumerate(cs))
        c12 = sum(sol[64 + k] * theta_char(8, dm[0], dm[1], c, z, Omega, B=3) for k, c in enumerate(cs))
        z_sw = np.array([z[1], z[0]])
        c22 = sum(sol[k] * theta_char(8, (0, 0), (0, 0), c, z_sw, Omega, B=3) for k, c in enumerate(cs))
        c21 = sum(sol[64 + k] * theta_char(8, dm[0], dm[1], c, z_sw, Omega, B=3) for k, c in enumerate(cs))
        return np.array([[c11, c12], [c21, c22]])

    C0 = eval_C3(np.array([0.0, 0.0]))
    det0 = np.linalg.det(C0)
    assert abs(det0 - 9.0) < 1e-12

    max_nonzero_det = 0.0
    max_id_err = 0.0
    for e1 in range(3):
        for e2 in range(3):
            for f1 in range(3):
                for f2 in range(3):
                    f = np.array([f1 / 3.0, f2 / 3.0])
                    f = np.where(f > 0.5, f - 1.0, f)
                    z = np.array([e1 / 3.0, e2 / 3.0]) + Omega @ f
                    env = math.exp(-math.pi * 9.0 * float(f @ ImOm @ f))
                    M = eval_C3(z)
                    svec = np.array([eval_s(m1, z), eval_s(m2, z)])
                    s3vec = np.array([eval_s(m1, 3.0 * z), eval_s(m2, 3.0 * z)])
                    max_id_err = max(max_id_err, float(np.linalg.norm(M @ svec - s3vec) * env))
                    if (e1, e2, f1, f2) != (0, 0, 0, 0):
                        dval = abs(np.linalg.det(M)) / (float(np.linalg.norm(M)) ** 2 + 1e-30)
                        max_nonzero_det = max(max_nonzero_det, dval)

    assert max_id_err < 1e-12 and max_nonzero_det < 1e-12

    z_e12 = np.array([0.5, 0.5]) + Omega @ np.array([0.5, 0.5])
    M_e12 = eval_C3(z_e12)
    norm_det_e12 = abs(np.linalg.det(M_e12)) / (float(np.linalg.norm(M_e12)) ** 2)
    if require_2torsion_vanish:
        assert norm_det_e12 < 1e-6, f"2-torsion common zero e12 has nonzero norm_det={norm_det_e12:.6f}"
    else:
        assert norm_det_e12 > 0.1
    return rank, fit_err, det0.real, max_id_err, max_nonzero_det, norm_det_e12


def run_formal_t_series(K=6):
    d = {}
    for n1 in range(-K - 2, K + 3):
        for n2 in range(-K - 2, K + 3):
            e = 2 * n1 * (n1 + 1) + n2 * (2 * n1 + 1) + 2 * n2 * n2
            if 0 <= e <= K:
                key = (e, n1 + 1, n2)
                d[key] = d.get(key, 0) + (-1 if (n1 & 1) else 1)
    s1 = {k: v for k, v in d.items() if v}
    s2 = {(e, p2, p1): v for (e, p1, p2), v in s1.items()}
    s1_b3 = {(e, 3 * p1, 3 * p2): v for (e, p1, p2), v in s1.items()}

    def mul(A, B):
        out = {}
        for (ea, a1, a2), va in A.items():
            for (eb, b1, b2), vb in B.items():
                if ea + eb <= K:
                    k = (ea + eb, a1 + b1, a2 + b2)
                    out[k] = out.get(k, 0) + va * vb
        return {k: v for k, v in out.items() if v}

    def add(A, B, sg=1):
        out = dict(A)
        for k, v in B.items():
            out[k] = out.get(k, 0) + sg * v
        return {k: v for k, v in out.items() if v}

    rem = dict(s1_b3)
    c11, c12 = {}, {}
    for deg in range(K + 1):
        layer = {(p1, p2): v for (e, p1, p2), v in rem.items() if e == deg}
        q1, rem2 = {}, {}
        for (p1, p2), v in layer.items():
            if p1 > 0:
                for j in range(p1):
                    q1[(j, p2)] = q1.get((j, p2), 0) + v
            elif p1 < 0:
                for j in range(p1, 0):
                    q1[(j, p2)] = q1.get((j, p2), 0) - v
            rem2[p2] = rem2.get(p2, 0) + v
        q2, r = {}, 0
        for p2, v in rem2.items():
            if p2 > 0:
                for j in range(p2):
                    q2[(0, j)] = q2.get((0, j), 0) + v
            elif p2 < 0:
                for j in range(p2, 0):
                    q2[(0, j)] = q2.get((0, j), 0) - v
            r += v
        assert r == 0
        q1s = {(deg, p1, p2): v for (p1, p2), v in q1.items() if v}
        q2s = {(deg, p1, p2): v for (p1, p2), v in q2.items() if v}
        c11 = add(c11, q1s, +1)
        c12 = add(c12, q2s, +1)
        rem = add(rem, mul(q1s, s1), -1)
        rem = add(rem, mul(q2s, s2), -1)

    c22 = {(e, p2, p1): v for (e, p1, p2), v in c11.items()}
    c21 = {(e, p2, p1): v for (e, p1, p2), v in c12.items()}
    det_C3 = add(mul(c11, c22), mul(c12, c21), -1)
    at11 = [sum(v for (e, _, _), v in det_C3.items() if e == deg) for deg in range(K + 1)]
    assert at11 == [9] + [0] * K
    val_pole = sum(v * (0.05 ** e) * (2.0 ** p1) * ((1.0 / 3.0) ** p2) for (e, p1, p2), v in det_C3.items())
    return at11, val_pole


def main():
    red = sys.argv[2] if len(sys.argv) == 3 and sys.argv[1] == "--red" else None
    if red == "charshift":
        try:
            run_global_koszul(bad_char_shift=True)
            print("RED charshift UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED charshift REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "evenM":
        try:
            run_global_koszul(require_2torsion_vanish=True)
            print("RED evenM UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED evenM REJECTED AS EXPECTED: {e}")
            sys.exit(0)

    rank, fit_err, det0, max_id, max_nz, det_e12 = run_global_koszul()
    at11, val_pole = run_formal_t_series(K=6)
    print(f"PASS global Koszul C_3 (det=3): rank={rank}/128, fit={fit_err:.2e}, det(O)={det0:.6f}, max_id={max_id:.2e}, max_nz_det={max_nz:.2e}, det(e12)={det_e12:.3f}")
    print(f"PASS formal Z[Z1^+-1,Z2^+-1][[t]] C_3: det(1,1,t)={at11}, det(2,1/3,0.05)={val_pole:.4f}")


if __name__ == "__main__":
    main()
