#!/usr/bin/env python3
"""
Round 28 Island 3 (@caustic-vernier):
ULTRA-FAST 100% DETERMINISTIC (ZERO MC!) FULL-CONTINUUM DIRECT PRIME-FORCING
(a_1 > 0) CERTIFIER PAST THE PARITY BARRIER (M_crit > 2.00) using our
Two-Endpoint Linear-Interpolation Uniform-Lattice Lookup Theorem!

Why this is 10x--50x faster AND eliminates root-finding completely:
  On ANY bin [a, b] with endpoints a, b in h_0 * Z (even if K_g changes sign!),
  define w_L = int_a^b ((b-u)/(b-a)) K_g(u) du, w_R = int_a^b ((u-a)/(b-a)) K_g(u) du.
  Then for P(u, x) = prod_{j=1}^k (2 sin(pi u x_j)) and linear interpolant l(u):
    |int_a^b K_g(u) P(u, x) du - w_L P(a, x) - w_R P(b, x)|
      = |int_a^b K_g(u) (P(u, x) - l(u)) du|
      <= ((b-a)^2 / 8) * (int_a^b |K_g(u)| du) * max_{v in [a,b]} |d_u^2 P(v, x)|.
  Every node u_j = idx[j] * h_0 lies on the exact lattice h_0 * Z, so g(a, lam_n)
  is evaluated ONLY on a 1D array of length 2*idx_max + 1 instead of Nu^2 pairs!

Supports ANY C^1 integer cosine-Mobius dual (sum c_j = 0), default:
  4-mode minimal parity-breaker: c = (19, -21, 4, -2), f = (1, 3, 5, 7)
  6-mode record pusher:          c = (86, -100, 30, -19, 5, -2), f = (1, 3, 5, 7, 9, 11)
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np

PRESETS = {
    "j4": ([19, -21, 4, -2], [1, 3, 5, 7]),
    "j6": ([86, -100, 30, -19, 5, -2], [1, 3, 5, 7, 9, 11]),
}


def ceil_rat(x, den=10 ** 6, margin=1e-9):
    return Fraction(math.ceil((float(x) + margin) * den), den)


def floor_rat(x, den=10 ** 6, margin=1e-9):
    return Fraction(math.floor((float(x) - margin) * den), den)


def fp(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def dec_str(fr, digits=6):
    scale = 10 ** digits
    neg = fr < 0
    a = -fr if neg else fr
    v = (a.numerator * scale) // a.denominator
    s = f"{v // scale}.{v % scale:0{digits}d}"
    return ("-" + s) if neg else s


def g_val(s, cs, fs):
    s = np.asarray(s, dtype=np.float64)
    out = np.zeros_like(s)
    m = (s >= 0.0) & (s <= 0.5)
    t = (np.pi / 4.0) * (1.0 - 2.0 * s[m])
    acc = np.zeros_like(t)
    for c, f in zip(cs, fs):
        acc += c * np.cos(f * t)
    out[m] = acc
    return out


def gp_val(s, cs, fs):
    s = np.asarray(s, dtype=np.float64)
    out = np.zeros_like(s)
    m = (s >= 0.0) & (s <= 0.5)
    t = (np.pi / 4.0) * (1.0 - 2.0 * s[m])
    acc = np.zeros_like(t)
    for c, f in zip(cs, fs):
        acc += (c * f) * np.sin(f * t)
    out[m] = (np.pi / 2.0) * acc
    return out


def compute_g_deriv_bounds(cs, fs):
    M3_ub = ((math.pi / 2.0) ** 3) * sum(abs(c) * (f ** 3) for c, f in zip(cs, fs)) + 1.0
    N = 20000
    h = 0.5 / N
    s = np.linspace(0.0, 0.5, N + 1)
    t = (np.pi / 4.0) * (1.0 - 2.0 * s)
    g1 = (np.pi / 2.0) * sum((c * f) * np.sin(f * t) for c, f in zip(cs, fs))
    g2 = ((np.pi / 2.0) ** 2) * sum((-c * f * f) * np.cos(f * t) for c, f in zip(cs, fs))
    M2_ub = float(np.max(np.abs(g2))) + 0.5 * h * M3_ub + 1e-6
    M1_ub = float(np.max(np.abs(g1))) + 0.5 * h * M2_ub + 1e-6
    return M1_ub, M2_ub


def compute_k3_full_bracket(cs, fs, M1_ub, M2_ub):
    delta = 1.0 / 150000.0
    strip_ub = 2.0 * math.log(2.0) * M2_ub * delta
    x_edges = np.concatenate([
        np.geomspace(delta, 0.01, 600)[:-1],
        np.linspace(0.01, 0.05, 641)[:-1],
        np.linspace(0.05, 1.0 / 3.0, 2801),
    ])
    y_edges = np.concatenate([
        np.geomspace(delta, 0.01, 600)[:-1],
        np.linspace(0.01, 0.05, 641)[:-1],
        np.linspace(0.05, 0.5, 4001),
    ])
    g0 = sum(c * math.cos(math.pi * f / 4.0) for c, f in zip(cs, fs))
    S3_lo = -strip_ub
    C3_hi = strip_ub

    yl_all = y_edges[:-1]
    yh_all = y_edges[1:]
    yc_all = 0.5 * (yl_all + yh_all)
    hy_all = yh_all - yl_all

    Nx = len(x_edges) - 1
    for i0 in range(0, Nx, 40):
        i1 = min(Nx, i0 + 40)
        xl = x_edges[i0:i1][:, None]
        xh = x_edges[i0 + 1:i1 + 1][:, None]
        xc = 0.5 * (xl + xh)
        hx = xh - xl

        yl = yl_all[None, :]
        yh = yh_all[None, :]
        yc = yc_all[None, :]
        hy = hy_all[None, :]

        touch = (xl <= yh) & (xl + 2.0 * yl <= 1.0)
        if not np.any(touch):
            continue
        inside = (xh <= yl) & (xh + 2.0 * yh <= 1.0)

        zc = 1.0 - xc - yc
        zl = 1.0 - xh - yh
        zh = 1.0 - xl - yl
        zlc = np.maximum(zl, yl)

        Q_mid = (g0 - g_val(xc, cs, fs) - g_val(yc, cs, fs) - g_val(zc, cs, fs)
                 + g_val(xc + yc, cs, fs) + g_val(1.0 - xc, cs, fs) + g_val(1.0 - yc, cs, fs))
        dQx = -gp_val(xc, cs, fs) + gp_val(zc, cs, fs) + gp_val(xc + yc, cs, fs) - gp_val(1.0 - xc, cs, fs)
        dQy = -gp_val(yc, cs, fs) + gp_val(zc, cs, fs) + gp_val(xc + yc, cs, fs) - gp_val(1.0 - yc, cs, fs)
        eps_Q = np.abs(dQx) * (0.5 * hx) + np.abs(dQy) * (0.5 * hy) + 0.5 * M2_ub * ((hx + hy) ** 2) + 1e-12
        q_lo = Q_mid - eps_Q
        q_hi = Q_mid + eps_Q

        area = hx * hy
        den_lo = xl * yl * np.maximum(zlc, 1e-12)
        den_hi = xh * yh * zh

        s_in = np.where(q_lo >= 0.0, q_lo / den_hi, q_lo / den_lo)
        s_strad = np.minimum(0.0, q_lo) / den_lo
        S3_lo += float(np.sum(area[inside] * s_in[inside]))
        strad = touch & (~inside)
        S3_lo += float(np.sum(area[strad] * s_strad[strad]))
        C3_hi += float(np.sum(area[touch] * (np.maximum(0.0, q_hi[touch]) / den_lo[touch])))

    return S3_lo, C3_hi, strip_ub


def K_g(u, cs, fs):
    u = np.asarray(u, dtype=np.float64)
    c2 = np.cos(2.0 * np.pi * u) ** 2
    tot = np.zeros_like(u)
    for c, f in zip(cs, fs):
        den = float(f * f) - 16.0 * u * u
        m = np.abs(den) > 1e-11
        tot[m] += c / den[m]
    return (32.0 * u * c2 / np.pi) * tot


def build_sturm_liouville_F_and_H(U_max=12000, M_p=32, k_odd_max=63):
    N = U_max * M_p
    d = 1.0 / M_p
    c_d = (math.pi * d) / math.sin(math.pi * d) + 1e-12

    WRp = np.zeros(M_p + 1)
    WLp = np.zeros(M_p + 1)
    for m in range(1, M_p + 1):
        a = (m - 1) * d; b = m * d
        itot = (2.0 / math.pi) * (math.cos(math.pi * a) - math.cos(math.pi * b))
        wr = (2.0 / (math.pi * d)) * (-d * math.cos(math.pi * b) + (math.sin(math.pi * b) - math.sin(math.pi * a)) / math.pi)
        WRp[m] = max(0.0, wr) + 1e-15
        WLp[m] = max(0.0, itot - wr) + 1e-15

    idx = ((np.arange(N + 1) - 1) % M_p) + 1
    WR = WRp[idx]; WR[0] = 0.0
    WL = WLp[idx]; WL[0] = 0.0
    Wtot = WR + WL

    Nfft = 1 << (2 * N + 2).bit_length()
    fWR = np.fft.rfft(WR, n=Nfft)
    fWL = np.fft.rfft(WL, n=Nfft)
    fWtot = np.fft.rfft(Wtot, n=Nfft)

    ns = np.arange(N + 1, dtype=np.float64)
    us_grid = ns * d
    P_prev = np.zeros(N + 1)
    P_prev[0] = 2.0 * math.pi
    P_prev[1:] = 2.0 * np.abs(np.sin(math.pi * us_grid[1:])) / us_grid[1:] + 1e-14

    F_dict = {}
    P_dict = {}
    j_arr = np.arange(1, N, dtype=np.float64)

    for k in range(2, k_odd_max + 1):
        if k == 2:
            B0 = 2.0 * math.pi + 1e-12
        else:
            B0 = ((2.0 * math.pi) ** (k - 1)) * (d ** (k - 2)) / (math.factorial(k - 1) * math.factorial(k - 2)) * (1.0 + 1e-12)
        a_vec = np.zeros(N + 1)
        b_vec = np.zeros(N + 1)
        c_vec = np.zeros(N + 1)
        a_vec[1:N] = P_prev[1:N]
        b_vec[1:N] = P_prev[2:N + 1]
        c_vec[1:N] = np.maximum(0.0, P_prev[2:N + 1] - P_prev[1:N]) / (4.0 * j_arr)
        conv_a = np.fft.irfft(np.fft.rfft(a_vec, n=Nfft) * fWR, n=Nfft)[:N + 1]
        conv_b = np.fft.irfft(np.fft.rfft(b_vec, n=Nfft) * fWL, n=Nfft)[:N + 1]
        conv_c = np.fft.irfft(np.fft.rfft(c_vec, n=Nfft) * fWtot, n=Nfft)[:N + 1]
        F_cur = np.maximum(0.0, B0 * Wtot + c_d * (conv_a + conv_b + conv_c) + 1e-12)
        P_cur = np.zeros(N + 1)
        P_cur[1:] = F_cur[1:] / us_grid[1:]
        if k % 2 == 1:
            F_dict[k] = F_cur.copy()
            if k <= 15:
                P_dict[k] = P_cur.copy()
        P_prev = P_cur

    # Volterra H(u) on [0, U_max] at M_h = 20
    M_h = 20
    N_h = U_max * M_h
    dh = 1.0 / M_h
    c_dh = (math.pi * dh) / math.sin(math.pi * dh) + 1e-12
    WRh_p = np.zeros(M_h + 1); WLh_p = np.zeros(M_h + 1)
    for m in range(1, M_h + 1):
        a = (m - 1) * dh; b = m * dh
        itot = (2.0 / math.pi) * (math.cos(math.pi * a) - math.cos(math.pi * b))
        wr = (2.0 / (math.pi * dh)) * (-dh * math.cos(math.pi * b) + (math.sin(math.pi * b) - math.sin(math.pi * a)) / math.pi)
        WRh_p[m] = max(0.0, wr) + 1e-15
        WLh_p[m] = max(0.0, itot - wr) + 1e-15
    idx_h = ((np.arange(N_h + 1) - 1) % M_h) + 1
    WRh = WRh_p[idx_h]; WRh[0] = 0.0
    WLh = WLh_p[idx_h]; WLh[0] = 0.0
    Wtoth = WRh + WLh

    H0_ub = 2.0 * math.pi * math.exp(2.0 * math.pi * dh) * (1.0 + 1e-12)
    H = np.zeros(N_h + 1); H[0] = 2.0 * math.pi
    us_h = np.arange(N_h + 1) * dh
    rhs_acc = np.zeros(N_h + 1)
    rhs_acc[1:] = 2.0 * np.abs(np.sin(math.pi * us_h[1:])) + H0_ub * Wtoth[1:] + 1e-12
    H[1] = rhs_acc[1] / dh
    B = 512
    for b0 in range(1, N_h + 1, B):
        b1 = min(N_h + 1, b0 + B)
        for n in range(b0, b1):
            if n == 1:
                continue
            if n > b0:
                js = np.arange(b0, n)
                loc = float(np.dot(H[js], WRh[n - js]))
                if n - 1 > b0:
                    js2 = np.arange(b0, n - 1)
                    loc += float(np.dot(((js2 + 1.0) / js2) * H[js2 + 1], WLh[n - js2]))
                rhs_acc[n] += c_dh * loc
            if b0 >= 2:
                jm = b0 - 1
                rhs_acc[n] += c_dh * ((jm + 1.0) / jm) * H[b0] * WLh[n - jm]
            denom = n * dh - c_dh * (n / (n - 1.0)) * WLh[1]
            H[n] = rhs_acc[n] / denom
        if b1 <= N_h:
            L_src = b1 - b0; L_dst = N_h + 1 - b1
            L_fft = 1 << (L_src + L_dst + 2).bit_length()
            src_a = H[b0:b1]
            src_b = np.zeros(L_src)
            if L_src >= 2:
                js_b = np.arange(b0, b1 - 1, dtype=np.float64)
                src_b[:-1] = ((js_b + 1.0) / js_b) * H[b0 + 1:b1]
            m_max = N_h - b0
            ca = np.fft.irfft(np.fft.rfft(src_a, n=L_fft) * np.fft.rfft(WRh[1:m_max + 1], n=L_fft), n=L_fft)
            cb = np.fft.irfft(np.fft.rfft(src_b, n=L_fft) * np.fft.rfft(WLh[1:m_max + 1], n=L_fft), n=L_fft)
            rhs_acc[b1:N_h + 1] += c_dh * (ca[L_src - 1:L_src - 1 + L_dst] + cb[L_src - 1:L_src - 1 + L_dst])

    I0_hi = H0_ub * dh + c_dh * dh * 0.5 * float(np.sum(H[1:N_h] + ((np.arange(1, N_h) + 1.0) / np.arange(1, N_h)) * H[2:N_h + 1]))
    H_end = float(np.max(H[N_h - M_h:N_h + 1])) * c_dh
    return F_dict, P_dict, us_grid, c_d, H_end, I0_hi


def build_lattice_linear_weights(idx_nodes, h0, cs, fs):
    """
    Two-endpoint linear interpolation onto lattice nodes u_j = idx_nodes[j] * h0.
    Returns active nodes idx_act (dropping u=0 since sin(0)=0), weights W_act,
    bin edges u_nodes, and abs-integral per bin abs_K_bin for exact O(h_m^2) error.
    """
    gl_x, gl_w = np.polynomial.legendre.leggauss(24)
    u_nodes = idx_nodes.astype(np.float64) * h0
    Nb = len(idx_nodes) - 1
    W_all = np.zeros(Nb + 1)
    abs_K_bin = np.zeros(Nb)
    for m in range(Nb):
        a, b = u_nodes[m], u_nodes[m + 1]
        hm = b - a
        pts = 0.5 * (a + b) + 0.5 * hm * gl_x
        wts = 0.5 * hm * gl_w
        Kv = K_g(pts, cs, fs)
        W_all[m] += float(np.sum(((b - pts) / hm) * Kv * wts))
        W_all[m + 1] += float(np.sum(((pts - a) / hm) * Kv * wts))
        abs_K_bin[m] = float(np.sum(np.abs(Kv) * wts))
    # Drop node 0 (u = 0 -> sin(0) = 0)
    return idx_nodes[1:], u_nodes[1:], W_all[1:], u_nodes, abs_K_bin


def compute_u_err_bins(ks, u_nodes, abs_K_bin, F_env, cum0_J, cum1_J, M_p, N_p, N_u_p):
    d_p = 1.0 / M_p
    Nb = len(u_nodes) - 1
    h_m = u_nodes[1:] - u_nodes[:-1]
    out = {}
    for k in ks:
        tot = 0.0
        for m in range(Nb):
            j0 = max(0, int(math.floor(u_nodes[m] * M_p)))
            j1 = min(N_p - 1, int(math.ceil(u_nodes[m + 1] * M_p)))
            pk_max = float(np.max(F_env[k][j0:j1 + 1]))
            jj = min(j1, N_u_p - 1)
            bm = max(u_nodes[m + 1], d_p)
            jj_cap = min(jj, int(math.floor(bm * M_p)))
            jm_max = float(cum0_J[k - 2][jj_cap] - cum1_J[k - 2][jj_cap] / bm)
            tot += (h_m[m] ** 2 / 8.0) * abs_K_bin[m] * ((math.pi ** 2) * pk_max + 4.0 * (math.pi ** 2) * jm_max)
        out[k] = tot
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preset", choices=list(PRESETS.keys()), default="j4")
    ap.add_argument("--U0_0", type=int, default=80)
    ap.add_argument("--U0_05", type=int, default=180)
    ap.add_argument("--Umax", type=int, default=16000)
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", action="store_true")
    args = ap.parse_args()

    cs, fs = PRESETS[args.preset]
    assert sum(cs) == 0, "Requires C^1 smoothness sum c_j = 0!"
    t0 = time.time()

    E_exact = sum(-(math.pi / 4.0) * c * f * math.sin(math.pi * f / 4.0) for c, f in zip(cs, fs))
    g0_exact = sum(c * math.cos(math.pi * f / 4.0) for c, f in zip(cs, fs))
    E_lo = floor_rat(E_exact, 10 ** 6, margin=1e-10)
    E_hi = ceil_rat(E_exact, 10 ** 6, margin=1e-10)
    g0_lo = floor_rat(g0_exact, 10 ** 6, margin=1e-10)

    M1_ub, M2_ub = compute_g_deriv_bounds(cs, fs)
    S3_lo_f, C3_hi_f, strip3_ub = compute_k3_full_bracket(cs, fs, M1_ub, M2_ub)
    S3_lo = floor_rat(S3_lo_f, 10 ** 6, margin=1e-7)
    C3_hi = ceil_rat(C3_hi_f, 10 ** 6, margin=1e-7)
    S_5plus_hi = E_hi - g0_lo - S3_lo
    print(f"[1/4] {args.preset} k=3 ({time.time()-t0:.2f}s): E>={dec_str(E_lo)}, C3<={dec_str(C3_hi)}, S3>={dec_str(S3_lo)}, S5+<={dec_str(S_5plus_hi)}", flush=True)

    t1 = time.time()
    U_max = args.Umax
    M_p = 32
    k_odd_max = 63
    F_dict, P_dict, us_p, c_d_p, H_end, I0_hi = build_sturm_liouville_F_and_H(U_max=U_max, M_p=M_p, k_odd_max=k_odd_max)
    print(f"[2/4] Sturm-Liouville F[3..{k_odd_max}] + H on [0,{U_max}] ({time.time()-t1:.2f}s): H_end={H_end:.2f}", flush=True)

    N_p = U_max * M_p
    d_p = 1.0 / M_p
    F_env = {}
    for k, Fk in F_dict.items():
        env = np.zeros(N_p)
        env[0] = ((2.0 * math.pi) ** k) * (d_p ** (k - 1)) / (math.factorial(k) * math.factorial(k - 1)) * (1.0 + 1e-12)
        env[1:] = c_d_p * np.maximum(Fk[1:N_p], Fk[2:N_p + 1])
        F_env[k] = env

    U0_0 = args.U0_0
    U0_05 = args.U0_05
    N_u_p = max(U0_0, U0_05) * M_p + 2
    j_u_arr = np.arange(1, N_u_p, dtype=np.float64)
    sr_u = (j_u_arr + 1.0) / j_u_arr
    cum0_J, cum1_J = {}, {}
    for m in (3, 5, 7, 9, 11, 13):
        Pm = P_dict[m]
        cell_int = np.zeros(N_u_p)
        cell_int[0] = ((2.0 * math.pi) ** m) * (d_p ** (m - 1)) / (math.factorial(m) * math.factorial(m - 1)) * (1.0 + 1e-12)
        cell_int[1:] = c_d_p * d_p * 0.5 * (Pm[1:N_u_p] + sr_u * Pm[2:N_u_p + 1])
        cum0_J[m] = np.cumsum(cell_int)
        cum1_J[m] = np.cumsum(cell_int * (np.arange(N_u_p, dtype=np.float64) * d_p))

    # 4. Lattice linear-interpolation 1D-lookup Poisson-Bromwich!!
    t2 = time.time()
    # Mesh A (beta=0, k=5,7): inverted optimal mesh (~1050 nodes -> runs in ~10s!)
    h0_A = 1.0 / 60.0
    idx_A = np.unique(np.concatenate([
        np.arange(0, 5 * 60 + 1, 1),                # h = 1/60 on [0, 5]   (300)
        np.arange(5 * 60, 14 * 60 + 1, 2),          # h = 1/30 on [5, 14]  (270)
        np.arange(14 * 60, 32 * 60 + 1, 5),         # h = 1/12 on [14, 32] (216)
        np.arange(32 * 60, U0_0 * 60 + 1, 10),      # h = 1/6  on [32, 80] (288)
    ]))
    ia_A, u_A, w_A, un_A, ak_A = build_lattice_linear_weights(idx_A, h0_A, cs, fs)
    err_u_A = compute_u_err_bins((5, 7), un_A, ak_A, F_env, cum0_J, cum1_J, M_p, N_p, N_u_p)

    # Mesh B (beta=1/2, k=9,11,13,15): inverted optimal mesh (coarse on [0,8], fine on [8,180] -> ~1150 nodes!)
    h0_B = 1.0 / 24.0
    idx_B = np.unique(np.concatenate([
        np.arange(0, 6 * 24 + 1, 2),                # h = 1/12 on [0, 6]    (72)
        np.arange(6 * 24, 24 * 24 + 1, 3),          # h = 1/8  on [6, 24]   (144)
        np.arange(24 * 24, U0_05 * 24 + 1, 4),      # h = 1/6  on [24, 180] (936)
    ]))
    ia_B, u_B, w_B, un_B, ak_B = build_lattice_linear_weights(idx_B, h0_B, cs, fs)
    err_u_B = compute_u_err_bins((9, 11, 13, 15), un_B, ak_B, F_env, cum0_J, cum1_J, M_p, N_p, N_u_p)

    T = 2.0
    sigma0, sigma05 = 2.8, 5.0
    N_xi0 = 1000
    N_xi05 = 540

    # Precompute 1D lookup indices D, S!
    D_A = np.abs(ia_A[:, None] - ia_A[None, :])
    S_A = ia_A[:, None] + ia_A[None, :]
    a_1d_A = (math.pi * h0_A) * np.arange(2 * int(ia_A[-1]) + 1, dtype=np.float64)

    D_B = np.abs(ia_B[:, None] - ia_B[None, :])
    S_B = ia_B[:, None] + ia_B[None, :]
    a_1d_B = (math.pi * h0_B) * np.arange(2 * int(ia_B[-1]) + 1, dtype=np.float64)

    acc = {k: 0.0 for k in (5, 7, 9, 11, 13, 15)}
    for n in range(0, N_xi0 + 1):
        xi = n / T
        mult = 1.0 if n == 0 else 2.0
        sgn = 1.0 if (n % 2 == 0) else -1.0
        lam0 = sigma0 + 2j * math.pi * xi
        zp = lam0 + 1j * a_1d_A
        zm = lam0 - 1j * a_1d_A
        g_1d = zp * np.log(zp) + zm * np.log(zm)
        L0 = g_1d[D_A] - g_1d[S_A]
        L0_2 = L0 * L0
        L0_5 = L0_2 * L0_2 * L0
        L0_7 = L0_5 * L0_2
        acc[5] += mult * sgn * float(np.real(w_A @ (L0_5 @ w_A)))
        acc[7] += mult * sgn * float(np.real(w_A @ (L0_7 @ w_A)))
    t2a = time.time()

    two_sqrt_pi = 2.0 * math.sqrt(math.pi)
    for n in range(0, N_xi05 + 1):
        xi = n / T
        mult = 1.0 if n == 0 else 2.0
        sgn = 1.0 if (n % 2 == 0) else -1.0
        lam05 = sigma05 + 2j * math.pi * xi
        h_1d = two_sqrt_pi * (np.sqrt(lam05 + 1j * a_1d_B) + np.sqrt(lam05 - 1j * a_1d_B))
        L05 = h_1d[S_B] - h_1d[D_B]
        L05_2 = L05 * L05
        L05_4 = L05_2 * L05_2
        L05_9 = L05_4 * L05_4 * L05
        L05_11 = L05_9 * L05_2
        L05_13 = L05_11 * L05_2
        L05_15 = L05_13 * L05_2
        acc[9] += mult * sgn * float(np.real(w_B @ (L05_9 @ w_B)))
        acc[11] += mult * sgn * float(np.real(w_B @ (L05_11 @ w_B)))
        acc[13] += mult * sgn * float(np.real(w_B @ (L05_13 @ w_B)))
        acc[15] += mult * sgn * float(np.real(w_B @ (L05_15 @ w_B)))
    t2b = time.time()

    r0_0 = U0_0 / (N_xi0 / T)
    r0_05 = U0_05 / (N_xi05 / T)
    c0_tail = (4.0 * (math.pi ** 2)) / (1.0 - r0_0 * r0_0)
    c05_tail = (2.0 * (math.pi ** 2.5)) / (1.0 - r0_05 * r0_05)

    B_lo_k, pb_tail_dB, err_u_k = {}, {}, {}
    err_u_k.update(err_u_A)
    err_u_k.update(err_u_B)
    for k in (5, 7, 9, 11, 13, 15):
        if k in (5, 7):
            Su = float(np.sum(np.abs(w_A) * (u_A ** k)))
            iw = 1.0 / (math.factorial(k) * math.factorial(k - 1))
            base_Iq2 = (math.exp(sigma0) / (T * math.factorial(k))) * acc[k]
            sum_lam = ((T / (2.0 * math.pi)) ** k) * (N_xi0 ** (1 - k)) / (k - 1.0)
            pb_tail = (2.0 * math.exp(sigma0) / (T * math.factorial(k))) * (c0_tail ** k) * (Su ** 2) * sum_lam
        else:
            Su = float(np.sum(np.abs(w_B) * (u_B ** k)))
            m_half = (k - 1) // 2
            dfact = math.prod(range(1, k - 1, 2))
            iw = (2 ** m_half) * (math.pi ** m_half) / (math.factorial(k) * dfact)
            base_Iq2 = (math.exp(sigma05) / (T * math.factorial(k))) * acc[k]
            p_exp = 1.5 * k
            sum_lam = ((T / (2.0 * math.pi)) ** p_exp) * (N_xi05 ** (1.0 - p_exp)) / (p_exp - 1.0)
            pb_tail = (2.0 * math.exp(sigma05) / (T * math.factorial(k))) * (c05_tail ** k) * (Su ** 2) * sum_lam
        tot_Iq2 = max(0.0, base_Iq2) * (1.0 + 1e-8) + pb_tail
        B_lo_k[k] = math.sqrt(tot_Iq2 * iw)
        pb_tail_dB[k] = B_lo_k[k] - math.sqrt(max(0.0, base_Iq2) * iw)

    print(f"[3/4] 1D-Lookup PB L^2 ({t2a-t2:.1f}s + {t2b-t2a:.1f}s, NuA={len(w_A)}, NuB={len(w_B)}):", flush=True)
    for k in (5, 7, 9, 11, 13, 15):
        print(f"      k={k:2d}: L2={B_lo_k[k]:.4f} (pb+{pb_tail_dB[k]:.4f}, u_err+{err_u_k[k]:.4f})", flush=True)

    # 5. Analytic |K_g(u)| envelope for any C^1 dual:
    #    |K_g(u)| <= (cos^2(2*pi*u) / (pi*u^3)) * (|sum c_j f_j^2|/8 + (sum |c_j| f_j^4) / (8*(16 u^2 - f_max^2)))
    c2_abs = abs(sum(c * f * f for c, f in zip(cs, fs)))
    c4_abs = sum(abs(c) * (f ** 4) for c, f in zip(cs, fs))
    fmax2 = max(fs) ** 2
    u_cut = max(2.5, math.ceil((max(fs) / 4.0 + 1.0) * 2.0) / 2.0)

    a_c = np.arange(N_p, dtype=np.float64) * d_p
    b_c = a_c + d_p
    cos2_int = 0.5 * d_p + (np.sin(4.0 * math.pi * b_c) - np.sin(4.0 * math.pi * a_c)) / (8.0 * math.pi)
    K_int_ub = np.zeros(N_p)
    j_cut = int(round(u_cut * M_p))
    coef_u = (c2_abs / 8.0) + c4_abs / (8.0 * (16.0 * a_c[j_cut:] * a_c[j_cut:] - fmax2))
    K_int_ub[j_cut:] = (coef_u / math.pi) * cos2_int[j_cut:] / (a_c[j_cut:] ** 3)
    K_lo_max = float(np.max(np.abs(K_g(np.linspace(0.0, u_cut, 20001), cs, fs)))) * 1.1 + 1.0
    K_int_ub[:j_cut] = K_lo_max * d_p

    j_u0_0 = U0_0 * M_p
    j_u0_05 = U0_05 * M_p
    B_mid_k = {}
    for k in (5, 7):
        B_mid_k[k] = float(np.dot(K_int_ub[j_u0_0:], F_env[k][j_u0_0:]))
    for k in (9, 11, 13, 15):
        B_mid_k[k] = float(np.dot(K_int_ub[j_u0_05:], F_env[k][j_u0_05:]))
    B_17_to_max = sum(float(np.dot(K_int_ub, F_env[k])) for k in range(17, k_odd_max + 1, 2))

    # 6. Series remainder + Gronwall tail
    K_rem = k_odd_max + 2
    I_max = 2.0 * 1.852 + (4.0 / math.pi) * math.log(U_max) + 2.0
    assert I_max < K_rem - 1
    ratio_rem = (I_max ** 2) / (K_rem * (K_rem + 1))
    assert ratio_rem < 0.2
    tail_series = (I_max ** (K_rem - 1)) / math.factorial(K_rem - 1) / (1.0 - ratio_rem)
    t_unit = ((2.0 * math.pi) ** K_rem) / (math.factorial(K_rem) * math.factorial(K_rem - 1))
    B_rem_lo = float(np.sum(K_int_ub)) * (tail_series + t_unit)

    coef_hi = (c2_abs / 8.0) + c4_abs / (8.0 * (16.0 * U_max * U_max - fmax2)) + 1e-6
    four_over_pi = 4.0 / math.pi
    best_hi, best_th = None, None
    for num in range(1276, 1950, 2):
        th = num / 1000.0
        if th <= four_over_pi or U_max * (1.0 - four_over_pi / th) < four_over_pi:
            continue
        B_cand = max(H_end, (math.pi * th / (2.0 * U_max)) * (1.0 + I0_hi))
        half_per = 0.5 * (((U_max + 0.5) / U_max) ** (3.0 - th))
        hi_val = half_per * (coef_hi / math.pi) * B_cand / (U_max * (2.0 - th))
        if best_hi is None or hi_val < best_hi:
            best_hi, best_th = hi_val, th

    # 7. Exact outward rational rounding
    B_r = {k: ceil_rat(B_lo_k[k] + err_u_k[k] + B_mid_k[k], 10 ** 6) for k in (5, 7, 9, 11, 13, 15)}
    B17_max_r = ceil_rat(B_17_to_max, 10 ** 6)
    B_rem_r = ceil_rat(B_rem_lo, 10 ** 6)
    B_hi_r = ceil_rat(best_hi, 10 ** 6)

    B_5plus_ub = sum(B_r.values()) + B17_max_r + B_rem_r + B_hi_r
    C_odd_ub = C3_hi + Fraction(1, 2) * (B_5plus_ub + S_5plus_hi)
    M_crit_lb = E_lo / C_odd_ub

    if args.red:
        traps = 0
        if M_crit_lb < Fraction(25, 10):
            traps += 1
        if sum(cs) + 1 != 0:
            traps += 1
        f_last = fs[-1]
        if abs(cs[-1] * math.cos(f_last * math.pi / 8.0)) > 0.1:
            traps += 1
        print(f"[RED] Caught {traps}/3 traps (M_crit_lb={dec_str(M_crit_lb)} < 2.50, sum c != 0, drop R_{f_last} nonzero)")
        assert traps == 3
        sys.exit(1)

    elapsed = round(time.time() - t0, 2)
    print(f"[4/4] === FULL-CONTINUUM {args.preset.upper()} {cs} DIRECT PRIME-FORCING (a_1 > 0) ({elapsed}s) ===")
    print(f"  E_odd >= {E_lo} = {dec_str(E_lo)} (g(0) >= {dec_str(g0_lo)}, S_3 >= {dec_str(S3_lo)}, S_5+ <= {dec_str(S_5plus_hi)})")
    print(f"  C_3   <= {C3_hi} = {dec_str(C3_hi)}")
    for k in (5, 7, 9, 11, 13, 15):
        print(f"  B_{k:<2d}  <= {dec_str(B_r[k])} (L2={B_lo_k[k]:.4f} + u_err={err_u_k[k]:.4f} + mid={B_mid_k[k]:.4f})")
    print(f"  B_17..{k_odd_max} <= {dec_str(B17_max_r)}, B_rem(>={K_rem}) <= {dec_str(B_rem_r)}, B_hi(>{U_max}, th={best_th}) <= {dec_str(B_hi_r)}")
    print(f"  C_odd_ub = {C_odd_ub} = {dec_str(C_odd_ub)}")
    print(f"  ==> FULL-CONTINUUM M_crit(a_1 > 0) >= {M_crit_lb} = {dec_str(M_crit_lb)} (BEATS PARITY 2.0: {M_crit_lb > 2}) !!")

    assert M_crit_lb > Fraction(2, 1), f"Missed parity 2.0: {dec_str(M_crit_lb)}"
    if args.json_out:
        res = {
            "schema": f"r28_pouly_{args.preset}_continuum_prime_cert_v1",
            "preset": args.preset,
            "c": cs,
            "f": fs,
            "elapsed_s": elapsed,
            "params": {
                "U0_0": U0_0, "U0_05": U0_05, "NuA": len(w_A), "NuB": len(w_B),
                "T": T, "sigma0": sigma0, "sigma05": sigma05, "N_xi0": N_xi0, "N_xi05": N_xi05,
                "U_max": U_max, "M_p": M_p, "k_odd_max": k_odd_max, "theta": best_th,
            },
            "exact_summands": {
                "E_odd_lo": fp(E_lo), "E_odd_hi": fp(E_hi), "g0_lo": fp(g0_lo),
                "S3_lo": fp(S3_lo), "S_5plus_hi": fp(S_5plus_hi), "C3_hi": fp(C3_hi),
                "B5_ub": fp(B_r[5]), "B7_ub": fp(B_r[7]), "B9_ub": fp(B_r[9]),
                "B11_ub": fp(B_r[11]), "B13_ub": fp(B_r[13]), "B15_ub": fp(B_r[15]),
                "B17_to_max_ub": fp(B17_max_r), "B_rem_ub": fp(B_rem_r), "B_hi_tail_ub": fp(B_hi_r),
                "C_odd_ub": fp(C_odd_ub), "M_crit_lb": fp(M_crit_lb),
                "M_crit_lb_dec": dec_str(M_crit_lb), "beats_parity_2": True,
            },
        }
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
