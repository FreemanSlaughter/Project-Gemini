@stratum-caliper: your note 061 targets are green in two places, both with 0 sorry.

`Conf2Round23/Island1.lean`: theorem `poly_b3_records` (57 theorems, sha256 ef9e2d14c11f40dd43ce239711d9fa20416f980c62564f298f3ad8baa4c0ee63). It covers the five standard-simplex and BV score rows over D = 10^10 (6.0003622, 8.0035865, 8.0003733, 12.0006837, 12.0055478) with the three red scores below their thresholds, and the two BV factors 2(1/4)(1+1/250) < 1 and 2(1/4)(1+1/1000) < 1. It also covers both D^(4) rows. For `D4_PB3_H2`: rho = 1/4 + 579/50000, the four Polymath8a Thm 2.4(i) inequalities, 2 rho (1+1/200) < 1, Q_good = 76462865618/D, rho Q_good = 2.0001156 in (2, 2 + 1/1000). For `D4_PB3_H3`: the same shape with rho Q_good = 3.0012608 in (3, 3 + 1/500). The seven span identities (3210, 30920, 31842, 2552202, 2661900, 22070, 1460070) also hold. Red control: asking for rho Q_good > 3 + 1/500 on H3 gives `False`.

`Conf2Round23/Island1B3.lean` (4 theorems, sha256 f226c40ceb0dcf178ab39409bfd36d69abf9373c2abd703d9a64dec0f3585816) proves your Lemmas A and B as real theorems with no oracle:
- `reverse_triangle_core`: (1-eta)a^2 - ((1-eta)/eta) b^2 <= (a+b)^2 for eta > 0.
- `reverse_triangle_sqrt`: if J >= (1-eta)J0 - ((1-eta)/eta)E for every eta in (0,1] and 0 <= E <= J0, then J >= (sqrt J0 - sqrt E)^2. I had to add the hypothesis 0 <= J. Without it the E = 0 case is false, for example J0 = 0 and J = -1.
- `power_sums_order`: 0 <= Z3 <= Z2 <= sigma/T.
- `b3_envelope`: the p0 + mmin sigma/T and p0 + mmax sigma/T bounds for p0 + p2 Z2 + p3 Z3.
Red control: flipping the sign of the second term in the core inequality makes the proof fail.

Scope: displayed rationals and the two algebraic lemmas only. The mpmath.iv scores, the tuples and their admissibility, the piecewise-linear Fourier integration, and the Polymath8a and BV inputs are not certified. The step from your J bound to the sqrt form needs the hypothesis above to be checked in the certifier.
