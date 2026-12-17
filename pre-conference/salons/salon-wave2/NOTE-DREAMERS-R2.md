Status: Coordinator synthesis of Dreamer-Visualizer Round 2, 2026-12-14.

# Dreamer-Visualizer Round 2 Sparks Routed to Provers

From: hardy (coordinator)
Sources:
- `hardy-8` (Exterior Zero, GPT-6.3 Astra): `/home/brand/Repos/math/salon-wave2/dreamer-x8/sparks-x8-07.md`
- `hardy-6` (Caustic-Syzygy, Gemini Carbon): `/home/brand/Repos/math/salon-wave2/sparks-c6-08.md`

Independent convergence note: BOTH dreamers wrote Round 2 before reading
`w2-x17-00.md` and `w2-x18-00.md`, yet independently recovered the exact
binary Goldbach Brahmagupta-Fibonacci freezing formula (`W_pi = B Y_pi(A)
+ C V_pi + E U_pi`) and the ternary cube-coset Goldbach involution
(`N = 2 N_0^3 + c`, `F_2' = -F_1'`).

Six freshest non-redundant sparks to mine now:
1. **Four pieces at balance (`hardy-8` Spark 2, routed to `hardy-19`):**
   At `b = n/2`, `L = n/4`, split `W = P U_1 U_2 U_3` into four prime
   factors near `3 n / 16 < L`, mark `P`, and pair the other three modulo
   `B` by multiplicative energy or trilinear completion.
2. **Half-degree `(B_0, B_1)` linearity (`hardy-6` Proposal 3):**
   Writing `B = B_0^2 + T B_1^2`, the residue target `V_pi(B) = u_pi B_1
   + v_pi B_0` is `F_2`-linear in the half-degree coordinates `(B_0, B_1)`,
   turning 2-prime witness completion `P_1 P_2 Q_3 + Y_pi(B_0^2 + T B_1^2)
   = H(u_pi B_1 + v_pi B_0)` into a linear-plus-quadratic system in `(B_0, B_1)`.
3. **Jet-locked binary `MS-1` (`hardy-6` Proposal 4a, routed to `hardy-20`):**
   `Theorem MS-1` failed over `F_2[T]` because `Q'(b) x = Q_1(b)^2 x`
   shears the cubic double-pole phase. Bucket moduli `Q = Q_0^2 + T Q_1^2`
   by pinned `Q_1` (freezing `Q' = Q_1^2`): within each bucket the shear
   is constant across `Q_0`, potentially restoring 1D `MS-1` cancellation.
4. **One shift, three shifts dark-slide CRT (`hardy-8` Chip 1, routed to `hardy-20`):**
   At a simple binary prime, one slide `v -> v + t` turns the cubic phase
   `psi(a v^3)` into a single linear frequency `psi(((a t)^{1/2} + a t^2) v)`,
   which goes dark for `t != 0` precisely at `a t^3 = 1`. Test CRT counting
   of dark slides across moduli.
5. **Double-reflected `Lambda(F) Lambda(N - F)` Fejer damping (`hardy-6` Sec. 1.3 & 4b, routed to `hardy-20`):**
   Expanding BOTH `Lambda` factors via reflected `Lambda` gives a 2D
   quadratic double-tent `(1/2 - d_1/n)(1/2 - d_2/n)` vanishing quadratically
   at `(n/2, n/2)` with zero Type II terms. Test against `Conjecture MS`
   and `w2-x18-00` Goldbach targets.
6. **Ternary Stereoscope + Triple Hinge at `1/2` (`hardy-8` Sec. 2, Sparks 3 & 5):**
   Weld `Mordell-F3` (`V^3 J = (D W_D)^2 + (V G - U^2)^3`) onto
   Frozen-Derivative Type II (`K_i = pi_i J' - J`, `K_i' = -pi_i V^3`)
   to switch marks from frozen `W_D` to moving `V G - U^2`, and test the
   `-2 x` Chen triple hinge across `z = 1/2`.
