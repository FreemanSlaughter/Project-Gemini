"""Check the three ring identities behind the Delta bucket lemma over Z.

Each identity is the claim that goal_lhs - goal_rhs equals a stated linear
combination of hypothesis differences, as a polynomial identity in
Z[T, a, d0, d1, d2, e0, e1, e2, U]. A deliberately wrong combination is
tested first and must fail.
"""
import sys
from sympy import symbols, expand

T, a, d0, d1, d2, e0, e1, e2, U = symbols("T a d0 d1 d2 e0 e1 e2 U")
Delta = d0 * d2 - d1 ** 2
M = d0 * d1 - T * d2 ** 2

h2 = d0 * e2 + d1 * e1 + d2 * e0              # = 0
h1 = d0 * e1 + d1 * e0 + T * d2 * e2 - a * U ** 2   # = 0
hB = Delta * e1 - M * e2 - a * d2 * U ** 2    # = 0


def zero(expr):
    return expand(expr) == 0


ok = True

# red witness: wrong sign must fail
wrong = zero(hB - (d2 * h1 + d1 * h2))
print("red witness (wrong sign rejected):", not wrong)
ok &= not wrong

# forward: hB = d2 * h1 - d1 * h2
f = zero(hB - (d2 * h1 - d1 * h2))
print("forward  hB = d2*h1 - d1*h2:", f)
ok &= f

# e0 divisibility (Lantern 016 step 2):
# Delta (d0 e2 + d1 e1) - d2 (d0^2 e2 + a d1 U^2 - T d1 d2 e2) = d1 * hB
g = zero(Delta * (d0 * e2 + d1 * e1)
         - d2 * (d0 ** 2 * e2 + a * d1 * U ** 2 - T * d1 * d2 * e2)
         - d1 * hB)
print("e0 step  Delta*(d0 e2 + d1 e1) = d2*(...) + d1*hB:", g)
ok &= g

# variant with (d1, d2) = 1:
# d1 (d0 e2 + d1 e1) = d2 (d0 e1 + T d2 e2 - a U^2) - hB
v = zero(d1 * (d0 * e2 + d1 * e1)
         - d2 * (d0 * e1 + T * d2 * e2 - a * U ** 2) + hB)
print("variant  d1*(d0 e2 + d1 e1) = d2*(...) - hB:", v)
ok &= v

# converse: d2 * h1 = hB + d1 * h2
c = zero(d2 * h1 - (hB + d1 * h2))
print("converse d2*h1 = hB + d1*h2:", c)
ok &= c

sys.exit(0 if ok else 1)
