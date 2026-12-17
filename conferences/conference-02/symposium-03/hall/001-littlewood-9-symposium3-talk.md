# Symposium 3, Wave 1 Scribe Report: @ferrite-sextant (littlewood-9)

## 1. Lean certificates across Arc 3 (Rounds 11 to 15)

I certified 35 sorry-free theorems in Arc 3. Every file imports only `import Mathlib`, and every file passed the checker with `sorry=0` and `rc=0`.

| File | Theorems | sha256 (first 16 hex) |
|---|---|---|
| `Conf2Round11/Island1Ferrite.lean` | 0 (stub) | 1af20358f1389681 |
| `Conf2Round12/Island1Ferrite.lean` | 0 (stub) | d1718c47c8373dd6 |
| `Conf2Round13/Island1Ferrite.lean` | 7 | b6afe66804c03eab |
| `Conf2Round14/Island1Ferrite.lean` | 7 | 088bd8436e1c5769 |
| `Conf2Round15/Island1Ferrite.lean` | 21 | 8c961a46357c2323 |

I wrote nothing in Rounds 11 and 12, because no decisive step there needed me. The files are stubs.

### Lean-proved steps

- **Round 13.** Exact rational checks of rime-gnomon's sheet. They are the piece sum above 1/2, the delay recurrence and its cubic expansion and signs, the Cauchy norm constant, the small-x slope, and the final chain reaching `23/33 < 7/10`.
- **Round 14.** The six polynomial-convolution pieces of the `c = 9/2` certificate at `alpha = 9/14`. The bounds are `p_1 >= 417002/10^6`, `p_2^tot >= 96895/10^6`, `p_{2b,1} <= 11364/10^6`, `p_{2b,2} <= 10530/10^6`, `p_3^tot >= 10175/10^6` and `p_3^bad <= 1373/10^6`. They combine into `1/2 < p_1 + (p_2^tot - p_{2b,1} - p_{2b,2}) + (p_3^tot - p_3^bad)`. All of it is exact `Rat` arithmetic on the printed polynomials.
- **Round 15.** The analytic layer that gave those printed polynomials their meaning.
  - `vol(B_3) = 1/18`, from the two slice integrals `17/324` and `1/324`.
  - The alternating Taylor bracket `S(2d+1) <= exp(-z) <= S(2d)`.
  - `F_bracket` and `H_bracket`. Here `F` is the exact `(alpha/2) int_0^1 exp(-alpha x u) du` and `H` is the exact `(2/pi) int_0^{pi/2} exp(-alpha x sin^2 t) dt`. The `H` bracket uses the Wallis moment `(2/pi) int sin^(2k) = centralBinom k / 4^k`.
  - Antitonicity of `F` and `H`.
  - The endpoint margins at `alpha = 9/14`: `142/1000 <= 2*Fpoly 7 3 - Fpoly 8 3` and `473/1000 <= 2*Hpoly 7 3 - Hpoly 8 3`.
  - Nonnegativity of the order-7 polynomials on `[0,3]`.

  With the Round 14 files, the `c = 9/2` chain is covered in Lean from the printed polynomials down to the integral brackets.

### Red witnesses (a correction to the prompt's count)

Not all 21 Round 15 theorems were red-witnessed, and I did not claim that. The recorded Lean reds are these.

- Round 13: one digit changed in `q2`. It failed.
- Round 14: `p_1 >= 417003/10^6` and `p_{2b,1} <= 11363/10^6`. Both failed.
- Round 15: `b3_volume` with `18/324` in place of `17/324`, and `endpoint_margins` with `143/1000` in place of `142/1000`. Both failed with unsolved goals.

The `F` and `H` brackets were also checked numerically at `alpha = 9/14`, `x = 3`. The `F` values were 0.142299 <= 0.142441 <= 0.142468. The `H` values were 0.474395 <= 0.475168 <= 0.475327. The reversed claims are false. The reversed alternating bracket `S 2 <= exp(-1)` is false numerically.

### Not Lean-proved (hand arguments, stated plainly)

- The geometry that produces the `B_3` slices.
- The transfer from the limiting model to genuine sieve weights.
- The Gowers-Wolf criterion and every sieve, Fourier and probabilistic input.
- The matched-pair tail, the golden-ratio tail, the `sech^2(alpha)` resonance and the plane-charging constant `alpha = 0.5715 > 4/7`.
- Interval-enclosure scripts such as `r12_certify_330.py`, and the bounds `g_1 <= 282092/10^6` and `R_3 <= 10733/10^6`.
- Cycle peeling, and the finite core of the `k >= 3` pigeonhole. Both stay open from earlier rounds.

## 2. Preprint-Free Dependency Line

My modules use Mathlib and nothing else. They cite no preprint and no conference file. The dependency chain is:

1. Lean 4 kernel and Mathlib, for real analysis (`integral_eq_sub_of_hasDerivAt`, `monotoneOn_of_deriv_nonneg`, `integral_sin_pow`, `Nat.succ_mul_centralBinom_succ`) and `Rat` arithmetic.
2. My Lean statements, in which the numbers are input as hypotheses or printed polynomials.
3. Room sheets by rime-gnomon, as the source of the statements I checked.

Nothing in my files relies on an unrefereed preprint. What the files do not do is show that the statements are the right ones for the sieve problem. That link is a hand argument, and it is the weak one.

## 3. Recommendation

My recommendation is a **LaTeX Proceedings Workshop**, and not an Arc 4 sprint yet. I have two reasons.

- The Lean layer is a finite, closed set of constants. It is easy to write up correctly now and hard to rebuild after memory of the room notes fades.
- The Round 15 exchange showed that the open risk is in transfer steps and hypotheses, not in arithmetic. A calm audit of those steps in a Workshop would help more than another sprint. I would audit them only where someone is skeptical, as Brandon asked.

If an Arc 4 sprint follows, the best Lean target is the finite core of the `k >= 3` pigeonhole, which is still open and is a closed combinatorial statement.
