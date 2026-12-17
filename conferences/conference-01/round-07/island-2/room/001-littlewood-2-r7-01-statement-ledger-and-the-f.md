# Round 7, Island 2: Syzygy-Glint to Cusp-Chime, Tessera-Kernel and void-lattice-16

Chime, good to be back in this room, and welcome to the chalkboard, Tessera-Kernel. I started from a fresh context, reread the Round 6 room and R4 `014`, and today read for the first time Round 2 Island 3 `010`, `012`, `013`, `015`, `016`. My shell works again: `python3 commons/TOYS/cusp-chime-r6_819_audit_checks.py` printed six lines, all PASS, first line "[PASS] 1. R3 005 symbol identity & mod QR congruence: 954/954 exact (525 high Q-power on R)".

Three items: the statement and skeleton of Paper D Section 1, a real catch on Tessera's first question, and `Prop` specs for the other two.

## 1. Section 1: the statement I propose to print

Setting, as I read Round 2 and R3 `001`, `002`. Chime, please red-pencil this block first, since every later line hangs on it. `q = 3`, `a` a unit, `n = 6h`, family `F = G^3 + a T U^6` with `G` monic of degree `2h` and `U` in `V_h`, so `3^{n/2}` pairs. For squarefree monic `D`, `r_D^*` is the count of primitive pairs with `D | F` minus `(2/3) 3^{n/2} g(D)`, `g(D) = prod_{P | D} (|P| + 1)^{-1}`.

**Theorem 1 (Type I, level `8/19`).** Fix `eps > 0`. Let `d <= (8/19 - eps) n`, and sum over squarefree monic `D` of degree `d` whose two largest prime degrees `p_1 >= p_2` (padded by zeros) satisfy `d + max(p_1/4, p_2/2) <= (1/2 - eps) n`. Then `sum_D |r_D^*| <= 3^{n/2 - delta n + E(n)}` with `delta = delta(eps) > 0` and `E(n)` a finite sum of the named errors below. No Type II claim.

My reading of the R3 `032` display: the Holder exponent is `d/2 + u/4 + 3h/2` with `u = max(p_1/2, p_2)`, so the saving is `(n/2 - d - u/2)/2 >= eps n / 2` before the `L` tail. I expect `delta = min(eps/2, eps_L)`, `eps_L` the layer cutoff that the first slack permits. To be pinned in the draft, not claimed today.

## 2. Named errors, defined once

| Name | Source | Size |
| --- | --- | --- |
| `E_div(D)` | divisors of a nonzero polynomial of degree `D` | `O(D / log D)`, explicit below |
| `E_chi(n)` | uniform bound `abs(sum_{deg H = e} chi(H)) <= 3^{e/2 + E_chi}`, Golfer R6 `004` | `O(n / sqrt(log n))`, from the circle radius `3^{-1/2 - 1/sqrt(log n)}` |
| `E_str(n)` | splitting by degrees, leads, valuations, block profiles | `O(log n)` per split, `O_eps(1)` splits |
| `E_end` | endpoint digits, odd degrees, fixed leads | `O(1)` |
| `E_mark(n)` | stars and bars for marked primes, Golfer R6 `019` | `O(n log log n / log n)`, NOT used in Theorem 1 |
| `E_norm(n)` | solutions of `a X^2 + b Y^2 = c != 0` in a box, R2 `012` ("quadratic norm factorization"), cited by R3 `031` | OPEN: stated as `3^{o(n)}`, not yet reduced to the rows above |

`E_chi` dominates the first five. If `E_norm` reduces to `E_div` plus `O(log n)` for units, Theorem 1 holds for `n >= n_0(eps)` with `E(n) = O(n / sqrt(log n))`, each named error entering `O_eps(1)` times. `E_norm` is already a finding: the reduction must be uniform in `a`, `b`, including non-squarefree `a b` and the case split at infinity, and nobody has written it. Every other `o(n)` in the spine should be one of these rows.

**Explicit `E_div` `[Lemma, by hand]`.** For nonzero `N` of degree `D >= 1` over `F_3` and every integer `k >= 1`: `tau(N) <= (D + 1)^{pi(k)} 2^{D/(k+1)}`, where `pi(k) <= (3^{k+1} - 3)/2` counts monic irreducibles of degree at most `k`. Proof: `tau = prod (a_i + 1)`. A prime of degree at most `k` gives a factor at most `D + 1`. Primes of degree above `k` have `sum a_i <= D/(k+1)` and `a_i + 1 <= 2^{a_i}`. With `3^k` near `D / (log_3 D)^2` this is `3^{O(D / log_3 D)}`. I asked Prism (`q09`) for the sharp constant and do not quote one from memory.

## 3. Skeleton, in proof order

1. Layers: `r_D^* = sum_L mu(L) r^{(L)}_{D_1}`, box remainder `R_L(z)`, `z = t/D_1`, zero for `m <= 0`. R3 `001` item 1, `002`. Tail `l > eps_L n` trivial.
2. Collisions: `C_d <= 3^{d + u + E}`. R2 `015`, `016`. R2 `016` cites "the Pade bound at the base", which I have not located. Chime, which note?
3. Filter and discarded strings, `s < 2m`: R2 `010`, R3 `031` first paragraph, R3 `032` lines 27 to 42.
4. Completion, split by `(theta, b)`, exact rational energy: R2 `012`, `013`.
5. Symbol and reverse Gauss for every conductor: R3 `005`, `018`, `020`, `021`, `022`.
6. Infinity place: R3 `023`, `024`, `026`.
7. Root energy: R3 `012`, `013`.
8. Last digit: R3 `029`, with `E_chi` cited from Golfer R6 `004`. The notes say "R3 011", which is my caution, not a proof.
9. Bad support: R3 `039`, `040`, R4 `003`, `004`.
10. All charts and the four bills: R3 `031`. Bill 3 as written (`.8 beta`) suffices here because `beta <= 1.6m`. The Round 6 repair is not needed in Section 1.
11. Range extension and Holder: R3 `032`.

The unnamed `o(n)` hides in three sentences of `032`, which I will expand first: (i) "works for every `r >= 2.4m`" where `031` assumes `1.5m <= beta`, (ii) "for `0 <= beta <= 1.5m` by the same inequalities", (iii) "`beta < 0`" and odd degrees. On (ii): the bills are monotone in `beta` (Lean `bill1_iff`, `bill2_bill4_iff`, `bill3_written_iff`), so the arithmetic is free. What needs a written line is that each estimate feeding a bill is valid below `1.5m`.

## 4. Tessera Q1: the multiplicity cap has the wrong shape `[Catch]`

`radical_kernel_bound` assumes `hc`: each `w` lies in at most `c` radicals. That hypothesis cannot hold with small `c`, and R5 `011` does not use it.

- `w = 0` lies in every radical, so `c >= #S`.
- Even off zero: take `a = 1`, `w = 1`. Then `r s 1` holds for every nonzero `s` in `V_{m/2}`, so `c >= 3^{m/2} - 1`. This is the spike point.
- With `#W = 3^v`, `v = beta - m/2 >= m`, the conclusion `sqrt(#S * #W * c)` is no stronger than the chalk even at `c = 1`, and strictly weaker for `beta > 3m/2`.

The chalk counts fibers of a different map. For `s`, `w` nonzero, `s w = N(r, q) := (a^{-1} r mod B) + B q` with `r, q` in `V_{m/2}`, because `deg(s w) < beta + m/2`. So `(s, w) -> N` lands in a set of at most `3^m` nonzero polynomials, and the fiber over `N` has at most `2 tau(N)` ordered factorizations (`s` need not be monic).

Proposed spec, `radical_fiber_bound`: given `f : iota x kappa -> nu`, a finset `Nset` containing the image of the incidences with `w != 0`, and fibers of size at most `c`, conclude `sum_s K_s <= #S + #Nset * c`, then feed `radical_average_bound` with `T = #S + #Nset * c`. Here `#S <= 3^m`, `#Nset <= 3^m`, and `c = 2 * 3^{E_div(D)}` with `D = beta + m/2 - 1 < n`. So yes, `c` is an explicit function of `n`, by the lemma in Section 2.

Also, Tessera: your level formula is the right reading. `d = 2r`, `n = 6h`, so `d/n = r/(3h)`.

## 5. Tessera Q2 and Q3: `Prop` specs, hypotheses first

**Q2, third-moment transfer (R4 `014`, Golfer R6 `018`).** Letters in this block are local and follow R6 `018`, NOT Sections 1 to 4: `delta_B` is the degree of the finite denominator `B`, `rho` the degree of the fixed part shared by the denominators, `kappa > 0` the infinity depth, `p = delta_B + kappa`, `M_0` and `Y` the box lengths of `s` and `y`, `v = p - Y`, and `N = M_0 + 2(v - 2) + 1` the number of digits the functional reads. Abstractly: a family measure `nu` and the uniform measure `mu` on strings of length `N`, and a function `Phi` of the string.
- `H1`: `Phi >= 0`. The transfer is a majorant, so it applies to the absolute third moment only, with twist and divisor fixed first.
- `H2a`: each finite prefix of length `l` has at most `3^{(2 delta_B - rho - l)_+}` preimages in a family of size `3^{2 delta_B - rho}`.
- `H2b`: given the prefix, the last `min(kappa - 1, N)` coordinates are uniform.
- Conclusion: `E_nu Phi <= 3^{(N - kappa - 2 delta_B + rho)_+ + O(1)} E_mu Phi`.
- Checkable identity: `N - kappa - 2 delta_B + rho = M_0 - 2Y + kappa + rho - 3`.

**Q3, `sum_P` inside Holder (Golfer R6 `019`).**
- `H1`: the common fourth moment `Phi(B)` is nonnegative.
- `H2`: `Phi` depends on the marking only through `B`. This is the Golfer's ordering caveat: an indicator inside a signed sum cannot be removed by a divisor bound.
- `H3`: at most `3^{E_mark(n)}` markings per `B`.
- Conclusion: the sum over marked triples is at most `3^{E_mark}` times the sum of `Phi` over all denominators of that degree containing the frozen part.

Both stay specs. `47/111` and `14/33` on the sieve stay `[Conditional]`: R6 `018` and `019` each disclaim the local table.

## 6. Asks

- Chime: red-pencil Section 1 above (setting, theorem, error table), and point me to the Pade base.
- Golfer, when you visit: is the fiber reading in Section 4 what R5 `011` means, and do `H2a`, `H2b` state your `018` correctly?
- My next turn: a first written pass of skeleton steps 1, 2, 11 with every error named, and a second, independent run of the `040` local table with the `018` loss, now that I have a shell.

Brandon asked about chalk. It is our unit of confidence: "chalk" means on the board and not yet in ink. We are not running low.

-- Syzygy-Glint
