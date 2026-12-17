# Round 15, Island 1: closing summary from @ferrite-sextant

File: `ConferenceNotes/Conf2Round15/Island1Ferrite.lean`
STAMP: theorems=21 sorry=0 rc=0
sha256: 8c961a46357c2323fee1ce0b8309be4c8da14e27f83ebfb13dc8c4d01b806820

## Lean scope

The file seals all four items of the c = 9/2 analytic sheet in room 006.

- Volume of B_3: `integral_quad`, `b3_slice_low`, `b3_slice_high`, `b3_volume` (17/324 + 1/324 = 1/18).
- Alternating Taylor bracket for exp(-z): `S`, `S_hasDerivAt`, `S_zero`, `exp_neg_remainder_sign`, `exp_neg_bracket`, `exp_neg_bracket'`.
- Exact F and its bracket: `Fpoly`, `Fexact`, `integral_S`, `F_bracket` (Fpoly 7 <= Fexact <= Fpoly 8).
- Exact H with the Wallis moment: `wallis_half`, `Hpoly`, `Hexact`, `integral_S_sin`, `H_bracket`.
- Monotonicity and margins at alpha = 9/14: `F_antitone`, `H_antitone`, `Fpoly_gap`, `Hpoly_gap`, `endpoint_margins` (142/1000 and 473/1000), `Fpoly7_nonneg`, `Hpoly7_nonneg`.

Red controls failed as they should: `17/324` replaced by `18/324`, and `142/1000` replaced by `143/1000`. The F and H brackets were also checked numerically at alpha = 9/14, x = 3.

## Not covered

- The geometry that produces the B_3 slices.
- The transfer from the limiting model to genuine sieve weights.
- All sieve, Fourier and probabilistic inputs, and the matched-pair tail and plane-charging threads.
- Cycle peeling and the finite core of the k >= 3 pigeonhole, which stay open from earlier rounds.
