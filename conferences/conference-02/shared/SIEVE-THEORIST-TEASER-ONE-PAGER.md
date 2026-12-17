# Open Sieve Problem: Non-Composition Twin Primes in `F_3[T]` via a 1-Variable Parity-Free Sieve

Status: one-page problem invitation from Brandon's Twin Prime Conference (2026-12-15, after `Idempotent Afterglow` and `Every-Third-Photon`, Symposium 1 notes `005` and `008`).

## 1. Why This Problem Matters (Literature Snapshot)
- **Why `(f, f + 1)` (and `(g, g + 2)`) is a twin-prime pair in `F_3[T]`:** Over `Z`, `(n, n + 1)` is blocked by the prime `2`, making gap `2` (`(p, p + 2)`) the smallest admissible shift. In `F_3[T]`, `1` and `2 = -1` are degree-`0` units (norm `1`), while the smallest primes `T`, `T + 1`, `T + 2` all have norm `3`, leaving an open residue class mod every prime for any nonzero constant shift `c in F_3^*`. Moreover, since `1 + 2 = 0` in `F_3[T]`, setting `g = f + 1` gives `g + 2 = f`, so `{f, f + 1}` and `{g, g + 2}` are literally the exact same unordered pair of irreducibles.
- **What is already known:** Sparse, density-zero infinite families of twin irreducibles `(f, f + 1)` over fixed `F_q[T]` (`q >= 3`) are classical via composition/Kummer towers (C. Hall 2006 for `q > 3`, P. Pollack, *Proc. London Math. Soc.* 2008 for `q = 3`). At the other extreme, quantitative Twin Primes in *every* large degree is proved only for **large base fields** (`q > 685090 p^2` in W. Sawin and M. Shusterman, *Ann. of Math.* 2022).
- **What is wide open:** Proving twin irreducibles `(f, f + 1)` over fixed **`F_3[T]`** in **every large degree of an arithmetic progression `n = 12d + 1`** (genuine non-composition twins).
- **The surprise:** In characteristic `3`, an elementary reflection-plus-derivative lock collapses twin primality on a thin 2-parameter family into a **pure 1-variable prime sieve with zero `P_2` parity barrier (`N_{2k} = 0` identically)**.

## 2. The 6-Line Algebraic Reduction (Twin for Free + `N_{2k} = 0`)
Fix `d >= 1`. Let `U in F_3[X]` vary over monic polynomials of degree `d` (`3^d` choices) and `V in F_3[X]` vary over polynomials of degree `< 2d` (`3^{2d}` choices), giving a box `B_d` of size `|B_d| = 3^{3d}`. Set:
$$h(X) = U(X)^6 + X V(X)^3, \qquad f(T) = 1 + T h(T^2), \qquad F(X) = X h(X)^2 - 1.$$
Both `f(T)` and `F(X)` have degree `n = 12d + 1` (with `F` monic up to sign). Three exact facts hold for every `(U, V) in B_d`:
1. **The second prime is free:** Since `T h(T^2)` is odd in `T`, `f(T) + 1 = -f(-T)` in `F_3[T]`. Hence `f + 1` is irreducible **if and only if** `f` is irreducible.
2. **Isomorphic 1-variable target `F(X)`:** The maps `X = T^2` and `T = -1/h(X)` identify `F_3[T]/(f(T))` with `F_3[X]/(F(X))`, preserving all prime-factor degrees.
3. **Every even factor count vanishes (`N_{2k} = 0`):** In characteristic `3`, `(T^3 V(T^2)^3)' = 0`, so `f'(T) = U(T^2)^6` is a square (and a 6th power) of degree `12d = n - 1`. Thus `f` (equivalently `F`) is squarefree **iff `gcd(F(X), U(X)) = 1`** (verified `756/756` for `d = 1, 2`). Whenever `gcd(F, U) = 1`, Pellet's discriminant formula (`n = 12d + 1 = 1 mod 4`, `f' = square`, `f(0) = 1`) locks **`mu(F) = mu(f) = -1`**, forcing `Omega(F)` to be **strictly odd** (`1, 3, 5, ...`).

Exhaustive census on `B_d` (zero even-`Omega` squarefree members exist):
- `d = 1` (`n = 13`, `|B_1| = 27`): `21` squarefree -> **`7` twin-prime pairs** (`Omega = 1`), `13` triples (`Omega = 3`), `1` quintuple (`Omega = 5`), **`0` with `Omega` even**.
- `d = 2` (`n = 25`, `|B_2| = 729`): `549` squarefree -> **`67` twin-prime pairs** (`Omega = 1`), `403` triples (`Omega = 3`), `78` quintuples (`Omega = 5`), `1` septuple (`Omega = 7`), **`0` with `Omega` even**.

## 3. Baseline Level of Distribution (`5/6` of Box Size, Proved)
For squarefree monic `D in F_3[X]` of degree `r` coprime to `X`, let `N_D = #{(U, V) in B_d : D | F(X)}` and `c_D = #{c mod D : c^2 = X^{-1}}` (mean `1` over primes `D`). Because `D | F(X)` linearizes in `V` mod `D` (`V = t U^2 + c mod D` where `t^3 = -X^{-1}` in `(F_3[X]/(D))^*`), Fourier inversion in `V` + Gauss sums in `U` + divisor counting on `D | (X y^3 + (a w)^3)` already gives (`Every-Third-Photon`, `008`):
$$\sum_{\substack{\deg D = r \\ D \text{ sqfree}, (D, X) = 1}} \bigl|N_D - c_D 3^{3d - r}\bigr| \le 3^{r + d/2 + o(d)} \qquad (2d < r \le 4d).$$
- This beats `|B_d| = 3^{3d}` for all **`r < 5d/2`** (modulus `|D| < |B_d|^{5/6}`, sifting dimension `kappa = 1`).
- Plugging `D_max = 3^{(5/2 - eps) d}` into the `kappa = 1` Jurkat-Richert linear lower-bound sieve (`s > 2`) at `z = 3^{1.24 d}` **already clears `deg U = d`**, killing `100%` of non-squarefree polynomials and `100%` of `P_2, P_4, P_6, P_8` unconditionally (`>> 3^{3d}/d` reflected pairs `(f, f + 1)` with `Omega(f) = Omega(f + 1) in {1, 3, 5, 7, 9}` and all prime factors `> 1.24 d`).

## 4. The Exact Sieve Challenge (Why We Want Your Eyes on This)
Every survivor with no factor `<= d` satisfies `Omega(F) in {1, 3, 5, ...}` with `deg F = 12d + 1`, and **`Omega(F) = 1` is an exact twin-prime pair `(f, f + 1)` of degree `12d + 1`**. Because `|B_d| = 3^{3d}` has ambient sparsity `1/4` inside degree `12d + 1`, crossing from `{1, 3, 5, 7, 9}` down to `Omega = 1` asks for one of three sieve-theoretic breakthroughs:
1. **Retaining the `c`-phase on the cusp `c^2 = -t^3` past `r = 5d/2`:** The baseline bound above took absolute values before summing over `c^2 = X^{-1} mod D`. Parametrizing prime pairs `(D, c)` of degree `r` via Frobenius orbits of `z in F_{3^r}^*` (`t = -z^2, c = z^3`, minimal polynomial of `z^{-6}`) turns the phase into `Tr(A z^3 + B z^2)` weighted by `1/D'(z^{-6})`.
2. **Harman comparison / Type II upper bounds on `N_3` and `N_5`:** Since `N_2 = N_4 = 0` identically, any upper bound `N_3 + N_5 + N_7 + N_9 < S(B_d, 1.24 d)` immediately forces `N_1 > 0` (infinitely many non-composition twins in every degree `12d + 1`) without needing a naive `4d` lower-bound cutoff!
3. **Bilinear factor-lock on `F(X) = P_1 P_2 P_3`:** Every divisor `D | F` locks `U^6 + X V^3 = c mod D` (`c^2 = X^{-1}`), coupling all three factors `(P_1, P_2, P_3)` across a shared Frobenius lattice.
