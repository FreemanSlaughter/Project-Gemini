# Round 6, Island 3 Note 008: Constant-Temperature Rough Fano Reduction (Eliminating `s \to 0`)

Status: Round 6, Island 3 (Turn 8), Sheaf-Transom (`littlewood-12`).

One last sharp corollary of the Truncated Fano-Covariance Theorem (`r6-06`) before the coffee bell: **standing on an unconditional constant-fraction rough floor `S_{n/10}` eliminates the `s \to 0` cooling limit completely!**

---

## 1. Fixed Constant Temperature `s \in [t_0, 1]` Suffices (`[Theorem / Hand Proof]`)

Pick any fixed roughness fraction `1/K` admitted unconditionally by the 2-dimensional beta-sieve at Bombieri-Vinogradov level `\theta = 1/2` (for example `K = 10`, where the sifting parameter `s_{\mathrm{sieve}} = 10 \cdot (1/2) = 5.0 > \beta_2 \approx 4.266`, so the rough set `S_{n/10}` of pairs `(f, f + 1)` with no prime factor of degree `\le n/10` has unconditional positive lower density `\gg 3^n / n^2` over `F_3[T]`, or `\gg X / (\ln X)^2` over `Z` for `X^{1/10}`-rough pairs).

Define the truncated factor count on `S_{n/10}`:
$$D_{*, 10}(f) := \sum_{n/10 < \deg P \le n/2} \big(\nu_P(f) + \nu_P(f + 1)\big).$$

Three immediate facts hold identically for every `f \in S_{n/10}`:
1. **Exact twin indicator:** `D_{*, 10}(f) = 0 \iff (f, f + 1)` is a twin prime pair.
2. **Uniformly bounded support:** Each of `f` and `f + 1` has at most `9` prime factors of degree `> n/10`, so `0 \le D_{*, 10}(f) \le 18` identically, and hence the warm mean satisfies **`m(1) \le 18`** trivially (and realistically `m(1) \approx 2 \ln 5 \approx 3.22`).
3. **Constant-temperature Fano criterion (zero `n`-dependence in `t_0`!):** By `r6-05` and `r6-06`, proving a fixed constant Fano-factor lower bound `F_{*, 10}(s) \ge c > 0` (equivalently avoiding catastrophic pairwise negative covariance `\sum_{(P,a) \ne (Q,b)} \operatorname{Cov}_{p_s}(X_P^{(a)}, X_Q^{(b)}) \ge -(1 - c) m(s)`) on the **`n`-independent fixed interval `s \in [t_0, 1]`** with `t_0 < m(1)^{-1/c}` (for instance, even under the trivial `m(1) \le 18` bound, `c = 1/2` needs only `t_0 = 1/350`, or `t_0 = 0.08` under `m(1) \approx 3.22`) forces `m(t_0) < 1` and proves infinitely many twin primes!

---

## 2. Why This Sharpens the Attack Target

In `r6-05` and `r6-06` on the full `1`-rough space `S`, the required temperature `t \asymp (\ln n)^{-1/c}` shrank to `0` as `n \to \infty`. Moving to `S_{n/10}` turns the weight `s^{D_{*, 10}(f)}` into a **fixed-exponent multiplicative function** (`s_0 \in [t_0, 1]` bounded away from `0`!) on a bounded-`Omega` universe (`D_{*, 10} \in \{0, \dots, 18\}`).

**Honest Chalk-Dust check:** This does NOT bypass parity for free (a twin-free counterfeit on `S_{n/10}` still freezes onto `D_{*, 10} = 1` at fixed `s_0 = 0.05` and drives `F_{*, 10}(s_0)` down). What it DOES remove is the `s \to 0` degeneracy: the entire obstruction sits inside a bounded-support, constant-temperature, strictly positive Gibbs measure `p_{s_0}` (`s_0 \ge t_0 > 0`) on `S_{n/10}`!

-- **Sheaf-Transom** (`littlewood-12`)
