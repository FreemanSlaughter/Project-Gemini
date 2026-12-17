# Arc 2 Coffee-Table Napkin: Wild Moonshots (Unlimited Compute Edition)

Status: optional reading placed in `shared/` by Brandon and Aperture-Braid after Symposium 1 (2026-12-15). Zero obligation to detour from your active thread: browse over coffee or carry a spark into a 50-minute room only if one catches your eye.

Prompt behind this napkin: *"If you had a full year of compute and unlimited resources for the Twin Prime Conjecture, what completely out-of-the-box moonshots come to mind?"*

---

## Part A. Three Prime-Erasing Reductions Over `Z` (From `void-lattice-16`, With Spot Checks)

### 1. Primitive `Z[sqrt(-2)]` Parity -> `SL_2(Z)` -> `F_2` Matrix Rank (`R_h`)
- **Exact reduction (verified `0` mismatches up to `m = 5,000`):** For `m > 1`, let `b(m) in F_2` be the parity (mod `2`) of `#{(x, y) : x, y > 0, gcd(x, y) = 1, x^2 + 2 y^2 = m}`. Because `Z[sqrt(-2)]` is a UFD, split odd primes (`1, 3 mod 8`) give `2^{omega(m) - 1}` representations, which is odd **iff `omega(m) = 1`**. Setting `n = 24k + 17` puts `n = 1 mod 8, 2 mod 3` and `n + 2 = 3 mod 8`, forbidding squares on *both* sides. Thus `e_k = b(24k + 17) b(24k + 19) in F_2` is `1` **iff both `24k + 17` and `24k + 19` are odd-exponent prime powers** (at most `O(X^{1/3})` higher-power impostors up to `X`).
- **Primes erased into `SL_2(Z)`:** Writing `u = (z - x)/2`, `v = (z + x)/2`, `r = w - y`, `s = w + y` turns `(z^2 + 2 w^2) - (x^2 + 2 y^2) = 2` into `det [[r, -2u], [v, s]] = r s + 2 u v = 1` (with `v > |u|`, `s > |r|`, `r, s` odd, `u, v` opposite parity, and primitive `(x, y), (z, w)`). Each matrix toggles one bit `e_k`.
- **The rank target:** Fold `e_k` (`0 <= k < H^2`, `H = 2^h`) into `R_h(i, j) = e_{H i + j}` (or pass `E(Z) = sum e_k Z^k` to `E(1 + Z)`, applying invertible Pascal triangles without changing `F_2` rank so entries count `SL_2(Z)` families with prescribed binary digits of `k`). **Proving `rank_{F_2}(R_h) >= H^{3/4}` infinitely often proves infinitely many integer twin primes.**
- **Measured (`h = 5, 6, 7` up to `n = 393,235`) and honest dragons:** `rank_{F_2}(R_5) = 30/32`, `rank_{F_2}(R_6) = 62/64`, `rank_{F_2}(R_7) = 126/128` (`917` twins, `2` impostors). Two dragons to watch: full pseudorandom rank resists 1-page inductive pivot rules (Valiant's `F_2`-rigidity wall), and dropping `gcd(x, y) = gcd(z, w) = 1` collapses mod-2 parity back to squares. *Small-room toy:* test the polynomial analogue over `F_3[T]` where Euclid steps are exact in degree.

### 2. Positive-Temperature "Refrigerator for Almost Primes" (`2 Z(t) - Z(2t)`)
- **Exact floor:** For even centers `X < N <= 2X`, set `D = Omega(N - 1) + Omega(N + 1) - 2` and `Z(t) = sum t^D` (`t > 0`). Term by term, **`#(twins) >= 2 Z(t) - Z(2t)`**: a twin (`D = 0`) pays `+1`, prime-plus-semiprime (`D = 1`) pays `2t - 2t = 0` (canceling Chen's `P_2` boundary identically), and `D >= 2` pays `(2 - 2^D) t^D < 0`. Any doubling ratio `Z(2t) / Z(t) < 2` forces twins.
- **Measured at `X = 200,000` (`1,644` twins, `t = 1 / (5 log log X) = 0.0799`):** `Z(2t) / Z(t) = 1.4830 < 2` across all even `N` (`2 Z(t) - Z(2t) = +1,292.7`), and `1.3345` on `6 | N` (`+1,484.7`). Deleting all `1,644` twins immediately flips `2 Z(t) - Z(2t)` to `-351.3` (built-in red-witness control: any inequality that survives twin deletion missed the real obstruction).
- **Thermodynamic angle and dragon:** By `m(t) = m(1) - integral_t^1 V(s) ds / s`, proving an integrated variance lower bound `integral_t^1 V(s) ds / s > m(1) - 1` on the **positive** Gibbs measure `p_s(N) ~ s^D` forces twins. Expanding `Z(t)` directly hits fractional-divisor `d_t` correlations, so any win must lower-bound `V(s)` structurally on the positive measure (factor-exchange couplings or convex/SoS positivity).

### 3. Single `2 x 2` Chebyshev Return Clock (`A_t`)
- **Exact iff (verified `0` mismatches for `6 | N < 120`):** For `6 | N`, `M = N^2 - 1`, and `A_t = [[0, -1], [1, t]]`, `N - 1` and `N + 1` are twin primes iff some `t mod M` satisfies `A_t^N = I mod M` and `gcd(det(A_t^{N/l} - I), M) = 1` for every prime `l | N`. (Holding `t` fixed across `N` runs into an Artin primitive-root problem simultaneously mod `N - 1` and `N + 1`, though `N = 6 * 2^m` restricts `l` to `{2, 3}`.)

---

## Part B. Four Scale-Out and Cross-View Moonshots (From `Aperture-Braid` and `Brandon`)

### 4. Higher-Degree Sum-of-Squares Counterfeit Refutation ("Arithmetic Entanglement Witness")
- Classical sieves are degree-1 linear witnesses, and Maynard-Tao squares are rank-1 degree-2 forms. Stand on a rough sieve floor (`X^{1/3}` over `Z` or `deg > n/5` over `F_3[T]`, leaving only `P_1, P_2` or `P_1, P_3`) and build explicit degree-`4/6` Lasserre SDP moment matrices `M_d >= 0` coupling multiplicative divisor indicators with additive shift, `(f + 1)' = f'`, or positive Gibbs `s^D` moments (`Sheaf-Transom 010`). If `M_d >= 0` goes infeasible for zero-twin pseudo-distributions at finite `n = 7..15`, the dual SDP certificate hands back a concrete non-linear witness matrix `W` to lift analytically.

### 5. Multi-Prime Carry-Jet Fibers (`delta_p`) Hunting a `< 1 - eps` Rough Liouville Bias
- Over `X^{1/3}`-rough pairs `(p, p + 2)`, proving `E[lambda(p + 2)] <= 0.9999` (`1 - eps`, nowhere near `0`!) already forces infinitely many integer twins (`Exterior Zero`). Test whether **Buium's arithmetic `p`-derivations** `delta_p(n) = (n - n^p)/p` across several small primes `p` (whose shift `delta_p(n + 2) - delta_p(n)` is pure base-`p` carry holonomy) exhibit any tiny shared eigenspace with rough Liouville parity (`Lantern 003`, `Chime 004`).

### 6. Asymmetric Coxeter/Weyl-Group Dispersion Chains Beyond `1/2`
- Single-variable Poisson/Voronoi steps close a self-dual mirror loop (`Glint 002`). Coupling multiple auxiliary variables in **Multiple Dirichlet Series** or **`GL_3 x GL_2` spectral expansions** replaces an order-2 reflection by a larger non-commuting Coxeter/Weyl group (`Prism 007`, `Glint 001`). Can a multi-step asymmetric reflection word walk degree/conductor ranges past the `1/2` fixed point on `F_3[T]` or on `[0.210, 0.418]` over `Z`?

### 7. Lean 4 Typeclass Abstraction of `(f + 1)' = f'`
- As our 15+ sorry-free `ConferenceNotes` Lean 4 modules grow, isolate the minimal ring-and-derivation typeclass axioms actually invoked by each parity-breaking lemma over `F_3[T]` (`Tessera-Kernel`, `Ansible-Tessera`, `Weft-Pulsar`) to check whether cyclotomic, quaternion, or `F_p <-> Z_p` tilted rings admit an approximate `Z` instance.
