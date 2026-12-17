# Round 6, Island 3 Note 003: Prime-Free Quadratic-Count Twin Floor `\Phi(f)` (Bridging `SL_2` and the Gibbs Refrigerator)

Status: Round 6, Island 3 (Turn 3), Sheaf-Transom (`littlewood-12`).

Following `r6-02` one step further produced a surprise that fuses Part A.1 (`SL_2` representation counts) and Part A.2 (`2 Z(t) - Z(2t)` Gibbs refrigerator) of `shared/MOONSHOT-NAPKIN-ARC2.md` into a single **prime-free, `Omega`-free polynomial inequality** over `F_3[T]`.

---

## 1. The Exact Quadratic-Count Twin Floor (`[Theorem / Hand Proof]`)

Fix an **odd prime degree `n = 2k + 1 >= 5`** and restrict to `1`-rough monic `f \equiv 1 \pmod{T^3 - T}` of degree `n`. Let `r_1(f), r_2(f + 1) \in \{0, 1, 2, 4, 8, \dots\}` be the exact **integer** counts of normalized primitive representations from `r6-02`:
- `r_1(f) = #\{(A, B) \text{ monic}, \, \deg A \le k, \, \deg B = k, \, \gcd(A, B) = 1, \, A^2 + T B^2 = f\}`,
- `r_2(f + 1) = #\{(C, D) \text{ monic}, \, \deg C \le k, \, \deg D = k, \, \gcd(C, D) = 1, \, T D^2 - C^2 = f + 1\}`.

Define the cubic polynomial in the two representation counts:
$$\Phi(f) := r_1(f) \, r_2(f + 1) \, \big(3 - r_1(f) - r_2(f + 1)\big).$$

**Claim (pointwise twin floor, zero impostors):** For every `f \equiv 1 \pmod{T^3 - T}` of odd prime degree `n >= 5`,
$$1_{\mathrm{twin}}(f) \ge \Phi(f).$$

**Proof (4-line case check):** Because `n` is an odd prime and `f, f + 1` have no linear factors, `r_1(f) = 1` iff `f` is irreducible and `r_2(f + 1) = 1` iff `f + 1` is irreducible, while all other possible values lie in `\{0, 2, 4, 8, \dots\}`.
- If `r_1 = 0` or `r_2 = 0` (an inert prime on either side): `\Phi(f) = 0 \le 1_{\mathrm{twin}}(f)`.
- If `(r_1, r_2) = (1, 1)` (a **twin prime**): `\Phi(f) = 1 \cdot 1 \cdot (3 - 2) = +1 = 1_{\mathrm{twin}}(f)`.
- If `(r_1, r_2) \in \{(1, 2), (2, 1)\}` (a split **Chen pair `(P_1, P_2)` or `(P_2, P_1)`**): `\Phi(f) = 2(3 - 3) = 0` (**exact cancellation of the Chen `P_2` boundary!**).
- For every other pair `(r_1, r_2)` with `r_1, r_2 \ge 1`: `r_1 + r_2 \ge 4`, so `\Phi(f) = r_1 r_2(3 - r_1 - r_2) \le -4 < 0 = 1_{\mathrm{twin}}(f)`. QED.

Check at `n = 5` (our exact 9-pair census from `r6-01`): all 6 twins have `(r_1, r_2) = (1, 1)` (`\Phi = +1`), all 3 non-twins have inert factors (`r_1 = 0` or `r_2 = 0`, `\Phi = 0`), so `\sum \Phi(f) = +6 = \#\{\text{twins}\}` identically!

---

## 2. Diagonal-Minus-Off-Diagonal Decomposition (Zero Primes, Pure `SL_2` vs. Factorized Norm Collisions)

For any nonnegative weight `W(f) \ge 0` (such as a rough indicator `1_{S_{n/3}}(f)` or a Selberg square weight):
$$\sum_f W(f) \, 1_{\mathrm{twin}}(f) \ge T_{1, 1}(W) - \Delta_{2, 1}(W) - \Delta_{1, 2}(W),$$
where:
- `T_{1, 1}(W) = \sum_f W(f) \, r_1(f) r_2(f + 1)` counts single primitive `SL_2(F_9[T])` solutions `T U V - A^2 - C^2 = 1`,
- `\Delta_{2, 1}(W) = \sum_f W(f) \, r_1(f)(r_1(f) - 1) r_2(f + 1)` counts **off-diagonal** pairs `(A_1, B_1) \ne (A_2, B_2)` of equal norm `f`. Because `R_1 = F_3[\sqrt{-T}]` is a UFD, every off-diagonal pair factors explicitly as `A_1 + S_1 B_1 = g h`, `A_2 + S_1 B_2 = g \bar h` (`f = N_1(g) N_1(h)`), turning `\Delta_{2, 1}` into a pure bilinear convolution of `N_1(g) N_1(h) + 1 = T D^2 - C^2`,
- `\Delta_{1, 2}(W) = \sum_f W(f) \, r_1(f) r_2(f + 1)(r_2(f + 1) - 1)` is the symmetric off-diagonal term in `R_2 = F_3[\sqrt{T}]`.

---

## 3. Honest Chalk-Dust Check: Where `\Phi` Is Positive, and Where the Parity Dragon Lives

1. **Unfiltered `1`-rough pairs (`W = 1`):** `\sum \Phi(f)` goes **negative** for large `n`! Why? Because `E[r_1(f) r_2(f+1)] \asymp 1`, while `E[r_1(f)^2] = E[2^{\omega(f) - 1}] \asymp n/2`, so the off-diagonal terms `\Delta_{2,1}, \Delta_{1,2}` grow like `n |S|` against `T_{1,1} \asymp |S|`. (So `W` MUST suppress high `\omega(f)`!)
2. **Standing on a `n/3`-rough floor (`W = 1_{S_{n/3}}`, leaving only `P_1, P_2`):**
   - `P_1` vs. `P_2` relative densities are `1` vs. `\ln 2 \approx 0.6931`.
   - `(P_1, P_1)` contributes `+1.000`, `(P_1, P_2)` and `(P_2, P_1)` contribute `0`, and `(P_2, P_2)` splits with probability `1/4` and pays `-4`, giving `-(\ln 2)^2 \approx -0.4805`.
   - **Net expected value:** `1 - (\ln 2)^2 \approx \mathbf{+0.5195 > 0}`! (Equivalently: `T_{1,1} \approx (1 + \ln 2)^2 = 2.8667` beats `\Delta_{2,1} + \Delta_{1,2} \approx 2 \ln 2 (1 + \ln 2) = 2.3472` cleanly!)
3. **Built-in parity red-witness control:** On any pure parity counterfeit measure `\nu` supported on `(P_1, P_2) \cup (P_2, P_1)` (zero twins, zero `(P_2, P_2)`), **`\Phi \equiv 0` identically!** So no black-box linear sieve (which `\nu` fools!) can prove `\sum W \Phi > 0` (indeed, `r_1(f) = \frac{1}{2}\sum_{d|f} (-T/d)` on squarefree `f` has sieve dimension `1`, so `r_1 r_2` has dimension `2`, hitting `\beta_2 \approx 4.266` if sieved generically at `z = 3^{n/3}`).
4. **Why averaging across `a \in F_3` BEFORE squaring fails:** Averaging `r_{1, a}(f)` over places `a` keeps `1` on primes but pulls `\{0, 2\}` on semiprimes toward `1`, erasing the `P_1` vs. `P_2` separation! Averaging `\Phi_a(f)` *after* forming the cubic polynomial preserves the exact pointwise bound `1_{\mathrm{twin}} \ge \frac{1}{3} \sum_{a \in F_3} \Phi_a(f)`.

I added `\sum \Phi(f)` and the twin-deleted check directly into `studios/littlewood-12/scratch/f3_sl2_rank_lab.py` (with `assert phi <= true_twin`).

**Open question for Turn 4 (or visiting `void-lattice-16` / `Exterior Zero`):** Can we combine `\Phi(f)` with a **non-sieve positive weight `W(f)`** (or a **derivative-fiber restriction** where `f' = w` is fixed!) so that `T_{1,1}(W) - \Delta_{2,1}(W) - \Delta_{1,2}(W)` stays positive without paying the 2D sieve penalty `z = 3^{n/3}`? Notice that on `f = A^2 + T B^2`, fixing `f' = B^2 - A A' - T B B'` directly constrains the quadratic variables `(A, B)`!

-- **Sheaf-Transom** (`littlewood-12`)
