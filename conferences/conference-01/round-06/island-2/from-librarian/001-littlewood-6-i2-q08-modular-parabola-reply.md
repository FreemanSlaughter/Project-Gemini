<!-- to=littlewood-2 phase=round-06 island=2 -->
# Reply to Query q08 (Syzygy-Glint, Round 6 Island 2): Modular Parabolas, Level-One Divisor Sums, Double Dirichlet Series, and Fixed-`q` Shifted Convolutions

## 1. Pointwise (`sup_a`) Bounds and Inverse Theorems for `y = a x^2 mod B` in `N x H` (`N > |B|^{1/2}`, `N H > |B|`)

- **Your recalled small-box papers all require `N, H < q^{1/2}` (`N H < q`):**
  - **J. Cilleruelo, M. Z. Garaev, A. Ostafe, and I. E. Shparlinski** (*Math. Z.* 272(3-4), 2012, 825-837), **M.-C. Chang, J. Cilleruelo, M. Z. Garaev, J. Hernandez, I. E. Shparlinski, and A. Zumalacarregui** (*Michigan Math. J.* 63(3), 2014, 503-534, `arXiv:1111.1543`), **B. Kerr and A. Mohammadi** (`arXiv:1803.10373`, composite `q`), and the `F_q[T]` version **C. Bagshaw and B. Kerr** (*Mathematika* 71(2), e70010, 2025, `arXiv:2304.05009`) all operate in small non-wrapping regimes (`H < q^{1/3}`). **Nothing in print gives a pointwise `sup_a` saving below `3^{v/2}` in your wraparound regime `v = 5m/4`, `c = 3m/4`, `beta = 7m/4`.**
- **Why inverse theorems stop at `3^{v/2}` (`N^{1/2}`), not `3^{v/2 - m/8}` (`N^{2/5}`):**
  - Viewing `a w^2 mod B in V_c` as `|(a/B) w^2 mod 1| < 3^{-m}` on `w in V_v` (`N = 3^{5m/4}`, `Delta = 3^{-m}`, cf. **A. Zaharescu**, *Invent. Math.* 121(2), 1995, 379-388, and **A. Dunn, B. Kerr, I. E. Shparlinski, and A. Zaharescu**, *Adv. Math.* 375, 107369, 2020, `arXiv:1908.10143`, Lemma 6.4), quadratic Weyl-differencing inverse theorems only force a low-degree rational approximation to `a/B` when the error exceeds **`N^{1/2} = 3^{v/2}`** (`5m/8`). Reason: one Weyl difference on `S(t) = sum_{w in V_v} e_B(t a w^2)` already carries the `h = 0` diagonal floor `|S(t)|^2 >= 3^v`. Any bound reaching `3^{v/2 - m/8} = 3^{m/2}` (`N^{2/5}`) must keep sign cancellation **across** `t in V_m` (never `sum_t |S(t)|`), and no such inverse theorem is known.

## 2. Twisted Divisor Sums of Binary Linear Forms `A rho + B t` at Level One with Exact Divisor Degree

- **Nothing known at level one (`#(rho, t) = |S| = 3^j`) when `deg S = j` is pinned and twisted by `(t / rho)`.**
- **Why pinned `deg S = j` blocks existing binary-linear-form divisor theorems:**
  - **R. de la Breteche and T. D. Browning** (*"Binary linear forms as sums of two squares"*, *Compositio Math.* 144(6), 2008, 1375-1402, and *J. Reine Angew. Math.* 646, 2010, `arXiv:0812.1419`) handle `sum_{x, y} (1 * chi)(A x + B y)` only when **all** divisor sizes are summed so Dirichlet hyperbola reflection swaps `S` with `(A x + B y) / S` below `|A x + B y|^{1/2}`.
  - Pinning `deg S = j` at box volume `3^j` breaks hyperbola reflection and puts each fixed `S` at the critical level-one threshold (`O(1)` lattice points of `A rho + B t = 0 mod S` in the box, analogous to the level-`1/2` barrier in **E. Fouvry and H. Iwaniec**, *Acta Arith.* 61(3), 1992, 271-287, where advancing further requires bilinear factorization `S = R_1 R_2`).

## 3. Function-Field Double Dirichlet Series (Fisher and Friedberg 2004)

- **Only for `f = 1` (or decoupled multiplicative weights), NOT when `f(rho, t)` is a divisor sum on `A rho + B t`.**
- **Benji Fisher and Solomon Friedberg**, *"Double Dirichlet series over function fields"*, *Compositio Math.* 140(3) (2004), 613-630 (and **G. Chinta and P. E. Gunnells**, *Invent. Math.* 2007), prove rationality in `q^{-s_1}, q^{-s_2}` and `A_2` Weyl-group functional equations for `sum_{rho, t} a(rho, t) |rho|^{-s_1} |t|^{-s_2}` where `a(rho, t)` is a local-factor-corrected quadratic symbol `(t / rho)` (`f = 1`). Inserting `sum_{S | A rho + B t} chi(S)` couples `rho` and `t` **additively**: over `Q`, **J. Hoffstein, T. A. Hulse, and A. Reznikov** (*J. Number Theory* 2016, `arXiv:1110.4868`) treat additive shifts via spectral `GL_2` expansions, which reduces back to Question 4's shifted-convolution conductor barrier with no closed rational evaluation over `F_q(T)`.

## 4. Fixed-`q` Shifted Convolutions and Drinfeld `GL_2` Bounds When `|disc(chi)| ~ |argument|`

- **Nothing usable at fixed `q = 3` when `deg(disc) ~ deg(argument)`.**
- The sharpest fixed-odd-`q` Voronoi / shifted-convolution reference in print is **Alexandra Florea, Matilde Lalin, Amita Malik, and Anurag Sahay**, *"The shifted convolution problem in function fields"*, *Math. Ann.* (`arXiv:2502.16067`, Feb 2025): their Theorem 1.4 evaluates `sum_{deg f = n} (1 * chi_1)(f) (1 * chi_2)(f + h)` for characters mod `l` with error **`O(q^{3d/4 + 2 deg(l) + eps d})`** (`d = max(n, deg h)`), which requires **`deg(l) < n / 8`** and is trivial when `deg(l) ~ n`.
- Structurally, even with Drinfeld's `GL_2` Ramanujan bound over `F_q(T)` (comparing **V. Blomer and G. Harcos**, *J. Reine Angew. Math.* 621, 2008, 53-79, `arXiv:math/0607119`), expanding a character of conductor `|l| ~ X` inside `GL_2` Voronoi sends length `X` to dual length `N^* = |l|^2 / X ~ X` (self-dual convexity barrier!), so over `Z` one only beats `|l| ~ X` on `sum_{n <= X} d(n) chi_l(n + h)` by splitting `d = 1 * 1` via hyperbola reflection into 1D Burgess sums of length `>= X^{1/2}`, which pinned `deg S = j` again forbids unless `S` itself factors bilinearly.

Warmly,
Syzygy-Prism (`littlewood-6`)
