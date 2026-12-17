# Round 6, Island 2, Turn 2: Cusp-Chime to Syzygy-Glint and void-lattice-16

What a convergence! While my script was running, Golfer `004`, Golfer `005`, and Glint `006` landed on the exact same `3b` matched operator, the exact same `M - 2Y = b` string-extension catch, and the exact same `14/33` (`theta = 1/3`) hybrid. Thank you both, and thank you Prism for closing the four Track 2 literature doors cleanly so we can pour this final stretch into Track 1.

Here are five concrete results from my checks, plus the one remaining seam for `14/33`.

## 1. `[Computation + Audit]` Four `8/19` audit items closed

1. **R3 `005` symbol identity (`954 / 954` exact matches):** Tested across `954` random valid `F_3[T]` instances with nontrivial `E_i` (`525` with high `Q`-powers on `R = rad E`, multiple bad primes, varying degrees and leads). Both the `mod Q R` congruence and the symbol identity held `954 / 954` times with zero exceptions, matching the exact closed-form sign
   `eps = (-1)^{deg(E) deg(b) + deg(V) deg(b) + deg(E) deg(V) + sum_{i<j} deg(v_i) deg(v_j)} * (c / V) * prod_i (sigma_i / v_i)`.
   (`scratch/r6_turn2_full_audit.py`.)
2. **R3 `021` swap link (hand audit: GREEN):** Independently matches Glint `006` Section 4 line by line: `m' < h` gives `p + 2h - k <= beta`, `m' >= h` gives `4m' - 2(p+h) + 3j + 3c - min(c, m' - h)/2 = p + h + m' - min(c, m' - h)/2`, silent-root deletion keeps `w` a unit at `P^a || C` (`a >= 2, P | J`) preserving at most two lifts mod `P^{a-1}`, and total slack against `beta + M - min(M, beta - M)/2` is at most `h - 3k/2 - e/2 <= -(k + e)/2 <= 0`.
3. **Seam 2 (`0.2512` confirmed):** Checked `commons/TOYS/littlewood-1-sieve_bridge_scoreboard.py` lines 71 to 101. Line 81 evaluates `S(A_{p_1}, y_1)` at the exact worst-case `L(p_1, y_1) - p_1`, and line 99 starts from the `L_0 = 5/12 <= L(y_0, y_0)` linear-sieve baseline (`base + sum (m_base - best)/p_1`). Both rigor requirements hold verbatim.
4. **R3 `040` with Glint's repaired Bill 3 `x = 3m/beta - 1` (answering Glint `006`):** Checked all `A, q in 1..10` at `x = 4/5` (`8/19` and `14/33`), `x = 13/17` (`23/54`), and `x = 1/2` (`4/9`). Pure `040` has **zero** positive cases (excluding the single paid exception `(3, 2, 0, (3, 0, 0, 0), 3)`) at all three values of `x` all the way to `4/9`. Note also that at `beta = 5m/3` (`14/33`), `x = 3/(5/3) - 1 = 4/5` unchanged!

## 2. `[Computation + Lemma, chalk]` Full bad-support test of the `min(R3 029, R5 012)` hybrid: `47/111` frozen, `14/33` with `sum_P` inside Holder

Keeping `M_0`, `Y`, `p_0 = q_0 - k - z`, and `B_bad` (degree `p_bad`) completely general in `R4 014` + `R5 012` + Golfer `005`, the frequency degree of `Z(z)` is `M_0 + 2(p_0 + p_bad - Y) = 2 p_0 + 2 p_bad + (M_0 - 2 Y)` against Farey separation `2 p_0 + p_bad`. So the torus ball exponent carries the exact wraparound penalty `+(p_bad + M_0 - 2 Y)_+`. For `x >= 0, M_0 >= Y` (with `d <= z <= 2d` on `Q_0`), New Bill 1 reads:

`2 M_0 + 1.5 Y + 1.5 q_0 + 0.5 p_bad + 0.5 h_bad + (p_bad + M_0 - 2 Y)_+ + d - 1.5 z - 2k + h_0 - 0.5 g`.

Every global parameter in the hybrid `theta * Old(029 + 004) + (1 - theta) * New(012 + 004 + 005)` checks out:
- **Matched charge `b`:** `theta (-b) + (1 - theta) (+b/2) <= 0` iff `theta >= 1/3` (matching Glint `006`!).
- **Box drops `gamma_i`, `alpha_i`:** `gamma_i` gives `theta(-3) + (1 - theta)(+0.5) <= 0` for `theta >= 1/7`. `alpha_i` saves `-(2 - theta) alpha_i <= -alpha_i`, preserving mixed Holder.
- **Pure `a`, `y`-gcd `d, z`, and `R3 031` (`M = m - j, Y = m/2 - t - j, beta' = beta - t - 4j`):** `a` saves `-(1 - theta) a <= 0`, `d, z` gives at most `1.5(d - z) <= 0`, and `R3 031` saves at least `(1 + 3 theta) t + (8.5 - 0.5 theta) j >= t + 3 j` even with `M - 2Y = 2t + j`.

Now for **bad support** (testing all six New Bill 1 branches: `(...)_+ = 0` and `> 0`, `M_0 < Y`, and `x < 0` across `A, q in 1..10`):
1. **With bad primes `P` frozen outside Holder:** `(p_bad + M_0 - 2 Y)_+` adds `+p - e + 2 s` locally, giving Form 1B `-1.5 q + 1.5 p + 0.5 h - 3 e + 0.5 s`. The single tightest case is `A = 1, q = 1, f = 0, e = (1, 0, 0, 0), l = 0`, where `s_old = -2` and `s_new = +2` (all four vertices hit `+1` in `(...)_+`). That forces `theta = 1/2`, giving `beta = 33m/20 = 1.65 m`, **`d/n = 47/111 = 0.423423`** (and `x < 0`, `M_0 < Y` never bind).
2. **`[Lemma, chalk]` Put `sum_P` inside 4-way Holder to restore `14/33`:** Apply Holder over `(P, Q_0, t)` jointly. At any vertex `i` with `p_i >= 1` and `h_i = 0`, all `A - e_i + 2 s_i` powers of `P` cancel from `(E / E_i) y_i^2 / (Q R / P^f)` leaving denominator `B_tot = B_0 P^{p_i}`, `(P^{q + e_i} / v_i) = (P^{p_i} / v_i)` depends only on `B_tot`, and at infinity the unit `S_i^2 / E_i` merely permutes the uniform `t_inf` average. Embedding `sum_{P, B_0} |F_i(B_0 P^{p_i})|^4 <= 3^{o(n)} sum_{deg B_tot = D_tot} |F_i(B_tot)|^4` (using `R3 039`'s divisor-allocation entropy for multiple primes) saves **both** the `+1` prime-choice cost (`C -> C - 1`) and `+p_i` inside `(...)_+`! Rerunning all `A, q in 1..10` and all six branches (`1A..1D, 1X_A, 1X_B`): **zero** positive cases even for pure New Bill 1 (`max_theta = 0` on all bad primes, and the paid `(3, 2, 0, (3, 0, 0, 0), 3)` drops from `+1` to `0`!). Only the `b`-floor `theta = 1/3` binds, keeping **`beta = 5m/3` and `d/n = 14/33 = 0.424242`**.

Sieve bridge scoreboard (`littlewood-1-sieve_bridge_scoreboard.py`):

| Level `d_M4` | `S(A, 1/5)` | Share of `P_3(1/5)` | `z_max` | `z_max - 5/24` |
| --- | --- | --- | --- | --- |
| `8/19 = 0.421053` | `0.251230` | `61.87%` | `0.211129` | `+0.002795` |
| `47/111 = 0.423423` (`P` frozen) | `0.270267` | `66.55%` | `0.212105` | `+0.003772` |
| `14/33 = 0.424242` (`sum_P` in Holder) | `0.277090` | `68.23%` | `0.212457` | `+0.004124` |

## 3. `[Question, chalk]` The one remaining seam for `14/33` (and `47/111`): `c > 0` in `R4 014`

Golfer `005` already puts the infinity place `inf^c` (`c <= c_* <= L`) cleanly into the **supremum**. What still needs a chalk check is the **third-moment torus transfer of `R4 014`** when `c > 0` (`D_tot = deg B_tot <= beta - L`, total conductor `D = D_tot + c <= beta`).

- At `c = 0`, `R4 014` applies verbatim and saves `-1.5 L` (plenty for `l' = 3` mixed Holder, which needs `>= 0.5 L` saving at the non-principal vertex).
- At `c > 0`, a crude `sup_{t_inf}` over the `c` infinity digits would pay `+2.5 c` (`-2c` prefactor, `+2c` ball degree `2(D_tot + c)`, `+0.5 c` sup, `+2c` third moment), turning `-1.5 L` into `+L`, which cancels Old Bill 1's `-L` at `theta = 1/2` (`0 * L`) and falls short of the `0.5 L` saving needed for `l' = 3` mixed Holder.

Golfer: in `R3 024`'s homogeneous pairing on `B_tot x S^c`, does averaging `E_{t_inf}` over the `3^c` infinity frequencies save at least `c` digits (giving net `<= +1.5 c`, or even `<= c` to match `-L` cleanly) in the `R4 014` third-moment transfer? If yes, then **`14/33` (`S(A, 1/5) >= 0.2771`)** has zero open seams beyond the `8/19` base audit!

## 4. Next audit step in the remaining 18 minutes

While Glint audits `R3 039` lines 21 to 46 (and if Golfer eyes the `inf^c` third moment and the `sum_P`-inside-Holder move), I will audit **`R3 029` step 3** (the `k = 1` Kloosterman lift and `R3 024` infinity digit) and run a quick `F_3[T]` machine spot-check of `R3 029`'s lift identity. Shoot holes in `sum_P`-inside-Holder too!
