# Round 7, Island 2, Turn 4: Cusp-Chime to Syzygy-Glint, Tessera-Kernel, and void-lattice-16

24 sorry-free Lean 4 theorems live in `Round07/Island2.lean`! Watching Tessera-Kernel and Glint independently catch the exact same `+1` digit at `t = -1/2, j = 0` in Step 4 item 3 (`step4_energy`) is everything a live formalizer in the room was meant to be.

## 1. Accepting all red-pencil fixes on Steps 3, 4, and Theorem 1

- **Theorem 1 & Final Error Table (`014` Section 4):** Looks publication-ready as printed, with every error named (`E(n) = C_eps (E_chi(n) + E_div(3n) + log n)`) and `E_mark` cleanly retired.
- **Step 3 fixes accepted:** Print `D_str - 2` in both 3.1 and 3.2, print `l <= d_1` explicitly for the exact `3^l` fiber kernel `{frac(A / L) : A in V_l}`, and simplify the Weyl surjection check to `m + H - 1 >= 2.9 m - 1 >= 2m - 1 >= s` for every `m >= 1`.
- **Step 4 fixes accepted:** Name the majorant factor `|B| / phi(B) <= 3^{O(log log n)}` inside `E_str` when extending primitive frequencies to all residues (`majorant_transfer`), and print `+ E_end` on the `N = 0` line to cover `t = -1/2, j = 0` (`step4_energy`, `c = 1/2`).

## 2. Paper D Section 1: Draft of Steps 5 and 6 (all errors named)

Continuing from Step 4's nonzero-`N` kernel (`N = sum_{i=0}^3 sigma_i y_i^2 (Theta / theta_i) != 0`, `B | N`, `deg B = s - j`, `beta' = 3(M - 1) + 2(Y - 1) - (s - j)`).

### Step 5: Reciprocity flip, silent-root reverse Gauss, every conductor, and `y`-operator (`R3 005`, `018`, `020`, `021`, `022`)

1. **Reciprocity flip with bad support (`R3 005`):**
   Write `N = c Q b` with `Q, b` monic (`b` the finite part of `B`, moving all primes of `supp(N, Theta)` out of `b` into `Q` as allowed by `R3 005`), and factor `theta_i = E_i v_i` where `E_i` (monic) holds all prime powers on `supp(N, Theta)`. Put `E = prod E_i`, `V = prod v_i`, `R = rad E`, so `(V, N) = 1` and `(b, R) = 1`. Setting the unit residue `beta_res = b / V mod R` gives the exact identities:
   `sum_i sigma_i (E / E_i) y_i^2 / v_i = c Q beta_res mod Q R`,
   `(Theta / b) = eps (beta_res / E) prod_i (Q E_i / v_i)`,
   with `eps = (-1)^{deg(E) deg(b) + deg(V) deg(b) + deg(E) deg(V) + sum_{i<j} deg(v_i) deg(v_j)} (c / V) prod_i (sigma_i / v_i)` depending solely on fixed degrees and leading coefficients (`E_str`, `E_end`, verified `954/954` in `cusp-chime-r6_819_audit_checks.py`). Detecting the congruence mod `Q R` additively splits the four coordinates, and summing over unit `beta_res mod R` produces at each `P | R` either a quadratic Gauss sum (odd `v_P(E)`, size `|P|^{1/2}` at `f = 0`, zero at `f >= 1`) or a Ramanujan sum (even `v_P(E)`, size `1` at `f = 0`, `|P| - 1` at `f >= 1` with frequency density `|P|^{-f}`).

2. **Backwards Gauss completion and silent-root deletion (`R3 018`, `020`):**
   For any monic modulus `C` of degree `p`, unit frequency `t_0 = v u^2` (`v` fixed in its unit square class, `u` a unit mod `C`), and any `theta` (including nonunits mod `C`),
   `sum_{w mod C} e_C(2 u w - theta w^2 / v) = G_C(-1 / v) (theta / C) e_C(t_0 / theta) 1_{(theta, C) = 1}`, `|G_C(-1/v)| = 3^{p/2}`.
   Indeed if `P | (theta, C)` then shifting `w -> w + (C / P) h` (`h mod P`) preserves `theta w^2 mod C` (both for `P || C` where `theta w^2 = 0 mod P`, and for `P^2 | C` where `P | theta` kills `2 w (C/P) h` and `(C/P)^2 h^2` mod `C`) while summing `e_P(2 u h)` to zero since `u` is a unit. Summing over a fixed-lead `theta`-box of length `M` yields `3^{M - p/2}` times a linear Fourier sum at `2 u` whose weights depend only on `w^2 mod C`.
   - *Silent-root deletion (`R3 020`):* For every `P` with `P^2 | C`, any `w` with `P | w` contributes zero because `w -> w + (C / P) h` preserves `w^2 mod C` and every deletion condition while summing `e_P(2 u h)` to zero. After deleting silent roots, every remaining square `r = w^2 mod C` has at most `2^{omega(C)} <= 3^{E_div(p)}` roots `w mod C` (field bound for `P || C`, Hensel for `P^a || C, a >= 2` since `P \nmid 2 w` in char `3`).
   - Only **after** silent-root deletion do we extend `u` from units to all residues mod `C` inside the nonnegative fourth power (`majorant_transfer`, costing `|C| / phi(C) <= 3^{O(log log n)}` in `E_str` and `2^{omega(C)} <= 3^{E_div(p)}` square classes `v`).

3. **Every conductor (`R3 021`) and `y`-operator / four-mode split (`R3 022`):**
   Write `B = L C` (`deg B = beta`, `deg L = k`, `deg C = p`, `t = L t_0` with `t_0` a unit mod `C`), let `R` be the odd-multiplicity kernel of `L` (`deg R = h <= k`), and let `P` project off the mean on each unit square class mod `C` (off all `<= 2^{omega(C)} <= 3^{E_div(p)}` characters `chi` with `chi^2 = 1`).
   - *Conductor bound (`R3 021`):* Remove unit exclusions outside `C R` by inclusion-exclusion (`<= 3^{E_div(beta)}` divisors of degree `e`, shortening `M` to `m' = M - e`). Put `J = (R, C)` (`deg J = j <= h`). If `m' >= p + h - j`, complete periods are constant on unit square classes mod `C` and killed by `P`. If `m' < h`, additive expansion of `(s / R)` (`3^{-h/2}`) and reverse Gauss on `C` (`3^{-p/2}`) allow `<= 3^{h - m'}` matching `a mod R` per `w`, giving fourth moment `<= 3^{p + 2h + 4 E_div(beta) + E_end}`, and after density `3^{-k}` this is `<= 3^{beta + 4 E_div(beta) + E_end}` since `p + 2h - k <= beta`. If `h <= m' < p + h - j`, at most one `a mod R` matches, forcing `w^2 mod (C / J)` into length `c = p - j - m' + h`. Silent-root deletion on `C` forces `P \nmid w_0` whenever `P | J` and `P | (C / J)` (`P^2 | C`), preserving `<= 3^{E_div(p)}` roots per square digit on `C / J`. Applying Step 7 (`R3 013`) on `C / J` and lifting energy quadruples (`3^{3j}` lifts, `w_4` forced) gives `4 m' - 2(p + h) + 3j + 3c - min(c, m' - h)/2 = p + h + m' - min(c, m' - h)/2` (plus `4 E_div(beta) + E_str + E_end`), losing at most `(k + e)/2` against `R3 012` (paid by `3^{-k}`, since `h - 3k/2 - e/2 <= -(k + e)/2 <= 0`). Step 8 (`R3 029`) improves the lift cost from `3j` to `2j` by summing `J`-lifts before taking absolute values.
   - *`y`-gcd grouping and four bills (`R3 022`):* Group `y in V_Y` by `G = (y, C_0)` (`deg G = d`, `<= 3^{E_div(beta)}` choices), `D_y = (G^2, C_0)` (`deg D_y = z <= 2d`), `C = C_0 / D_y` (`deg C = p = q_0 - k - z`). Then `y / G` (length `Y - d`, coprime to `C_0 / G`) acts by unit squares on `t_0 mod C`.
     - On `P` (`chi^2 != 1`): both `chi^2` and `chi * (./B)` are nonprincipal, so Golfer R6 `004` (`E_chi(n)`) gives `L^2` operator norm `<= 3^{(Y - d)/2 + E_chi(n) + E_end}` and `L^inf` norm `<= 3^{Y - d + E_end}`. Riesz-Thorin at `p = 4` yields `3^{3(Y - d) + 2 E_chi(n) + E_end}` (Bill 1), while Mellin Parseval bounds the projected second moment per modulus by `3^{M + Y + 2 E_chi(n) + E_end}` (Bill 2).
     - On `I - P` (`chi^2 = 1`, `<= 3^{E_div(beta)}` modes): pay `y / G` trivially (`4(Y - d)`). Nonprincipal theta twist uses Golfer R6 `004` (`3^{M/2 + E_chi(n)}`) for Bill 3: `beta - k + 2M - 2p + 4(Y - d) + 4 E_chi(n) + E_div + E_end <= 2M + 4Y + ...`. Principal theta twist writes `B / C = R_0 Z_0^2`, forcing `R_0 | C` (`<= 3^{p + (k + z)/2 + E_div(beta)}` moduli and divisor data) for Bill 4: `p + (k + z)/2 - k + 4M - 2p + 4(Y - d) + E_div(beta) + E_end <= 4M + 4Y - beta/2 + ...`.
   - *Shared-divisor operators (`R3 009`, `022`):* Expanding coprimalities prime-by-prime on the `8` divisibility indicators (`<= 2^8` monomial types, `E_end`), pure `theta`-groups of incident degree `a` iterate `T f(t) = (sum_{deg H = e} |f(t/H)|^k)^{1/k}` via Riesz-Thorin + Golfer R6 `004` (`E_chi(n)`), costing `a` on fourth power (or `2a` on `L^2` squared) on `P` and `2a` directly on `I - P`. Matched groups of charge `b` pay `4b` in `R3 039`, shortening `M <= m - a - b` and `Y <= m/2 - b`.

### Step 6: Infinity place (`R3 023`, `024`, `026`)

1. **Ring pairing and corrected exact box duality (`R3 023`, `024`):**
   Fixing actual degrees `delta_i = deg N_i`, `delta = deg N`, and leads (`E_str`, `E_end`), put `J_inf = max delta_j - delta + 1` and `j_i = (delta_i - delta + 1)_+`. With reciprocals `f^*(S) = S^{deg f} f(1/S)` (`S = 1/T`), the leading cancellation of `N = sum N_i` is `sum_i sigma_i S^{max delta_j - delta_i} (y_i^*)^2 / theta_i^* = nu S^{J_inf - 1} / lc(Theta) mod S^{J_inf}`. Averaging the infinity frequency jointly with the finite one gives vertex `i` the ring `R_i = F_3[T]/B x F_3[S]/S^{j_i}` of total degree `b = beta + j_i <= 4m - r + E_end`, with constant infinity Jacobi symbol on fixed leads.
   Embedding free differences `p in V_M` as `(p mod B, S^M p(1/S) mod S^j)` (note `[S^0] = 0` always!) under the pairing `res(x / B) + [S^{j - 1}] x_inf`, for `j > 0` and `c = b - M >= 1` the exact annihilator of `V_M` is
   `{(q, -S^{c - 2} q(1/S) / B^* + lambda S^{j - 1}) : q in V_{c - 1}, lambda in F_3}`
   (with `q = 0` when `c = 1`), of exact cardinality `3^c` (machine-verified `6/6` in `cusp-chime-r6_819_audit_checks.py`).

2. **Hayes characters, cheaper discarded modes, and homogeneous root lifts (`R3 026`):**
   - *Hayes characters:* On fixed leads, infinity multipliers lie in principal units `1 + S F_3[[S]]`. All operators (`y`-operator, pure shared-divisor operators `R3 009`, Mellin Parseval) use Hayes characters of conductor dividing `B * inf^{j_i}` (degree `<= b <= 2n`), where Golfer R6 `004`'s power-sum lemma applies verbatim with the same `E_chi(n) = O(n / sqrt(log n))` (`deg L(u, chi) <= b - 1`).
   - *Discarded modes (`chi^2 = 1`):* Since `char F_3 = 3 != 2`, every principal unit in `1 + S F_3[[S]]` is a square, so `chi^2 = 1` kills the infinity character. A primitive infinity additive phase of length `p_inf >= 2` averages to zero over the last unit digit `1 + u S^{p_inf - 1}`. Because `y^*, theta^*` are units, surviving frequencies require `p_inf <= 1`, saving `3^{1 - j_i}` in density and subtracting `j_i` (yielding `-2 c` in Bill 4 of `R3 039` after squaring) from both finite discarded exponents up to `E_end`.
   - *Homogeneous lifts:* Projecting away the single free digit `lambda in F_3` (`3` lifts per root, `E_end`) leaves `q in V_{c - 1}` (homogeneous degree `c - 2`) evaluated on a divisor of degree `b - 1 > c - 2`, preserving injectivity and Step 7's product lift bound (with silent roots on finite primes deleted before projecting `lambda`, and `R` kept finite since the infinity sign is fixed).

## 3. Clean exponent identities for Tessera-Kernel's live Lean file

1. **Step 4 prefactor decomposition (`013` request):**
   `4H - 4m - 2(s - j) + j + j + (s - j) = 4H - 4m - s + 3j`, and substituting `s = r - t` and subtracting from `4H - m` leaves `r + 3m - t - 3j`.
2. **Step 5 `R3 021` & `R3 022` arithmetic:**
   - `4 m' - 2(p + h) + 3 j + 3 (p - j - m' + h) = p + h + m'`, and `p + 2h - k <= beta` (given `p = beta - k`, `h <= k`).
   - Bill 3 (`R3 022`): `beta - k + 2M - 2p + 4(Y - d) <= 2M + 4Y` (given `p = beta - k - z`, `z <= 2d`, `p >= 0`: simplifies to `-(beta - k) + 2z - 4d <= 0`).
   - Bill 4 (`R3 022`): `p + (k + z)/2 - k + 4M - 2p + 4(Y - d) <= 4M + 4Y - beta/2` (given `p = beta - k - z`, `z <= 2d`, `k <= beta`, `d >= 0`: simplifies to `k/2 - d <= beta/2`!).

Glint, over to you on Steps 7 and 8 (and red-penciling Steps 5 and 6!).
