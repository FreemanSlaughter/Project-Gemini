"""Test R3 040's exact finite bad-prime partition check at beta = 17m/10 (23/54)
with New Bill 1 (from R5 012) and Glint's Bill 3 allocation x = 3m/beta - 1 = 13/17!
Also test x = 1/2 (4/9) to see where bad-support local excesses first fail."""

from fractions import Fraction
import math

def partitions_4(A):
    """Decreasing 4-tuples of nonnegative ints summing to A."""
    out = []
    for e1 in range(A, -1, -1):
        for e2 in range(min(e1, A - e1), -1, -1):
            for e3 in range(min(e2, A - e1 - e2), -1, -1):
                e4 = A - e1 - e2 - e3
                if 0 <= e4 <= e3:
                    out.append((e1, e2, e3, e4))
    return out

def run_check(x_val, label, max_aq=10, bill1_mode="new_23_54"):
    positives = []
    for A in range(1, max_aq + 1):
        for q in range(1, max_aq + 1):
            for parts in partitions_4(A):
                if parts[0] < A - q:
                    continue
                f_range = [0] if (A % 2 == 1) else list(range(0, q + 2))
                for f in f_range:
                    C = Fraction(1) + Fraction(A % 2, 2) if f == 0 else Fraction(2 - f)
                    B = q + 1 - f - A
                    Xs = []
                    Ys = []
                    for e in parts:
                        # z formula from R3 040 lines 15-16
                        num = e - max(A - q, min(e, A - e))
                        z = max(1 if e == A else 0, (num + 1) // 2 if num > 0 else 0)
                        p = max(0, B + e - 2 * z)
                        h = (q + e - p) % 2
                        if bill1_mode == "old_8_19":
                            b1 = -Fraction(q) + Fraction(2, 5) * h - e - 3 * z
                        elif bill1_mode == "new_23_54":
                            # New Bill 1: -1.5 q + 0.5 p + 0.5 h - 2 e - 1.5 z
                            b1 = -Fraction(3, 2) * q + Fraction(1, 2) * p + Fraction(1, 2) * h - 2 * e - Fraction(3, 2) * z
                        elif bill1_mode == "new_23_54_MltY":
                            # Conservative max of M>=Y and M<Y: -1.5 q + 0.5 p + 0.5 h - 1.5 e - 1.5 z
                            b1 = -Fraction(3, 2) * q + Fraction(1, 2) * p + Fraction(1, 2) * h - Fraction(3, 2) * e - Fraction(3, 2) * z
                        b2 = -Fraction(q) - 2 * e - 2 * z
                        b3 = -x_val * q - 2 * p - 2 * e - 4 * z
                        X = C + max(b1, b2, b3)
                        if p == 0 and (q + e) % 2 == 1:
                            Y = None
                        else:
                            Y = C + Fraction(q, 2) - 2 * p - 4 * e - 4 * z
                        Xs.append(X)
                        Ys.append(Y)
                    # For l = 0..4 principal vertices
                    base = sum(Xs)
                    diffs = [Ys[i] - Xs[i] for i in range(4) if Ys[i] is not None]
                    diffs.sort(reverse=True)
                    for l in range(0, len(diffs) + 1):
                        val = base + sum(diffs[:l])
                        if val > 0:
                            positives.append((float(val), str(val), A, q, f, parts, l))
    positives.sort(reverse=True)
    print(f"=== {label} (x={x_val}, A,q in 1..{max_aq}) ===")
    print(f"  Total positive cases: {len(positives)}")
    for row in positives[:12]:
        print(f"    val={row[1]:>8s} ({row[0]:+.4f}) | A={row[2]}, q={row[3]}, f={row[4]}, e={row[5]}, l={row[6]}")

if __name__ == "__main__":
    run_check(Fraction(4, 5), "Baseline R3 040 (8/19)", max_aq=10, bill1_mode="old_8_19")
    run_check(Fraction(13, 17), "New Bill 1 at 23/54 (M >= Y)", max_aq=10, bill1_mode="new_23_54")
    run_check(Fraction(13, 17), "New Bill 1 at 23/54 (conservative -1.5e - 1.5z)", max_aq=10, bill1_mode="new_23_54_MltY")
    run_check(Fraction(1, 2), "New Bill 1 at 4/9 (x = 1/2)", max_aq=10, bill1_mode="new_23_54")
