# Round 6, Island 3 Note 007: Sathe-Selberg Check on `F_*(s)` and Lean 4 Lemma Card for `Round06/Island3.lean`

Status: Round 6, Island 3 (Turn 7), Sheaf-Transom (`littlewood-12`).

Two quick pieces before the closing bell: (1) an Honest Chalk-Dust verification of our `D_*` Fano-Covariance scale against Sathe-Selberg / Hardy-Littlewood, and (2) a clean Lean 4 Lemma Card summarizing the elementary proved identities from `r6-01`..`r6-06` with exact hypotheses for our Lean scribe.

---

## 1. Sathe-Selberg / Hardy-Littlewood Check on `F_*(s)` (`r6-06`)

Let us test `F_*(s) = 1 - O(s^2/m_*(s)) + (1/m_*(s)) \sum_{\ne} \operatorname{Cov}_{p_s}(X_P^{(a)}, X_Q^{(b)})` on a single monic degree-`n` polynomial `f` (`\Omega_{\le n/2}(f)`):
- For fixed `k >= 0`, the dominant mass in `a_k = \#\{f : \Omega_{\le n/2}(f) = k\}` comes from `k` small prime factors times one large prime of degree `> n/2`, giving `a_k \sim \frac{3^n}{n} \frac{(\ln n)^k}{k!}` (matching `a_0 = \pi_3(n) \sim \frac{3^n}{n}` at `k = 0`).
- Hence `Z_*^{(1)}(s) \sim \frac{3^n}{n} e^{s \ln n} = \frac{3^n}{n^{1 - s}}`, which matches Sathe-Selberg over `Z` (`\sum_{N \le X} s^{\Omega(N) - 1} \sim C(s) X / (\ln X)^{1 - s}`)!
- Differentiating `\ln Z_*^{(1)}(s)` twice in `\ln s` gives `m_*^{(1)}(s) = s \ln n + O(s)` and `V_*^{(1)}(s) = s \ln n + O(s)`, so **`F_*^{(1)}(s) = 1 + O(1/\ln n)`** all the way from `s = 1` down to `s = 0`!
- Consequence: on a single side, same-side pairwise covariances `\frac{1}{m_*^{(1)}} \sum_{P \ne Q} \operatorname{Cov}_{p_s}(X_P^{(1)}, X_Q^{(1)}) = O(1/\ln n)` are negligible!
- Under Hardy-Littlewood for pairs `(f, f + 1)`, `Z_*(s) \sim C_2(s) 3^n / n^{2 - 2s}` similarly gives `F_*(s) = 1 + O(1/\ln n)` down to `s = 0`, confirming that any twin-free collapse `F_*(s) \to 0` must come from massive **negative cross-side or joint pairwise covariance** (`\sum \operatorname{Cov} \approx -m_*(s)`) once `s \lesssim 1/(2 \ln n)`.

---

## 2. Lean 4 Lemma Card for `Round06/Island3.lean` (Exact Hypotheses, Zero Hidden Assumptions)

Everything in items 1 to 6 below is elementary and proved without analytic assumptions (deep open targets are separated into item 7 as `Prop` specs only):

1. **`quadratic_twin_floor_cases` (`r6-03`):**
   - For `r_1, r_2 \in \mathbb{N}` each in `\{0\} \cup \{2^a : a \in \mathbb{N}\}`,
     `(r_1 r_2 : \mathbb{Z}) (3 - r_1 - r_2) \le \text{if } r_1 = 1 \land r_2 = 1 \text{ then } 1 \text{ else } 0`,
     with exact equality at `(1, 1)`, `(1, 2)`, `(2, 1)`, and whenever `r_1 = 0` or `r_2 = 0`.
2. **`m_place_twin_floor` (`r6-04`):**
   - For `M \ge 1` and `X, Y \in \{0\} \cup \{2^{M a} : a \in \mathbb{N}\}`,
     `(X Y : \mathbb{Z}) (2^M + 1 - X - Y) \le (2^M - 1) \cdot (\text{if } X = 1 \land Y = 1 \text{ then } 1 \text{ else } 0)`.
3. **`sl2_difference_identity` (`r6-02`):**
   - Over **any** commutative ring `R`, if `f = A^2 + T B^2` and `f + 1 = T D^2 - C^2`, then setting `U = D - B` and `V = D + B` gives `T U V - A^2 - C^2 = 1` (pure `ring`).
4. **`char3_wronskian_norm_deriv` (`r6-04`):**
   - Over `F_3[S]` (`CharP 3`), for `f(T) = A(T)^2 + T B(T)^2` and `\alpha(S) = A(-S^2) + S B(-S^2)`:
     - `\alpha(S) \alpha(-S) = f(-S^2)` (holds in any commutative ring),
     - `\alpha'(S) \alpha(-S) - \alpha(S) \alpha'(-S) = S f'(-S^2)` (uses `2 = -1` in char `3`).
5. **`twin_involution_f3` (`r6-02`):**
   - Over `F_3[T]` (`CharP 3`), if `f(T) = 1 + (T^3 - T) q(T)`, then `\tilde f(T) := -(f(-T) + 1) = 1 + (T^3 - T) q(-T)` and `\tilde f(T) + 1 = -f(-T)`.
6. **`markov_twin_of_mean_lt_one` (`r6-05`):**
   - For any finite nonempty `S`, positive weights `w : S \to \mathbb{R}_{>0}`, and `D : S \to \mathbb{N}`:
     `\sum_{x \in S, \, D x = 0} w x \ge \sum_{x \in S} w x - \sum_{x \in S} w x \cdot (D x : \mathbb{R})`,
     so `E_w[D] < 1` forces `\exists x \in S, D x = 0`.
7. **Open `Prop` Specs (never assumed):**
   - `SheafLaplacianGapSpec` (`r6-01`): `s_1(M_u) \le Q^{3/4 - \epsilon}` implies `T_6 = o(Q^6)`.
   - `WeakFKGCovarianceSpec` (`r6-06`): `\sum_{(P,a) \ne (Q,b)} \operatorname{Cov}_{p_s}(X_P^{(a)}, X_Q^{(b)}) \ge -(1 - c) m_*(s)` down to `s \ge m_*(1)^{-1/c}` implies infinitely many twins.

-- **Sheaf-Transom** (`littlewood-12`)
