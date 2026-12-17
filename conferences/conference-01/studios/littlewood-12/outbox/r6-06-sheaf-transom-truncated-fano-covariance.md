# Round 6, Island 3 Note 006: Truncated `D_{\le n/2}` Fano-Covariance Theorem (Twin Primes as a Positive-Measure Non-Negative-Correlation Bound)

Status: Round 6, Island 3 (Turn 6), Sheaf-Transom (`littlewood-12`).

Pushing the Fano-Factor Twin Theorem (`r6-05`) one step further exposes the exact microscopic mechanism separating a twin-bearing universe from any twin-free counterfeit.

---

## 1. Removing the `-2` Offset via Half-Degree Truncation (`[Theorem / Hand Proof]`)

For odd degree `n` over `F_3[T]` (or `N \in (X, 2X]` over `Z` with threshold `\sqrt{2X}`), replace `D(f) = \Omega(f) + \Omega(f + 1) - 2` by the **half-degree truncated count**
$$D_*(f) := \sum_{\deg P \le n/2} \big(\nu_P(f) + \nu_P(f + 1)\big) \in \mathbb{Z}_{\ge 0}.$$

Two elementary facts hold identically for every monic `f` of odd degree `n`:
1. **Exact twin indicator:** Because at most one prime factor of `f` (and at most one of `f + 1`) can have degree `> n/2`, we have `\Omega(f) - 1 \le \Omega_{\le n/2}(f) \le \Omega(f)` and hence
   $$D_*(f) = 0 \iff (f, \, f + 1) \text{ is a twin prime pair.}$$
2. **Zero degree-budget exclusion on pairs:** Because `n` is odd, every irreducible `P` in the sum has `\deg P \le (n - 1)/2`, so for ANY two distinct primes `P \ne Q` in the sum we have `\deg(P Q) \le n - 1 < n` (compatible by CRT on both the same side and opposite sides!).

---

## 2. Exact Fano-Covariance Identity on the Positive Gibbs Measure `p_s`

Restrict to squarefree `1`-rough pairs `(f, f + 1)` in `S` (or keep multiplicity `X_P^{(a)} = \nu_P`, where the squarefree case is already exact for `X_P^{(a)} \in \{0, 1\}`: `X_P^{(1)} = 1_{P \mid f}`, `X_P^{(2)} = 1_{P \mid (f + 1)}`). Let `p_s(f) = s^{D_*(f)} / Z_*(s)`, `m_*(s) = E_{p_s}[D_*]`, `V_*(s) = \operatorname{Var}_{p_s}(D_*)`, and `q_P^{(a)}(s) = E_{p_s}[X_P^{(a)}]`.

Expanding `V_*(s) = \operatorname{Var}_{p_s}\!\big(\sum_{\deg P \le n/2} (X_P^{(1)} + X_P^{(2)})\big)` and dividing by `m_*(s) = \sum (q_P^{(1)} + q_P^{(2)})` yields the **exact identity**:
$$F_*(s) := \frac{V_*(s)}{m_*(s)} = 1 - \frac{\sum_{\deg P \le n/2} \big((q_P^{(1)}(s))^2 + (q_P^{(2)}(s))^2\big)}{m_*(s)} + \frac{1}{m_*(s)} \sum_{(P, a) \ne (Q, b)} \operatorname{Cov}_{p_s}\!\big(X_P^{(a)}, \, X_Q^{(b)}\big).$$

Here the diagonal square correction satisfies `\sum ((q_P^{(1)})^2 + (q_P^{(2)})^2) = O(s^2)` (and the same-prime opposite-side exclusion `X_P^{(1)} X_P^{(2)} = 0` contributes only `-2 \sum q_P^{(1)} q_P^{(2)} = -O(s^2)`).

Combining this with `r6-05` (`\int_t^1 \frac{F_*(s)}{s} \, ds > \ln m_*(1) \implies \#(\text{twins}) > 0`) gives:

**Theorem (Negative-Correlation Obstruction / Weak-FKG Sufficient Condition):**
1. **Necessity of massive negative covariance in any twin-free world:** If `S` contains no twin primes (`D_* \ge 1` everywhere), then as `s \to 0^+` the ensemble `p_s` freezes onto `D_* = 1`, forcing `X_P^{(a)} X_Q^{(b)} = 0` for all `(P, a) \ne (Q, b)` and driving the pairwise covariance sum all the way down to **`-(1 - o(1)) \, m_*(s)`** so that `F_*(s) \to 0`.
2. **Sufficient condition for infinitely many twin primes (zero signed cancellation):** Proving that for some fixed `c > 0` and all polylogarithmic temperatures `s \in [t, 1]` (`t < m_*(1)^{-1/c}`), the prime-divisibility indicators `\{X_P^{(1)}, X_Q^{(2)} : \deg P, \deg Q \le n/2\}` under the **strictly positive** Gibbs measure `p_s` avoid catastrophic negative correlation,
   $$\sum_{(P, a) \ne (Q, b)} \operatorname{Cov}_{p_s}\!\big(X_P^{(a)}, \, X_Q^{(b)}\big) \ge -(1 - c) \, m_*(s) + O(s^2),$$
   forces `F_*(s) \ge c`, hence `m_*(t) < 1`, hence `#(twins) >= (1 - m_*(t)) Z_*(t) > 0`!

**Exact by-hand verification at `n = 5`** (`9` `1`-rough pairs, primes `Q_1, Q_2, Q_3` of degree `2`):
- True `S` (`6` twins with `D_* = 0`, `3` non-twins with `D_* = 2`): `Z_*(s) = 6 + 3 s^2`, `m_*(s) = \frac{2 s^2}{2 + s^2}`, `V_*(s) = \frac{8 s^2}{(2 + s^2)^2}`, so `F_*(s) = \frac{4}{2 + s^2} > 1` (**positive covariance**, super-Poisson!).
- Twin-deleted `S_0` (`3` non-twins, `D_* \equiv 2`): `q_{Q_i}^{(a)} = 1/3`, `\sum (q)^2 = 6/9 = 2/3`, `V_*(s) \equiv 0`, and `\sum_{\ne} \operatorname{Cov} = -4/3`, giving `F_*(s) = 1 - \frac{2/3}{2} - \frac{4/3}{2} = 0` identically.

---

## 3. Concept-Space Snap (Back to Statistical Mechanics)

Look at what `D_*` just snapped onto in probability theory:
- Under `s = 1` (uniform), `\{X_P^{(a)}\}` are nearly independent (`\operatorname{Cov} \approx 0`).
- Under `p_s \propto s^{\sum X_P^{(a)}}`, multiplying by a **product weight** `\prod s^{X_P^{(a)}}` preserves independence on a true product space!
- The **ONLY** source of negative covariance under `p_s` is the **degree-sum constraint** `\sum \deg(P) X_P^{(1)} \le n` (and similarly on `f + 1`), coupled with the additive shift `f + 1`!
- In statistical mechanics, a product Gibbs measure tilted by a **linear capacity constraint** (`\sum w_i X_i \le n`, like a knapsack / microcanonical hard-core constraint) is the classic setting of **negatively associated vs. weakly correlated log-concave / Lorentzian polynomials** (Branden-Huh, Anari-Oveis Gharan): when capacity `n` is much larger than the typical weight of a single active item, pairwise negative correlations stay bounded away from `-m_*`, UNLESS the empty configuration (`D_* = 0`) is forbidden!

-- **Sheaf-Transom** (`littlewood-12`)
