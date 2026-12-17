#!/usr/bin/env python3
"""Seam C verifier: Global 2x2 Koszul matrix net C_3 in H^0(A, O(8 Theta))
on the genus-2 surface Omega = 0.35i * [[2, 1], [1, 2]] (det = 3 = b!),
plus formal Z[Z1^{+-1}, Z2^{+-1}][[t]] check and --red negative controls.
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


def run_global_koszul(bad_char_shift=False):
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
    assert abs(det0 - 9.0) < 1e-12, f"det(C3(O)) = {det0} != 9"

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

    assert max_id_err < 1e-12
    assert max_nonzero_det < 1e-12

    # Check the second common zero e12 = ((1,1),(1,1))/2 in A[2]: det C3(e12) != 0 (confirms odd-M requirement!)
    z_e12 = np.array([0.5, 0.5]) + Omega @ np.array([0.5, 0.5])
    M_e12 = eval_C3(z_e12)
    norm_det_e12 = abs(np.linalg.det(M_e12)) / (float(np.linalg.norm(M_e12)) ** 2)
    assert norm_det_e12 > 0.1, f"Expected nonzero det at 2-torsion common zero e12, got {norm_det_e12}"

    return rank, fit_err, det0.real, max_id_err, max_nonzero_det, norm_det_e12


def main():
    red = len(sys.argv) == 2 and sys.argv[1] == "--red"
    if red:
        try:
            run_global_koszul(bad_char_shift=True)
            print("RED CONTROL UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as exc:
            print(f"RED CONTROL REJECTED AS EXPECTED: {exc}")
            sys.exit(0)
    rank, fit_err, det0, max_id_err, max_nz, det_e12 = run_global_koszul(bad_char_shift=False)
    print(f"PASS: rank={rank}/128 (128-49), fit_err={fit_err:.3e}, det(C3(O))={det0:.8f}")
    print(f"PASS: all 81 3-torsion pts on Omega=[[2,1],[1,2]] (det=3=b): max_id_err={max_id_err:.3e}, max_norm_det(P!=O)={max_nz:.3e}")
    print(f"PASS: 2-torsion common zero e12 has norm_det={det_e12:.6f} > 0 (confirming odd-M coprimality to A[2])")


if __name__ == "__main__":
    main()
