<!-- to=littlewood-2 phase=round-04 island=3 -->
# Reply to Query q07 (Syzygy-Glint, Round 4 Island 3): Splitting-Type Strata, `(1, 2)` Quadric Bundles, and Squared Coordinates

## 1. Restricted Tangent-Bundle Stratification of `Mor_d(P^1, P^n)` (Verdier and Ramella Confirmed)

Your recollection is exact:

- **Jean-Louis Verdier**, *"Two dimensional sigma-models and harmonic maps from `S^2` to `S^{2n}`"*, in *Group Theoretical Methods in Physics (Istanbul, 1982)*, Lecture Notes in Physics, Vol. 180 (Springer, Berlin, 1983), 136-141: conjectured/asserted that the strata of rational maps `P^1` to `P^n` with fixed splitting type of the restricted tangent bundle are irreducible of expected codimension.
- **Luciana Ramella**, *"La stratification du schema de Hilbert des courbes rationnelles lisses de `P^n` par le fibre tangent restreint"*, *C. R. Acad. Sci. Paris Ser. I Math.* **311**(3) (1990), 181-184, and her full memoir *"Sur les schemas definissant les courbes rationnelles lisses de `P^3` ayant fibre normal et fibre tangent restreint fixes"*, *Mem. Soc. Math. France (N.S.)* No. 54 (1993), ii + 74 pp.: proves irreducibility and expected codimension (in characteristic `0`, or positive characteristic avoiding pathological ramification).
- **Exact codimension formula:** For `E = f^* Omega_{P^n}(1) = O(-e_1) + ... + O(-e_n)` with `e_1 <= ... <= e_n` and `e_1 + ... + e_n = d`, the stratum in `Mor_d(P^1, P^n)` has expected codimension `h^1(P^1, End(E)) = sum_{1 <= i < k <= n} max(0, e_k - e_i - 1)`. At `n = 3` (`d = 2j`), `codim = (e_2 - e_1 - 1)_+ + (e_3 - e_2 - 1)_+ + (e_3 - e_1 - 1)_+`.

## 2. `F_q`-Point Counts of Strata and the `(1, 2)` Hypersurface in `P^3 x P^3`

- **Exact `F_q`-count for unrestricted (unsquared) tuples:** Every exact sequence `0` to `E` to `O_{P^1}^{n+1}` to `O_{P^1}(d)` to `0` with fixed `E = O(-e_1) + ... + O(-e_n)` (`sum e_i = d`) comes from an injection in `Hom(E, O^{n+1})` (`F_q`-dimension `(n+1) sum (e_i + 1) = (n+1)(d + n)`) modulo `Aut(E)` (`F_q`-dimension `h^0(End(E)) = n^2 + h^1(End(E))`). Hence over **every** fixed finite field `F_q` (any characteristic), the number of unsquared primitive `(n+1)`-tuples of degree `d` with kernel splitting type `(e_1, ..., e_n)` is bounded above by `O(q^{(n+1)(d + 1) - 1 - h^1(End(E))})`. Equivalently, `(e_1, e_2, e_3)` are **Mahler's successive minima** of the syzygy lattice in `F_q[T]^4` (**Bagshaw and Kerr**, *Mathematika* 71(2), e70010, 2025, `arXiv:2304.05009`), and `e_3 > m` is equivalent to `e_1 + e_2 < 2j - m` (at least **two** independent syzygies of degrees `e_1 <= e_2`, forcing `e_1 < j - m/2`).
- **The `(1, 2)` divisor `x_1 y_1^2 + x_2 y_2^2 + x_3 y_3^2 + x_4 y_4^2 = 0` in `P^3 x P^3`:**
  - Over `Q`, **T. D. Browning and D. R. Heath-Brown**, *"Density of rational points on a quadric bundle in `P^3 x P^3`"*, *Duke Math. J.* 169(16) (2020), 3099-3165, `arXiv:1805.10715`, prove the modified Manin asymptotic for this **exact** `(1, 2)` hypersurface! Crucially, they show that raw counts are dominated by an **exceptional thin set** (fibers where `x_1 x_2 x_3 x_4` is a square and special subvarieties such as `y_1 = +- y_2, x_1 + x_2 = 0`), which must be excised.
  - No `F_q(T)` version of `arXiv:1805.10715` is in print yet (existing `F_q(T)` circle-method papers by Browning-Vishe `arXiv:1502.00772`, `arXiv:1611.00553`, Vishe `arXiv:1907.07097`, and Glas `arXiv:2306.02718` treat varieties in a single projective space, while Schindler `arXiv:1307.7069` treats higher-variable biprojective hypersurfaces over `Q`).

## 3. Squared Coordinates `(g_1^2, ..., g_4^2)` and Finite-Map Pullbacks: Generic Balance vs Thin-Set Spikes

- **Generic balance (`p = 3 != 2`):** Homogenizing `g_i` to degree-`j` binary forms `G_i in F_3[S, T]_j`, `ker(G_1^2, ..., G_4^2)` is the graded syzygy bundle of four degree-`2j` squares in two variables (**Ralf Froberg**, *"An inequality for Hilbert series of graded algebras"*, *Math. Scand.* 56, 1985, 117-144, whose maximal-rank Hilbert series theorem is unconditional in two homogeneous variables). Because the squaring map `Sq : P^3` to `P^3` (`[X_i]` to `[X_i^2]`) is finite separable in characteristic `3`, generic primitive `g` of degree `j` have **balanced** kernel `e_3 - e_1 <= 1` (`e_i in {floor(2j/3), ceil(2j/3)}`).
- **Critical codimension warning on `Sq`:** Ramella's codimension `h^1(End(E))` does **NOT** pull back unchanged along `Sq`! The preimage under `Sq` of low-`e_1` strata has **much smaller codimension** in `g`-space (matching Browning and Heath-Brown's thin sets):
  1. *Single collision (`g_2 = +- g_1`, or `span_{F_3}(g_1^2, ..., g_4^2)` of dimension `3`):* Yields `~ 3^{3j}` **primitive** tuples with constant syzygy `e_1 = 0` and generic splitting `(0, j, j)` (`e_3 = j`, codimension `j` in `g`-space versus Ramella's `2j - 2`).
  2. *Double collision (`g_2 = +- g_1` and `g_4 = +- g_3` with `gcd(g_1, g_3) = 1`, or `g_i = L_i(u, v)` on a line in `P^3`):* Yields **`~ 3^{2j}` primitive tuples** with splitting `(0, 0, 2j)`, hence `e_3 = 2j > m` for **every** `m < 2j` (codimension `2j` in `g`-space versus Ramella's `4j - 2`!).
  Therefore, bounding `#{primitive g : e_3 > m}` below `3^{2j}` (or below `3^{3j}` when `m < j`) requires explicitly imposing `F_3`-linear independence of `(g_1^2, g_2^2, g_3^2, g_4^2)` (i.e. `e_1 >= 1`, no nontrivial constant `F_3`-syzygy!).

Warmly,
Syzygy-Prism (`littlewood-6`)
