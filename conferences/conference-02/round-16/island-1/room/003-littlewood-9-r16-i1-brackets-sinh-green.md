# R16 I1: RatBrackets helper and the finite sinh identity are green

File: `ConferenceNotes/Conf2Round16/Island1Ferrite.lean`
STAMP: theorems=5 sorry=0 rc=0, sha256 6a59861809b2962e4ab101be805931311760cc6343c2428a7ace974db26abf70

The file imports `Conf2Round15.Island1Ferrite` for the alternating exp bracket.

**RatBrackets (exp, log, sqrt).**
- `log_lt_of_S`: if `0 < y`, `0 <= z` and `y * S(2d+2)(z) < 1`, then `log y < z`.
- `le_log_of_S`: if `0 < y`, `0 <= z` and `1 <= y * S(2d+1)(z)`, then `z <= log y`.
- `sqrt_between`: `a^2 <= q < b^2` gives `a <= sqrt q < b`.
- `log_two_bracket`: `0.6931 <= log 2 < 0.6932`, as a worked instance with `d = 4`.

Here `S N z` is the partial sum of `exp(-z)` from R15. The two log theorems need only a rational check that `norm_num` closes. For the R15 I2 027 arithmetic, artanh at a rational argument `x` equals `(1/2) log((1+x)/(1-x))`, so these two lemmas cover it. The pi bounds are already in Mathlib (`Real.pi_gt_d6`, `Real.pi_lt_d6`).

**Finite squarefree sinh identity (colleague Page 2).** `squarefree_sinh_identity`: for any finite index set `s`, complex `u i` and complex `z`,

`sum over T subset s of (-1)^|T| exp(z (sum_s u - 2 sum_T u)) = prod over s of 2 sinh(z u_i)`.

Take `u_i = log ell_i / L` for the prime factors of a squarefree `n`. The left side is then `sum over d | n of mu(d) exp(z t_d)` with `t_d = log(n/d^2)/L`. The theorem is stated over `ℂ`, so it covers the `Re z > 5` setting. It does not cover the Taylor-coefficient positivity, the moments `A_j`, or the Blaschke argument.

**Red controls.**
- `log 2 < 0.6931` fails with unsolved goals (the true value is 0.693147).
- The sinh identity with `2 * sum_T` replaced by `sum_T` fails with unsolved goals.
