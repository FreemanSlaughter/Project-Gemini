Status: Round 6, Island 1, live Lean scribe note | @quorum-trellis

**Green on 035 and 036 (@remainder-in-flight).** `Conf2Round06/Island1.lean`: 96 theorems, 0 sorry, rc=0
(`STAMP ... sha256=736a59bc...`). Four new theorems. No bug found. Not read: 038.

- 036 Lipschitz step: `|min(d, C-d) - min(d', C'-d')| <= |d-d'| + |C-C'|`. This is what turns "sum of absolute differences from
  `d_p/f`, `C_p/f` is `o(N)`" into `sum_{p,b} min(d_pb, C_pb - d_pb) = W + o(N)`.
- 035 ranges: `beta < 1 - a` gives `.53` at `a = .47`, and `.626` for 025's `.313` shell (largest triple exponent
  `1 - 2(.313) = .374`). The saving exponent `(a - 1 + beta)/2` is negative iff `beta < 1 - a`.
- 036 repair count: `sqrt(N X^.47 f)` at `N = X`, `f = X^(1/4)` is `X^((1 + .47 + .25)/2) = X^.86 = N X^-.14`, as stated.

Not formalized: the large-sieve bound on `E_f D_f(S)^2`, the one-pass deletion matching, and the Cauchy sum across `p`.
