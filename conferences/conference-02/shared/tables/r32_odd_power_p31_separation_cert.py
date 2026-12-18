#!/usr/bin/env python3
"""
r32_odd_power_p31_separation_cert.py

100% STDLIB-ONLY, ZERO-FLOAT, ZERO-ISQRT, ZERO-INTEGRATION, ZERO-GRID, ZERO-PI,
ZERO-LOG2, ZERO-INFINITE-TAIL PURE-RATIONAL STRICT DEGREE-SEPARATION CERTIFICATE
via Global Univariate Weighted-SOS (Popescu 2005; Magron-Safey El Din-Schweighofer 2019)
+ Exact Liouville (1839) Dirichlet Moments + Exact Odd-Power Annihilation!

Proves strictly inside the unweighted pure odd-power span {(1 - 2s)_+^d : d = 3, 5, ..., 31}
(ZERO even powers, ZERO Fourier cosines, ZERO Volterra/Bromwich, ZERO 2D/4D integration):
  - P_31(s) = (1 - 2s)^3 sum_{j=0}^{14} beta_j C(14, j) t^j (1 - t)^{14 - j} >= 0 on [0, 1/2]
    (t = (1 - 2s)^2, all 15 beta_j > 0, vanishing order 3 clearing DMS-2026-06 App C.1 & C.2),
  - E_odd(P_31) = 1, P_31(0) = 22151/25006, exact conservation P_31(0) + sum_{k=3..31} S_k == 1,
  - Exact degree-8 global weighted-SOS on k = 3 (S_3-canonical exact moments m_3[0..8]),
  - Pure 1-square quadratic weighted-SOS (t + s_k)^2 / (4 s_k) on ALL 13 odd lengths k = 5..29,
  - Exact constant R_31(x) == S_31 on Delta_31, and Q_k(P_31) == 0 identically for all odd k >= 33,
  - STRICT SEPARATION ABOVE ENTIRE D <= 15 UNWEIGHTED ODD-POWER SPAN CONVERSE (r32_oddspan.json):
      M_crit(inf, P_31) >= 1 / C_odd_ub > 2.306 > 2301165/1000000 = 2.301165 !!

Provenance tag:
  [100% Pure Rational Algebra (python3 -I, zero float, zero isqrt, zero pi, zero log 2,
   zero numerical integration) + Liouville (1839) + Popescu (2005) + Magron-Safey El Din-
   Schweighofer (2019) | Full reference even-Omega simplex (t = inf, ZERO even powers,
   ZERO Fourier cosines, ZERO Type II, ZERO rough cut), conditional on the single prime-free
   even-Omega projection inequality E[R_P^(even)] <= E_ref[R_P^(even)]; fixed-shift +2
   arithmetic evaluation remains open.]

Usage:
  python3 -I r32_odd_power_p31_separation_cert.py
  python3 -I r32_odd_power_p31_separation_cert.py --write --json out.json
  python3 -I r32_odd_power_p31_separation_cert.py --red [bad_bernstein|bad_sos_pos|bad_sos_sub|overshoot_M]
"""

import argparse
import json
import sys
import time
from fractions import Fraction
from math import comb, factorial, gcd

assert __debug__, "Do not run with -O; assertions are the proof checks."

FACS = [factorial(i) for i in range(300)]

WITNESS_DATA = json.loads(r"""{"name":"P31_SOS_STRICT_SEP","D":31,"scale":100000,"beta_int":[1692274,152748,611507,194647,264674,214956,169190,163124,141334,129420,118299,109132,101296,94525,88604],"d3":8,"witnesses":{"3":{"deg":8,"phi":[[45953,10000000],[2753521,5000000],[139618839,10000000],[-300386641,2000000],[3906003411,5000000],[-22151177727,10000000],[35087057571,10000000],[-14597595291,5000000],[1989880283,2000000]],"sos_pos":[[[45953,10000000],[[1,1],[2753521,45953],[-2103593268029978170281874709,6892950000000000000000000],[122371757634988127837527323,459530000000000000000000],[98048116524984439398756833,2872062500000000000000000]]],[[9218417280231586858962988502677,34464750000000000000000000000000],[[0,1],[1,1],[265781377798894689917474767246552,9218417280231586858962988502677],[-16150489281064375866391331780418849,184368345604631737179259770053540],[21404085474507512983849163599041891,368736691209263474358519540107080]]],[[63827543343622918601221715539001083651175902747992710300391894789309347279017171,2074143888052107043266672413102325000000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-173178739311562158574126282701227472983002915060683612994538513014523036662665555,63827543343622918601221715539001083651175902747992710300391894789309347279017171],[540722897951686951371496350623090012601264747247330726219072873494261864733503276,319137716718114593006108577695005418255879513739963551501959473946546736395085855]]],[[12571412405034529059465618748047660916471772794597037638713714543587174921359704927062643790843984957735909,19148263003086875580366514661700325095352770824397813090117568436792804183705151300000000000000000000000000000],[[0,1],[0,1],[0,1],[1,1],[-23797028486982007290507311440654418010262751652975182300258769247836902514290972474768595884439027549372435,25142824810069058118931237496095321832943545589194075277427429087174349842719409854125287581687969915471818]]],[[120032198886183881861999339438824882533295532440321371620526360410580535465480705101688781840993930836613980365786803122878053074499,6285706202517264529732809374023830458235886397298518819356857271793587460679852463531321895421992478867954500000000000000000000000000000],[[0,1],[0,1],[0,1],[0,1],[1,1]]]],"sos_sub":[[[45953,10000000],[[1,1],[-2246479,45953],[438976179841916227256748599,1378590000000000000000000],[-312076407554576873118949883,459530000000000000000000],[212428198743275384408710711,459530000000000000000000]]],[[366276774614423608870631630153,6892950000000000000000000000000],[[0,1],[1,1],[-3050868778160231278590676073291,366276774614423608870631630153],[681907526593903738226662881678,33297888601311237170057420923],[-11300387752952512155671654120811,732553549228847217741263260306]]],[[91253413414936152315454652452694042792102601541875218553302578138220365799,3296490971529812479835684671377000000000000000000000000000000000000000000000],[[0,1],[0,1],[1,1],[-330173947251027946203761102006273414079541875857295614270618143799486406849,91253413414936152315454652452694042792102601541875218553302578138220365799],[298995628545350515945416743694466942013488212653422658703900774771881284533,91253413414936152315454652452694042792102601541875218553302578138220365799]]],[[2226195438447098246284305921194443256383517592673224397944080488268462316258548584646403858568531,6844006006120211423659098933952053209407695115640641391497693360366527434925000000000000000000000000],[[0,1],[0,1],[0,1],[1,1],[-2626886305980951527791020163598535857351419832290051818253643864066816135405577068437463382545703,2226195438447098246284305921194443256383517592673224397944080488268462316258548584646403858568531]]],[[4777944174090427680124467796472891050132454052924429386717617515586018986936868328843310713787698325350186162437361003,445239087689419649256861184238888651276703518534644879588816097653692463251709716929280771713706200000000000000000000000000],[[0,1],[0,1],[0,1],[0,1],[1,1]]]]},"5":{"deg":2,"phi":[[341173,4000000],[1,2],[250000,341173]],"sos_pos":[[[250000,341173],[[341173,1000000],[1,1]]]],"sos_sub":[[[250000,341173],[[-341173,1000000],[1,1]]]]},"7":{"deg":2,"phi":[[167221,4000000],[1,2],[250000,167221]],"sos_pos":[[[250000,167221],[[167221,1000000],[1,1]]]],"sos_sub":[[[250000,167221],[[-167221,1000000],[1,1]]]]},"9":{"deg":2,"phi":[[414563,40000000],[1,2],[2500000,414563]],"sos_pos":[[[2500000,414563],[[414563,10000000],[1,1]]]],"sos_sub":[[[2500000,414563],[[-414563,10000000],[1,1]]]]},"11":{"deg":2,"phi":[[293031,200000000],[1,2],[12500000,293031]],"sos_pos":[[[12500000,293031],[[293031,50000000],[1,1]]]],"sos_sub":[[[12500000,293031],[[-293031,50000000],[1,1]]]]},"13":{"deg":2,"phi":[[104441,800000000],[1,2],[50000000,104441]],"sos_pos":[[[50000000,104441],[[104441,200000000],[1,1]]]],"sos_sub":[[[50000000,104441],[[-104441,200000000],[1,1]]]]},"15":{"deg":2,"phi":[[65293,8000000000],[1,2],[500000000,65293]],"sos_pos":[[[500000000,65293],[[65293,2000000000],[1,1]]]],"sos_sub":[[[500000000,65293],[[-65293,2000000000],[1,1]]]]},"17":{"deg":2,"phi":[[151263,400000000000],[1,2],[25000000000,151263]],"sos_pos":[[[25000000000,151263],[[151263,100000000000],[1,1]]]],"sos_sub":[[[25000000000,151263],[[-151263,100000000000],[1,1]]]]},"19":{"deg":2,"phi":[[490883,40000000000000],[1,2],[2500000000000,490883]],"sos_pos":[[[2500000000000,490883],[[490883,10000000000000],[1,1]]]],"sos_sub":[[[2500000000000,490883],[[-490883,10000000000000],[1,1]]]]},"21":{"deg":2,"phi":[[10473,40000000000000],[1,2],[2500000000000,10473]],"sos_pos":[[[2500000000000,10473],[[10473,10000000000000],[1,1]]]],"sos_sub":[[[2500000000000,10473],[[-10473,10000000000000],[1,1]]]]},"23":{"deg":2,"phi":[[143837,40000000000000000],[1,2],[2500000000000000,143837]],"sos_pos":[[[2500000000000000,143837],[[143837,10000000000000000],[1,1]]]],"sos_sub":[[[2500000000000000,143837],[[-143837,10000000000000000],[1,1]]]]},"25":{"deg":2,"phi":[[126071,4000000000000000000],[1,2],[250000000000000000,126071]],"sos_pos":[[[250000000000000000,126071],[[126071,1000000000000000000],[1,1]]]],"sos_sub":[[[250000000000000000,126071],[[-126071,1000000000000000000],[1,1]]]]},"27":{"deg":2,"phi":[[1,4000000000000000],[1,2],[250000000000000,1]],"sos_pos":[[[250000000000000,1],[[1,1000000000000000],[1,1]]]],"sos_sub":[[[250000000000000,1],[[-1,1000000000000000],[1,1]]]]},"29":{"deg":2,"phi":[[1,4000000000000000],[1,2],[250000000000000,1]],"sos_pos":[[[250000000000000,1],[[1,1000000000000000],[1,1]]]],"sos_sub":[[[250000000000000,1],[[-1,1000000000000000],[1,1]]]]}}}""")


def mk_frac(pair):
    return Fraction(pair[0], pair[1])


def div_floor(a, b):
    assert b > 0
    return a // b


def div_ceil(a, b):
    assert b > 0
    return -((-a) // b)


def ceil_rat(f, den=10 ** 8):
    return Fraction(div_ceil(f.numerator * den, f.denominator), den)


def fmt_dec6(fr):
    neg = fr < 0
    q = -fr if neg else fr
    v = div_floor(q.numerator * 10 ** 6, q.denominator)
    s = f"{v // 10**6}.{v % 10**6:06d}"
    return ("-" + s) if neg else s


def fpair(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def log_sinh_over_z(M):
    a = [Fraction(1, FACS[2 * b + 1]) for b in range(M + 1)]
    beta = [Fraction(0)] * (M + 1)
    for b in range(1, M + 1):
        s = b * a[b]
        for j in range(1, b):
            s -= j * beta[j] * a[b - j]
        beta[b] = s / b
    return beta


def build_H_polys(M):
    beta = log_sinh_over_z(M)
    H = [{tuple([0] * M): Fraction(1)}]
    for m in range(1, M + 1):
        cur = {}
        for b in range(1, m + 1):
            c_b = Fraction(b, m) * beta[b]
            for mon, val in H[m - b].items():
                nm = list(mon)
                nm[b - 1] += 1
                t_nm = tuple(nm)
                cur[t_nm] = cur.get(t_nm, Fraction(0)) + c_b * val
        H.append({k: v for k, v in cur.items() if v != 0})
    return H


def exact_moments_k3_s3(c, D, q_max):
    """Exact Dirichlet moments E_Dir[R_3^q] via S_3-canonical orbit sums (100% pure int)."""
    M = (D - 3) // 2
    Rk = {}
    pref = Fraction(4, 12)
    for m in range(M + 1):
        d = 3 + 2 * m
        gm = pref * FACS[d] * c[m]
        for a in range(m + 1):
            for b in range(m - a + 1):
                g = m - a - b
                Rk[(a, b, g)] = Rk.get((a, b, g), Fraction(0)) + gm / (
                    FACS[2 * a + 1] * FACS[2 * b + 1] * FACS[2 * g + 1]
                )
    lcm_d = 1
    for v in Rk.values():
        lcm_d = lcm_d * v.denominator // gcd(lcm_d, v.denominator)
    Rk_list = [(a, b, g, int(v * lcm_d)) for (a, b, g), v in Rk.items() if v != 0]
    cur_orb = {(0, 0, 0): 1}
    eqs = [Fraction(1)]
    for q in range(1, q_max + 1):
        nxt = {}
        for (a1, b1, g1), v1 in cur_orb.items():
            for a2, b2, g2, v2 in Rk_list:
                x, y, z = a1 + a2, b1 + b2, g1 + g2
                if x > y:
                    x, y = y, x
                if y > z:
                    y, z = z, y
                if x > y:
                    x, y = y, x
                key = (x, y, z)
                nxt[key] = nxt.get(key, 0) + v1 * v2
        cur_orb = nxt
        by_S = {}
        for (a, b, g), v in cur_orb.items():
            S = a + b + g
            by_S[S] = by_S.get(S, 0) + v * FACS[2 * a] * FACS[2 * b] * FACS[2 * g]
        eqs.append(sum(Fraction(2 * num, FACS[2 + 2 * S]) for S, num in by_S.items()) / (lcm_d ** q))
    return eqs


def exact_moments_general(k, c, D, q_max):
    M = (D - k) // 2
    Hk = build_H_polys(M)
    Rk = {}
    pref = Fraction(2 ** (k - 1), FACS[k] * FACS[k - 1])
    for m in range(M + 1):
        d = k + 2 * m
        gm = pref * FACS[d] * c[(d - 3) // 2]
        for mon, val in Hk[m].items():
            Rk[mon] = Rk.get(mon, Fraction(0)) + gm * val
    lcm_d = 1
    for v in Rk.values():
        lcm_d = lcm_d * v.denominator // gcd(lcm_d, v.denominator)
    Rk_i = {mon: int(v * lcm_d) for mon, v in Rk.items() if v != 0}
    W_max = M * q_max
    G_i = {}

    def gen(idx, rem, cur):
        if idx == M:
            B = sum((b + 1) * r for b, r in enumerate(cur))
            den = 1
            for r in cur:
                den *= FACS[r]
            G_i[tuple(cur)] = FACS[2 * B] // den
            return
        b = idx + 1
        for r in range(rem // b + 1):
            cur.append(r)
            gen(idx + 1, rem - b * r, cur)
            cur.pop()

    gen(0, W_max, [])

    def mul_t_i(X, Y):
        Xb, Yb = {}, {}
        for mon, v in X.items():
            Xb.setdefault(sum((b + 1) * e for b, e in enumerate(mon)), []).append((mon, v))
        for mon, v in Y.items():
            Yb.setdefault(sum((b + 1) * e for b, e in enumerate(mon)), []).append((mon, v))
        res = {}
        for w1, l1 in Xb.items():
            for w2, l2 in Yb.items():
                if w1 + w2 > W_max:
                    continue
                for m1, v1 in l1:
                    for m2, v2 in l2:
                        nm = tuple(a + b for a, b in zip(m1, m2))
                        res[nm] = res.get(nm, 0) + v1 * v2
        return res

    res = {tuple([0] * M): 1}
    base = G_i
    e = k
    while e > 0:
        if e & 1:
            res = mul_t_i(res, base)
        e >>= 1
        if e:
            base = mul_t_i(base, base)
    Gk = res
    fk1 = FACS[k - 1]
    cur = {tuple([0] * M): 1}
    eqs = [Fraction(1)]
    for q in range(1, q_max + 1):
        nxt = {}
        for m1, v1 in cur.items():
            for m2, v2 in Rk_i.items():
                nm = tuple(a + b for a, b in zip(m1, m2))
                nxt[nm] = nxt.get(nm, 0) + v1 * v2
        cur = nxt
        by_B = {}
        for mon, v in cur.items():
            B = sum((b + 1) * r for b, r in enumerate(mon))
            pe = 1
            for r in mon:
                pe *= FACS[r]
            by_B[B] = by_B.get(B, 0) + v * pe * Gk[mon]
        eqs.append(sum(Fraction(fk1 * num, FACS[k - 1 + 2 * B]) for B, num in by_B.items()) / (lcm_d ** q))
    return eqs


def verify_sos_identity(target_poly, sos_terms, label):
    deg = len(target_poly) - 1
    acc = [Fraction(0)] * (deg + 1)
    assert len(sos_terms) >= 1, f"{label}: empty SOS list"
    for idx, (w_pair, q_pairs) in enumerate(sos_terms):
        w = mk_frac(w_pair)
        assert w > 0, f"{label}: non-positive weight at term {idx}"
        q = [mk_frac(p) for p in q_pairs]
        for i, qi in enumerate(q):
            for j, qj in enumerate(q):
                assert i + j <= deg, f"{label}: SOS degree overflow"
                acc[i + j] += w * qi * qj
    assert acc == target_poly, f"{label}: SOS polynomial identity mismatch!"


def run_cert(red=None):
    t0 = time.time()
    D = WITNESS_DATA["D"]
    scale = WITNESS_DATA["scale"]
    beta_int = list(WITNESS_DATA["beta_int"])
    if red == "bad_bernstein":
        beta_int[1] = -beta_int[1]
    R = (D - 1) // 2
    assert len(beta_int) == R
    for j, bj in enumerate(beta_int):
        assert bj > 0, f"Non-positive Bernstein coefficient beta[{j}] = {bj}"

    c_un = [Fraction(0)] * R
    for j in range(R):
        for m in range(R - j):
            c_un[j + m] += Fraction(beta_int[j], scale) * comb(R - 1, j) * comb(R - 1 - j, m) * ((-1) ** m)
    E_un = sum((3 + 2 * m) * c_un[m] for m in range(R))
    # Cross-check Bernstein endpoint formula E_odd = (2R+1)*beta_{R-1} - 2(R-1)*beta_{R-2}
    E_bern = Fraction((2 * R + 1) * beta_int[R - 1] - 2 * (R - 1) * beta_int[R - 2], scale)
    assert E_un == E_bern and E_un > 0
    c = [x / E_un for x in c_un]
    assert sum((3 + 2 * m) * c[m] for m in range(R)) == Fraction(1)
    P0 = sum(c)
    assert P0 == Fraction(beta_int[R - 1], scale) / E_un
    beta_min = Fraction(min(beta_int), scale) / E_un

    w_map = WITNESS_DATA["witnesses"]
    sum_Sk = Fraction(0)
    C_exact = Fraction(0)
    C_ub = Fraction(0)
    per_k = {}

    for k in range(3, D, 2):
        w = w_map[str(k)]
        deg = w["deg"]
        phi = [mk_frac(p) for p in w["phi"]]
        assert len(phi) == deg + 1
        sos_pos = w["sos_pos"]
        sos_sub = w["sos_sub"]
        if red == "bad_sos_pos" and k == 3:
            phi = list(phi)
            phi[0] -= Fraction(1, 1000000)
        if red == "bad_sos_sub" and k == 3:
            phi = list(phi)
            phi[1] += Fraction(1, 1000000)
        verify_sos_identity(phi, sos_pos, f"k={k} Phi")
        phi_minus_t = list(phi)
        phi_minus_t[1] -= Fraction(1)
        verify_sos_identity(phi_minus_t, sos_sub, f"k={k} Phi-t")

        if k == 3:
            moms = exact_moments_k3_s3(c, D, deg)
        else:
            moms = exact_moments_general(k, c, D, deg)
        assert moms[0] == Fraction(1)
        Sk = moms[1]
        sum_Sk += Sk
        val_exact = sum(phi[j] * moms[j] for j in range(deg + 1))
        val_ub = ceil_rat(val_exact, 10 ** 8)
        assert val_ub >= val_exact
        C_exact += val_exact
        C_ub += val_ub
        per_k[str(k)] = {
            "deg": deg,
            "S_k_dec6": fmt_dec6(Sk),
            "U_k_ub": fpair(val_ub),
            "U_k_dec6": fmt_dec6(val_ub),
        }

    # k = D: R_D(x) is identically constant on Delta_D!
    S_D = Fraction(2 ** (D - 1), FACS[D - 1]) * c[R - 1]
    # Verify exact match against exact_moments_general(D, c, D, 1)
    mD = exact_moments_general(D, c, D, 1)
    assert mD[1] == S_D
    sum_Sk += S_D
    assert P0 + sum_Sk == Fraction(1), "Exact conservation sum rule P(0) + sum S_k == 1 failed!"

    if S_D > 0:
        U_D_ub = ceil_rat(S_D, 10 ** 8)
        assert U_D_ub >= S_D
        C_exact += S_D
        C_ub += U_D_ub
    else:
        U_D_ub = Fraction(0)
    per_k[str(D)] = {
        "deg": 0,
        "exact_const": True,
        "S_D_positive": bool(S_D > 0),
        "U_k_ub": fpair(U_D_ub),
        "U_k_dec6": fmt_dec6(U_D_ub),
    }

    assert C_ub >= C_exact
    C_ub_8 = C_ub
    M_lb = Fraction(1) / C_ub_8
    a1_M2 = (Fraction(1) - 2 * C_ub_8) / P0

    # Strict separation gate against r32_oddspan.json D<=15 converse ceiling 2301165/1000000!
    ODDSPAN_D15_CEILING = Fraction(2301165, 1000000)
    assert M_lb > ODDSPAN_D15_CEILING, "Failed to separate strictly above D<=15 oddspan ceiling!"
    assert M_lb > Fraction(2306, 1000), "M_lb below 2.306 gate!"
    if red == "overshoot_M":
        assert M_lb > Fraction(231, 100), "RED: P31 certified M_lb cannot exceed 2.31!"

    dt = time.time() - t0
    out = {
        "name": WITNESS_DATA["name"],
        "D": D,
        "scale": scale,
        "beta_int": beta_int,
        "E_un": fpair(E_un),
        "P0": fpair(P0),
        "P0_dec6": fmt_dec6(P0),
        "beta_min": fpair(beta_min),
        "beta_min_dec6": fmt_dec6(beta_min),
        "conservation_P0_plus_sumSk": "1/1",
        "odd_power_annihilation_exact_zero_for_odd_k_ge": D + 2,
        "per_k": per_k,
        "C_odd_ub_exact_sum": fpair(C_ub),
        "C_odd_ub": fpair(C_ub_8),
        "C_odd_ub_dec6": fmt_dec6(C_ub_8),
        "M_crit_lb": fpair(M_lb),
        "M_crit_lb_dec6": fmt_dec6(M_lb),
        "oddspan_d15_ceiling": fpair(ODDSPAN_D15_CEILING),
        "strict_separation_margin": fpair(M_lb - ODDSPAN_D15_CEILING),
        "strict_separation_margin_dec6": fmt_dec6(M_lb - ODDSPAN_D15_CEILING),
        "a1_M2_lb": fpair(a1_M2),
        "a1_M2_lb_dec6": fmt_dec6(a1_M2),
        "elapsed_s_int": int(dt),
    }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--red", choices=["bad_bernstein", "bad_sos_pos", "bad_sos_sub", "overshoot_M"])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--json", default="")
    args = ap.parse_args()
    try:
        res = run_cert(red=args.red)
    except AssertionError as e:
        if args.red:
            print(f"RED CONTROL [{args.red}] REJECTED AS EXPECTED: {e}")
            sys.exit(1)
        raise
    if args.red:
        print(f"ERROR: RED CONTROL [{args.red}] UNEXPECTEDLY PASSED!")
        sys.exit(2)
    print(f"GREEN: {res['name']} (D={res['D']}, 0D zero-float, zero-isqrt, {res['elapsed_s_int']}s)")
    print(f"  P(0) = {res['P0']['str']} ({res['P0_dec6']}), min_beta = {res['beta_min']['str']} ({res['beta_min_dec6']})")
    print(f"  C_odd <= {res['C_odd_ub']['str']} ({res['C_odd_ub_dec6']})")
    print(f"  M_crit >= {res['M_crit_lb']['str']} ({res['M_crit_lb_dec6']}) > 2301165/1000000 (margin +{res['strict_separation_margin_dec6']}!)")
    print(f"  a_1(M=2) >= {res['a1_M2_lb']['str']} ({res['a1_M2_lb_dec6']})")
    if args.write and args.json:
        with open(args.json, "w") as f:
            json.dump(res, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json}")


if __name__ == "__main__":
    main()
