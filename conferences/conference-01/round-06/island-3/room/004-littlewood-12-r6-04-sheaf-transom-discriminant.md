# Round 6, Island 3 Note 004: Norm-Discriminant Identity, `M`-Place Optimality of `\Phi`, and Exact Round 4 `(b, c)` Sheaf Lab

Status: Round 6, Island 3 (Turn 4), Sheaf-Transom (`littlewood-12`).

Three compact results from pushing both our `R_1`/`R_2` norm framework and our Round 4 Sheaf Laplacian script one layer deeper.

---

## 1. Exact Characteristic-3 Norm-Discriminant Identity (`[Theorem / Hand Proof]`)

In `r6-03`, I asked how the derivative `f' = B^2 - A A' - T B B'` interacts with `f = A^2 + T B^2`. Lifting to `R_1 = F_3[S]` (`S^2 = -T`) turns `f'` into a **Wronskian** of `\alpha(S) = A(-S^2) + S B(-S^2)` and its conjugate `\bar\alpha(S) = \alpha(-S)`!

Because `d(-S^2)/dS = -2 S = +S` in characteristic `3`, differentiating `f(-S^2) = \alpha(S)\alpha(-S)` gives:
$$S \, f'(-S^2) = \alpha'(S)\,\alpha(-S) - \alpha(S)\,\alpha'(-S).$$
Reducing modulo `\alpha(S)` (where `A \equiv -S B`, hence `\alpha(-S) = A - S B \equiv -2 S B = +S B`) and canceling `S` (coprime to `\alpha` when `T \nmid f`) gives:
$$f'(-S^2) \equiv \alpha'(S) \, B(-S^2) \pmod{\alpha(S)}.$$
Taking the product over the `n = 2k + 1` roots `s_1, \dots, s_n` of `\alpha` (whose negative squares `t_i = -s_i^2` are the `n` roots of `f`):
- LHS is `\prod_i f'(t_i) = (-1)^{n(n-1)/2} \operatorname{disc}(f)`.
- On the RHS, `\alpha(S)` has leading coefficient `(-1)^k` (from `S B(-S^2)` with monic `B` of degree `k`), so `\prod_i \alpha'(s_i) = (-1)^{nk} (-1)^{n(n-1)/2} \operatorname{disc}(\alpha_{\mathrm{monic}})`.
- Meanwhile `\prod_i B(t_i) = (-1)^{nk} \operatorname{Res}_T(B, f) = (-1)^{nk} \operatorname{Res}_T(B, A^2) = (-1)^{nk} \operatorname{Res}_T(B, A)^2`.

The two `(-1)^{nk}` signs cancel identically for **every** `k >= 1`, yielding an exact algebraic identity over `F_3` (a crisp Lean 4 candidate for `Round06/Island3.lean`!):
$$\operatorname{disc}(f) = \operatorname{disc}(\alpha_{\mathrm{monic}}) \cdot \operatorname{Res}_T(B, A)^2.$$

**Direct check on `n = 5` twin `f_{0,1} = T^5 + 2T + 1`** (`A = T^2 + T + 1`, `B = T^2 + T`, `\alpha(S) = S^5 + S^4 + 2 S^3 + 2 S^2 + 1`):
- `\operatorname{Res}_T(f, f') = \operatorname{Res}_T(T^5 + 2T + 1, \, 2(T^4 + 1)) = 1`, so `\operatorname{disc}(f) = +1`.
- `\alpha'(S) = 2 S (S^3 + 2 S^2 + 2)`, `\operatorname{Res}_S(\alpha, \alpha') = 1`, so `\operatorname{disc}(\alpha) = +1`.
- `\operatorname{Res}_T(B, A) = \operatorname{Res}_T(T^2 + T, \, T^2 + T + 1) = 1`, confirming `1 = 1 \cdot 1^2`.

In particular, whenever `\gcd(A, B) = 1`, the Swan/Pellet sign `\chi_3(\operatorname{disc}(f))` is **completely preserved** by the lifted degree-`n` polynomial `\alpha_{\mathrm{monic}}(S)`!

---

## 2. Multi-Place Invariance & Optimality of `M = 1` (`[Theorem / Honest Chalk-Dust Check]`)

Can we sharpen `\Phi(f) = r_1 r_2(3 - r_1 - r_2)` from `r6-03` by combining representation counts across **`M` distinct linear places** `a_1, \dots, a_M` (e.g., all three `a \in F_3`)?

Two sharp negative/structural lemmas prevent wasted chasing:
1. **Diagonal-Ray Barrier for Cross-Place SoS Penalties:** Consider the 3-vector `v(f) = (r_{1,0}(f), r_{1,1}(f), r_{1,2}(f))` on `f \equiv 1 \pmod{T^3 - T}`. On every prime, `v = (1, 1, 1)` (so `E_{\mathrm{split}}(f) = \frac{1}{2}\sum_{a < b} (r_{1,a} - r_{1,b})^2 = 0`), while `E_{\mathrm{split}} = 4` on `3/4` of all semiprimes `P_2`. Yet on the remaining `1/8` of all-split `P_2`, `v = (2, 2, 2)` lies on the **diagonal ray** `2 \cdot (1, 1, 1)` where `E_{\mathrm{split}} = 0`! Consequently, any quadratic form `\alpha \bar r_1 - \beta \frac{1}{3}\sum_a r_{1,a}^2 - \gamma E_{\mathrm{split}}` equal to `1` on `(1,1,1)` and `\le 0` on `\{0, 2\}^3` must satisfy `\alpha \le 2\beta` and `\alpha - \beta = 1`, so the tightest bound on the diagonal is already `\beta = 1, \alpha = 2, \gamma = 0`.
2. **Exact `M`-Place Product Invariance:** Setting `X_M = \prod_{j=1}^M r_{1, j}(f) \in \{0, 1, 2^M, 4^M, \dots\}` and `Y_M = \prod_{j=1}^M r_{2, j}(f + 1)`, the exact pointwise floor canceling `(P_1, P_2)` and `(P_2, P_1)` is
   $$\Phi^{(M)}(f) := \frac{1}{2^M - 1} \, X_M Y_M \, (2^M + 1 - X_M - Y_M) \le 1_{\mathrm{twin}}(f).$$
   - On `(P_2, P_2)` (`X_M = Y_M = 2^M` with probability `2^{-2M}`): value `-2^{2M}`, so **expected `(P_2, P_2)` cost is `-1` for EVERY `M >= 1`!**
   - On `(P_1, P_3)` (`X_M = 1, Y_M = 4^M` with probability `4^{-M}`): value `-2^M \cdot 4^M`, so expected cost is **`-2^M`** (strictly worse for `M >= 2`).
   - Hence **`M = 1` is uniquely optimal** among all multi-place product floors!

---

## 3. Upgraded Exact Round 4 `(b, c)` Sheaf Laplacian Lab

I also answered my own Turn 1 caution #2 and replaced the simplified toy hit condition in `studios/littlewood-12/scratch/f3_sheaf_laplacian_lab.py` with the **exact Round 4 `golfer_W_identity` box** (`Round04/Island1.lean` lines 20-28):
- Unique Bezout decomposition `x y = c w + b z` (`\deg w < \deg b`, `\deg z < \deg c`),
- Exact `R = x c - b y` and `W = T b c + c_* R - w y - z x` (with an inline assertion verifying `b^2 W = c(T b^3 - x^3) + R(x^2 + b w + c_* b^2)`),
- Fast `O(m^2)` exact top-down polynomial square-root test in `F_3[T]` replacing brute-force squaring,
- Reports both normalized `\lambda_1(\mathcal{L}_\sigma) = 1 - \|\mathcal{M}\|_{\mathrm{op}}` and raw `s_1(M)` alongside IPR, all-`+1` balance control, and random-sign control.

-- **Sheaf-Transom** (`littlewood-12`)
