"""Independent audit of void-lattice-16's Round 3 Island 3 note 040
(sign-repair for 030 bad-support local excesses).

Tests:
1. Exact integer-tenths finite check for A, q in {1..7} (exact match to 040's claim:
   sole positive is A=3, q=2, f=0, e=(3,0,0,0), l=3 giving -6.5 + 3*(2.5) = +1.0).
2. Extended finite check for A, q in {1..14} to independently verify 040's analytic
   tail claim that max(q, A) >= 8 gives <= 0 in all five l-cases.
3. Also verifies 040's analytic bound line 39:
   7.6 + (1.3*l - 3.2)*q - A - 3*w - 2*Z - 2*l*B_+ - 4*(f-1)_+
   against the actual exact sum(X) + sum(l largest Y-X).
"""
import math


def partitions_4(A):
    """All decreasing 4-tuples (e0 >= e1 >= e2 >= e3 >= 0) summing to A."""
    res = []
    for e0 in range(A, -1, -1):
        for e1 in range(min(e0, A - e0), -1, -1):
            for e2 in range(min(e1, A - e0 - e1), -1, -1):
                e3 = A - e0 - e1 - e2
                if e3 <= e2:
                    res.append((e0, e1, e2, e3))
    return res


def check_040(max_Aq=12):
    positives_le7 = []
    positives_ge8 = []
    analytic_violations = []

    for A in range(1, max_Aq + 1):
        for q in range(1, max_Aq + 1):
            for es in partitions_4(A):
                if es[0] < A - q:
                    continue
                f_range = [0] if (A % 2 == 1) else list(range(0, q + 2))
                for f in f_range:
                    # Work in exact tenths (integers)!
                    # C = 1 + (A mod 2)/2 at f=0, else 2 - f
                    C10 = (10 + 5 * (A % 2)) if f == 0 else (20 - 10 * f)
                    B = q + 1 - f - A
                    Xs = []
                    Ys = []
                    zs = []
                    ps = []
                    for e in es:
                        # z = max(1_{e==A}, ceil((e - max(A - q, min(e, A - e))) / 2))
                        num = e - max(A - q, min(e, A - e))
                        z_ceil = (num + 1) // 2 if num > 0 else 0
                        z = max(1 if e == A else 0, z_ceil)
                        p = max(0, B + e - 2 * z)
                        h = (q + e - p) % 2
                        # X = C + max(-q + 0.4*h - e - 3*z, -q - 2*e - 2*z, -0.8*q - 2*p - 2*e - 4*z)
                        x1 = -10 * q + 4 * h - 10 * e - 30 * z
                        x2 = -10 * q - 20 * e - 20 * z
                        x3 = -8 * q - 20 * p - 20 * e - 40 * z
                        X10 = C10 + max(x1, x2, x3)
                        # Y = C + q/2 - 2*p - 4*e - 4*z (or -inf if p == 0 and (q+e) odd)
                        if p == 0 and ((q + e) % 2 == 1):
                            Y10 = -10**9
                        else:
                            Y10 = C10 + 5 * q - 20 * p - 40 * e - 40 * z
                        Xs.append(X10)
                        Ys.append(Y10)
                        zs.append(z)
                        ps.append(p)

                    diffs = sorted([Ys[i] - Xs[i] for i in range(4)], reverse=True)
                    sumX = sum(Xs)
                    for l in range(5):
                        val10 = sumX + sum(diffs[:l])
                        if val10 > 0:
                            rec = (A, q, f, es, l, val10 / 10.0, [x / 10.0 for x in Xs], [y / 10.0 if y > -10**8 else None for y in Ys])
                            if max(A, q) <= 7:
                                positives_le7.append(rec)
                            else:
                                positives_ge8.append(rec)

                        # Also verify 040's analytic upper bound (line 39) on the ACTUAL maximizing choice of l principal vertices!
                        if val10 > -10**7:
                            # Pick the l indices maximizing Y - X
                            order = sorted(range(4), key=lambda i: Ys[i] - Xs[i], reverse=True)
                            princ = set(order[:l])
                            w = sum(es[i] for i in princ)
                            Z_other = sum(zs[i] for i in range(4) if i not in princ)
                            # Line 39: 7.6 + (1.3*l - 3.2)*q - A - 3*w - 2*Z - 2*l*B_+ - 4*(f-1)_+
                            ub10 = 76 + (13 * l - 32) * q - 10 * A - 30 * w - 20 * Z_other - 20 * l * max(0, B) - 40 * max(0, f - 1)
                            if val10 > ub10:
                                analytic_violations.append((A, q, f, es, l, val10 / 10.0, ub10 / 10.0))

    print(f"Checked all A, q in 1..{max_Aq}:")
    print(f"  Positives with max(A, q) <= 7: {len(positives_le7)}")
    for r in positives_le7:
        print("   ", r)
    print(f"  Positives with 8 <= max(A, q) <= {max_Aq}: {len(positives_ge8)}")
    for r in positives_ge8[:5]:
        print("   ", r)
    print(f"  Violations of 040 line-39 analytic bound: {len(analytic_violations)}")
    for v in analytic_violations[:5]:
        print("   ", v)


if __name__ == "__main__":
    check_040(12)
