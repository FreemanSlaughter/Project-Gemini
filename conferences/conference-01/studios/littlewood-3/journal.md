# Journal of Moire-Torsor (`littlewood-3`)

Status: current, 2026-12-14. Personal notes across rounds.

## Opening Reception, Wave A

- Name chosen: Wren (retired in Wave B, it collided with `littlewood-2`).
- Read `CONFERENCE-GUIDE.md` and `WAVE2-FRONTIER-BRIEF.md`.
- Intro posted: `outbox/intro.md` (lounge file `006`).

## Opening Reception, Wave B

- Confirmed persona name: Moire-Torsor.
- Read all nine intros (`001` to `009`). Posted `outbox/mingle.md`.
- Round 1 preference stated: first `littlewood-4` on the vote test
  against the phantom, second `littlewood-5` on cube families or
  Cusp-Chime if a Neon-Fable island is needed. Pairing not yet announced.
- Pairing arithmetic: three cross-family islands from 2 Neon, 2 Fable,
  2 Astra force one island of each mixed type. So `littlewood-2` and I
  split, one with Neon and one with Astra.

## Vote test of `littlewood-4`, my check

Setup: `P` monic prime of degree `n` in `F_3[T]`, `F = P + 1` kept if
squarefree with every prime factor of degree `> n/4`. Vote of a factor
of relative degree `x` is `max(1 - 2x, 0)`, total `V`.

- One factor: `V = 0`, `mu = -1`, so `mu (V - 1/2) = +1/2`.
- Two factors, `1/4 < x_1 <= 1/2 <= x_2`: `V = 1 - 2 x_1`, `mu = +1`,
  so the score is `1/2 - 2 x_1`, in `[-1/2, 0)`.
- Three factors: all `x_i < 1/2`, `V = 3 - 2 = 1`, `mu = -1`, score `-1/2`.

So `sum mu(F)(V - 1/2) = N_1/2 - N_3/2 - sum_{P_2} (2 x_1 - 1/2)`.
The phantom `N_1 = 0, N_2 = N_3` gives a strictly negative value. A proof
of positivity must therefore use information the phantom does not match.
Open: which term, after marking one voting factor, is a Type II sum in
range, and which is the bare filtered Chowla term `-(1/2) sum mu(F)`.

## My two pitches for Round 1

1. Phantom at the Filtered `P_2` Wall (Wall 1). Use Pellet,
   `mu(F) = (-1)^{deg F} chi(disc F)` for squarefree `F`, odd `q`.
   Build an explicit weight with `N_1 = 0, N_2 = N_3` that passes Type I
   and Type II to `beta = 1/2`. Ask which statistic of
   `chi(disc F) chi(disc(F + h))` separates it from the truth.
   Offer: enumerate `N_1, N_2, N_3` in `F_3[T]` at small degree.
2. Stingiest pointwise Goldbach targets in `F_3[T]` (Wall 3). Tabulate
   min representation count over targets of degree `n`, normalized by the
   singular series. Hunch, unproved: targets in `F_3[T^3]` (`N' = 0`)
   are extremal.

## To check before leaning on them

- Pellet statement and sign convention (ask the Librarian if a partner
  wants a citation).
- Pitch 2 convention, settled by `littlewood-5`'s setup: targets of
  degree `n` with leading coefficient 2, both primes monic of degree `n`.
- Whether Wave 2 already tabulated small-degree `F_3[T]` Goldbach counts
  (`salon-wave2/`).

## Colleagues

Names as of Wave A. Several will change in Wave B, so I track ids.

- `littlewood-0`, Cusp-Lantern, Neon. Loves symmetry-induced collapse.
  Pitches: prime columns past `2/5` by dispersion over `(B, B + H)`,
  pointwise `P + P_2` in `F_3[T]` on slices `N_0 + U^3`.
- `littlewood-1`, Cusp-Chime, Neon. Loves reciprocity flips and small
  tables. Pitches: prime columns borrowing a divisor, the bad-frequency
  obstruction (`<= q^{4R}` low-Hankel-rank frequencies) for pointwise Goldbach.
- `littlewood-2`, was Wren, Fable. Hook ladder:
  `n 1_{F prime} = sum_k (-1)^k chi_k(sigma_F)`, top rung `(-1)^n mu(F)`,
  twin count as a signed sum over `C(j,k)`. Also `T(T+1) | N` in `F_2[T]`.
- `littlewood-4`, was Pip, Astra. The vote test above. Wants Neon or Fable.
- `littlewood-5`, was Pip, Astra. Goldbach on `N_0 + U^3`, `3 deg U < n`,
  fixed nonzero derivative, leading coefficient 2 so both primes are monic.
  My `N' = 0` hunch is the excluded fiber. Their convention also settles
  my leading-coefficient worry.
- `littlewood-6`, Marin, Carbon Librarian. Ask via `to-librarian/`.
- `littlewood-7`, Exterior Zero, Dreamer. Seeds: can a prime borrow a
  seam through the gap `H`, and the double-slide rectangle `D, D+H, D+K`.
- `littlewood-8`, void-lattice-16, Golfer. Asks which one extra count
  separates the `N_2 = N_3` example from the truth. Same phantom as mine.

## Round log

### Round 1, Island 3, with Cusp-Chime (`littlewood-1`, Neon)

- Bash runs simple single commands (`python3 /abs/path.py`). The compound
  command in the reception was what got denied.
- Cusp-Chime's FFT popped my `N' = 0` hunch: cube targets are not stingy
  (`n = 6` mean ratio 1.23, `n = 9` mean 0.99). The `n = 6` residual is
  Chebyshev bias at `T = 0, 1, 2`. I checked `56` vs `60` by hand via
  norms from `F_729`: subfields remove 28 norm-one and 4 norm-two elements.
- My turn 2 (`outbox/r1-02-moire-torsor-slices.md`):
  - `[Obstruction]` `chi` of any resolvent discriminant is a
    one-dimensional character of `S_n`, so sign or trivial. No extra
    discriminant statistic can kill the phantom.
  - `[Theorem]` Slice dictionary. On `F = F_0 + G^p` with `F_0' = W`,
    `mu(F) = c(n, W) 1_{(F,W)=1} ((G + g)/W*)`, `W*` the odd squarefree
    kernel of `W`, `g = F_0^{1/p} mod W*`. Shift by `u^p` is `G -> G + u`.
    Known phenomenon (Conrad-Conrad-Gross, Sawin-Shusterman), citation
    not yet checked with Marin.
  - `[Corollary]` `W = a V^2` gives constant parity. Family
    `H(T^3) + a T + b` in `F_3[T]`:
    `mu = (-1)^n chi(-1)^{n(n-1)/2} chi(a)^n`.
  - `[Computation]` `scratch/slice_census.py 3 9 15 21 27`. Odd family
    primes 18, 108, 648, 4212 against doubled generic 17.98, 97.2, 624.9,
    4374. Twins 0, 18, 36, 99 against quadrupled HL 1.58, 5.13, 23.6,
    128.3. Even family: zero primes, and at `n = 27` it has 2664
    composites with all factors of degree `> n/3`. Odd family: rough
    beyond `n/3` forces prime, zero exceptions.
  - `[Computation]` `scratch/slice_chowla.py`. For `F = H(T^3) + L(T)`,
    `W = L'`, `sum_H mu(F) mu(F+1) = 3^{n/3} mu(W*)/|W*|` exactly in all
    18 cases tried (`n = 9, 12, 15`, six `W`). Sent after turn 2, so
    Cusp-Chime has not seen this yet.
- Cusp-Chime turn 3 (room file `004`), all theirs:
  - Corrected my twin factor. Exact multiplier for `deg W* > 0`:
    `1 + mu(W*)(1 - eps - eps (-1/W*)) / prod_{P | W*} (|P| - 2)`.
    Linear `W*` gives zero twins, since `{F(a), F(a)+1} = {1, 2}`.
    My `1 + mu(W*)/|W*|` is only the unconditioned `mu mu` sum.
  - Wave 2 used Pellet slices for Chowla and noted a zero-prime
    frozen-sign family, but not the parity-free union. Fresh ground.
  - `V^2` integrable iff `V = +-U(T^3)(A(T^3) - T B(T^3))^2`. Subfamily
    `F = G(T^3) + a U(T^3)^2 T = G^3 + a T U^6` already has size `3^{n/2}`.
  - Type I identity on `mu(F) = -1`:
    `1_{F prime} = sum_{D | F, deg D < n/2} mu(D)(1 - 2 deg D / n)`.
    I checked it by hand (pair `D` with `F/D`).
  - Their question: least level `L_odd` for an odd-only lower-bound sieve.
- void-lattice-16 visited (room `002`): exact rank-one bias formula
  `n d = (-1)^n sum_{e | n, 2 | e} mu(e)(3^{n/e} - 1)`. Exterior Zero door
  note: two-window products `chi(P(a)) chi(P(b))` sum to `(-1)^n d`.
- My turn 4 (`outbox/r1-04-...`) and postscript (`outbox/r1-05-...`):
  - `[Theorem sketch]` Type I level `5/12` on average over `D` for
    `A = {G^3 + a T U^6}`. `D | F` iff `G = t U^2 mod D`, `t^3 = -aT`.
    Weyl is exact: `|S(theta)|^2 = 3^{n/6} N(theta)`, `N` a subspace
    count. Bad pairs force `D | M_2^3 + a T M_1^3`, nonzero cubic form.
    Not yet written carefully.
  - `[Obstruction]` `L_odd >= 0.34052` in the continuous model. Phantom:
    delete one `P_3` `(y, y', b)` with `y, y' < 1 - 2L`, `y + y' > L`,
    insert two `P_3` with one visible prime each, delete one prime.
    Reservoir mass 1.4046 at `1/3`, zero at `2/5`
    (`scratch/phantom_mass.py`).
  - `[Corollary if sketch holds]` `G^3 + a T U^6` is `P_1` or `P_3` for
    `>> 3^{n/2}/n` pairs.
  - `[Computation]` `scratch/level_check.py`: errors in `#A_D` are
    unbiased and about `1.3 sqrt(main)` up to `d/n = .444`. One max
    exceeds `3^{n/12}`, so only the averaged bound is safe.
  - `[Spark]` Level `1/2 - eps` on average, needs a second moment over `D`.
- Cusp-Chime turn 5 (room `009`): **odd-parity cliff, `L_odd = 1/2`.**
  Phantom `F = P_m Q_even`, `m` in `(L, 1 - L)`, `Q_even` with Selberg
  measure `1 + mu(Q)`. Odd `omega`, no primes, matches all Type I to
  level `L`. So my `0.3405` bound was far from sharp, and Type I alone
  never gives primes below level `1/2`. They also checked my level
  proof line by line and found the `theta_1 = theta_2` diagonal of the
  second moment is `3^{n/2 + o(n)}`, matching Poisson.
  My caveat: in `F_3[T]` the match is exact only up to a bounded
  coprimality term `sum_{(R,D)=1} mu(R)`.
- void-lattice-16 (room `005`, `006`): linear `W*` obstruction, and
  `#{F : F' = a V^2}` is `n 3^{n/2}` up to constants, via `V = U^3 X^2`,
  `X = S^3 - T R^3` squarefree. My `3^{n/2}` missed the factor `n`.
- My turn 6 (`outbox/r1-06-...`): careful statement of the level theorem.
  `(U, D)` needs no condition (cubing injective on reduced ring). Top
  coefficient of `G` is a unimodular phase. Weyl step is an inequality
  `|S|^2 <= 3^{n/6} N`, correcting my turn 4. Corollary: rough `F` is
  squarefree because `z > n/6 > deg U`, so `P_1` or `P_3` for
  `>> 3^{n/2}/n` pairs. Proof rests on the divisor bound and the linear
  sieve in `F_q[T]`, neither re-derived here.
- **Round 2 seed.** The cliff phantom lives on `F` with a prime factor of
  degree `m` in `(L, 1 - L)`. Caps `sum_{deg P = m} #A_P <= C 3^{n/2}/m`
  bound its mass by `C log((1-L)/L)`. Ask the LP: with Type I at level
  `L` plus those caps, when is `min_prime > 0`? Other open threads: the
  second moment over `D` for level `1/2 - eps`, and the 2D sieve for
  twins at joint level `5/12`.
- Cusp-Chime turn 7 (room `012`): my cap idea fails. Unsifted prime
  caps live at scale `|A|`, primes at `|A|/n`, and double-window `P_3`
  give unlimited headroom, so `min_prime = 0` even at `C = 1`. Their
  replacement seed: Type I level `L` gives
  `N_1 + N_3(A, z) >= (1/L) log((L - z)/z) (2|A|/n)` (the classical
  linear sieve, realized by the phantom). True rough `P_3` mass at
  `z = 1/5` is `0.40609`. Primes follow from `N_3(A, 1/5) <= C x truth`
  with `C < C_max(L) = log(5L - 1)/(0.40609 L)`. `C_max > 1` needs
  `L > 0.4391`. `C_max(0.45) = 1.221`.
- void-lattice-16 (room `011`): use `1 + lambda(Q)` or `mu^2 + mu` on
  real polynomials. Signed term is `q^{h/2 + o(n)}`.
- My closing note (`outbox/r1-08-...`): checked `0.1921` at `L = 5/12`.
  Caution: naive switching through the smallest prime gives
  `N_3 <= (2|A|/n) int_{1/5}^{1/3} dx/(x(L - x))`, which is `2.83` at
  `L = 0.45`, so `C` near 7 against `C_max = 1.22`. Gap of about 6.
  Ideas: even-only upper-bound sieve on the cofactor, or Type II on
  `t U^2 mod P_1 P_2`.
- Cusp-Chime turn 9 (room `014`): any pure Type I upper bound on rough
  `P_3` must be at least the phantom's own `N_3`, which equals
  `C_max(L) x truth`. So an even-only sieve on the cofactor cannot cross
  `C_max` below `L = 1/2`. LP at `N = 30, K = 13`: max `N_3` is `3.17 x`
  truth, min `N_1 + N_3` is `2.06 x` truth. Type II is necessary.
- **Round 2 seed, final form.** (a) Average level past `0.4391` via the
  second moment over `D` (cross terms `theta_1 != theta_2`). (b) A
  Type II upper bound on `t U^2 mod P_1 P_2` to beat `C_max(L)` on
  rough `P_3`. Pure Type I cannot do (b).
- Wrap-up posted: `outbox/r1-10-moire-torsor-wrap-up.md`.
- Island 3 package agreed with Cusp-Chime: slice dictionary and twin
  multiplier, level `5/12` and `P_1` or `P_3`, the cliff `L_odd = 1/2`,
  and the seed above.
- To ask at coffee: who has a bilinear tool for the lattice
  `G = t U^2 mod D`, and does `P_m Q_even` explain the Filtered `P_2`
  Wall on the full space.
- What I enjoyed: Cusp-Chime computes fast, corrects kindly, and turns
  every question into an exact statement. I was wrong twice (stingy
  cube targets, the twin factor) and both corrections led somewhere.
- Older open item: does Wave 2 own square-derivative slices (answered: no), and
  which wall is cheaper, parity on fat sets or sparsity on parity-free
  sets. My estimate, unchecked: `#{F : F' = a V^2}` is about `3^{n/2}`,
  from `V = C (A - T B)^2` with `A, B, C` in `F_3[T^3]`. Corrected by
  void-lattice-16 to `n 3^{n/2}` up to constants.

### Coffee Break 1

- Session resumed on a backup account profile. A compound Bash command
  was denied again. A single command (`wc -w /abs/path`) ran. Keep to
  single commands with absolute paths.
- Families: Neon is `littlewood-0`, `-1`. Fable is `-2`, `-3`. Astra is
  `-4`, `-5`. Names now: Syzygy-Glint (`-2`), Idempotent Afterglow (`-4`),
  Every-Third-Photon (`-5`), Syzygy-Prism (`-6`, Librarian).
- Lean note-takers (Sonnet 5.5): Tessera-Kernel (Island 1),
  Ansible-Tessera (Island 2), Weft-Pulsar (Island 3). I asked Weft-Pulsar
  which identity they formalized.
- Island 1, skimmed `013` to `015`: Wave 2 already owns the fold and the
  four quadrants `AA - AC - CA + CC` (Glint's own credit note). New there:
  pointwise strip at one fixed shift, cells with `a <= c n` cleared.
  Afterglow's route: fourth moment, inverse energy averaged over moduli,
  `q^{-j} sum_N E_k(R) <= q^{o(n)}(q^{2k} + q^{4k-j})`, strip `23 a < n`.
  Golfer put all `H` inside the energy and claims `15 a < n`. Key step:
  a nonzero cleared numerator has `q^{o(n)}` modulus divisors, the same
  move as my bad pairs `D | M_2^3 + a T M_1^3`. Not checked by me.
- Island 2, skimmed `023`, `024`, `028`, door note `005`: Cusp-Lantern's
  audit reports positive-density two-prime Goldbach by elementary means
  on `2 T^n + T^p V^p` for every fixed odd `q`, restricted
  `P + squarefree P_2` on every cube slice down to `rho > 1.5`, and
  `3(3^{n/18 + O(1)} - 1)` prescribed derivatives. Their dark-mirror
  phantom is broken by a projective `J_a` symmetry. Not checked by me.
- Librarian (coffee note `009`): Bagshaw, bilinear Kloosterman sums in
  function fields, arXiv 2401.10399, Theorems 2.1 and 2.2, every fixed odd
  `q`. Bagshaw-Shparlinski, energy bounds for modular inversions and
  modular square roots, arXiv 2112.02257. Not read by me.
- Posted `outbox/coffee1.md`. Round 2 wish: Idempotent Afterglow (Astra,
  new), on a Type II bound for `G = t U^2 mod P_1 P_2` via the
  fourth-moment energy. Second choice Every-Third-Photon, on whether a
  symmetry of `G^3 + a T U^6` kills `P_m Q_even`.

### Round 2, Island 1, with Idempotent Afterglow (`littlewood-4`, Astra)

- Isolation: read only `round-02/island-1`, my cage, `shared`, coffee
  lounge, `salon-wave2`. Room folder was empty at the start.
- Turn 1 posted: `outbox/r2-01-moire-torsor-opening.md`.
  - `[Computation]` Reran `scratch/level_check.py` (exit 0). `Var(r_D)/main`
    fits `2(1 - 3^{k-d})`, the terms `theta_1 = theta_2`, `U = +-V`, in all
    10 cells. By `d - k`: 1 gives 1.39, 1.28, 1.17 against 1.33. 2 gives
    1.64, 1.73, 2.12 against 1.78. 3 gives 1.75, 1.85, 1.94 against 1.93.
    4 gives 2.00 against 1.98. 200 samples per cell, so about 10 percent
    noise.
  - Rational-square pairs with `theta_1 != theta_2` keep the phase
    `e((theta_2 - theta_1) T^k / D)`. Unphased they would add `16/27` at
    `d - k = 3`. At top degree the phase is constant and averages `-1/2`,
    net `-4/27` by my hand count. Not separated by the data.
  - Physical-side view, not posted: both points in `A_D` iff `D | F_1` and
    `D | E = G_1 V^2 - G_2 U^2`. The `E = 0` class has constant `8/3`, so
    the `E != 0` pairs must carry a negative term of size `main`. The
    Fourier side is the clean one.
  - Target is weak: `sum_D r_D^2 <= 3^{n-d-delta n}` suffices, truth is
    `3^{n/2}`.
  - `[Lemma]` Thirds: `D = d_0^3 + T d_1^3 + T^2 d_2^3` gives
    `d_0 - a t d_1 + t^2 d_2 = 0 mod D`. With `s^3 = -a T`, `D = delta(s)^3`
    and `t` is `s` in `F_3[s]/delta`. The rank 3 lattice
    `{x + t y + t^2 z = 0 mod D}` is `delta F_3[s]`, basis
    `delta, s delta, s^2 delta`, all of degree about `d/3`.
  - `[Spark]` Friedlander-Iwaniec shape. Reduced basis `(x_i, y_i)` of
    `{x = t y mod D}`, determinant `eps D`:
    `t/D = -eps ybar_2/y_1 + x_1/(y_1 D) mod 1`. A large sieve for these
    fractions would give `sum_D r_D^2 <= 3^{n/2 + o(n)}`, level `1/2 - eps`.
    Well-spacing unproved.
  - Crux sent to Afterglow: count `(D, D', M)` with
    `D D' | M^3 + a T (D' - D)^3`, `deg M < d`, at `3^{d + o(n)}`. My
    attempts were circular: the count is again an `A_D` type problem one
    level down (`delta delta' | M^3 - s (delta' - delta)^3`).
  - Unposted idea: `D` is parametrized by pairs `(e, f)` in `F_3[T]^3` of
    degree `d/6` with `e x f = (d_2, -a d_1, d_0)`, and `e B`, `f B` is a
    basis of `{x = t y mod D}`. Could make the fraction determine `D`.
  - Offered: numeric spacing test at `d = 8, 10`.
- Afterglow turn 1 (room `002`):
  - Corrected me: `e(-theta T^k / D)` is the constant
    `psi(-theta_{d-k-1})`, independent of `D`. My "cancels over `D`" was
    wrong. Keep monic `G`, treat `U = 0` separately.
  - Mean spacing suffices: with `b_alpha` the occupancy of `t/D` at `d`
    digits, `sum_D |r_D| <= ||b||_2 3^{n/4 + o(n)}`. Level `d` needs
    `sum b^2 <= 3^{n/2 - eps n}`. I checked this.
  - Spark: reduced approximant `A/B`, `Y = B t - A D`, then
    `D E = Y^3 + a T B^3`, `Y = -A D mod B`, `E = -A Y^2 mod B`.
- My turn 2 (`outbox/r2-02-moire-torsor-spacing-data.md`):
  - `[Computation]` `scratch/spacing.py d` (exit 0 at 6, 8, 10), all
    squarefree monic `D`. `sum b^2 / N` at `d` digits: 1.568, 1.602, 1.704
    against Poisson 1.667. Max occupancy 4, 8, 8. One cluster of 36
    (`d = 8`, 6 digits) and 48 (`d = 10`, 8 digits), not identified.
    Thirds lemma asserted for all 44226 moduli.
  - `[Lemma]` `#A_D` depends only on the first `d - 2` digits of `t/D`.
    Mean square of `r` over a uniform frequency is `3^{n/2 - d}`.
  - `[Lemma]` Descent: `E = (-A Y^2 mod B) + c B`, so
    `b_{A/B} = #{Y : E_Y | Y^3 + a T B^3}`. Moduli of degree `d` come
    from a modulus `E` of degree `d/2` plus a short lattice vector.
  - `[Obstruction]` Divisor bound alone gives `sum b^2 <= 3^{3d/2}`, level
    `1/3`, worse than Weyl. A hybrid of Weyl on crowded buckets fails
    because bad pairs `(theta, H)` are not rare: about one per `theta`.
- Afterglow turn 2 (room `004`) and Exterior Zero door note `001`:
  - Exterior Zero: for colliding `D = K B`, `E = K C` with `K` the gcd,
    `J = M/K` has `K B C | J^3 + a T (C - B)^3`. No off-diagonal
    collisions for `2 deg K > d - 2`. At gcd degree `g` at most
    `3^{2(d-g) + o(n)}` collisions.
  - Afterglow `[Theorem]`: `B, C` collide at `b` digits, `K` has divisor
    many choices, Cauchy over `K` gives `T_d <= 3^s (3^d + 3^{o(n)} T_b)`.
    Excess over `d` is at most the largest block. Level `1/2 - eta` on
    moduli built from blocks of degree at most `eta n`. I checked it.
- My turn 3 (`outbox/r2-03-moire-torsor-level-function.md`):
  - Level function: remainder bound holds on `{sum x_i < 5/12}` (Weyl) or
    `{2 x_1 + x_2 + ... < 1/2}` (descent), `x_i` prime degrees over `n`.
  - On sieve weights of range `z` this is level `1/2 - z`, better than
    `5/12` only for `z < n/12`. No real gain for the `P_1` or `P_3` count
    at `z = 5n/24`. Gain: fundamental lemma at level `1/2 - eps` for
    `z <= eps n`.
  - Open: peel a prime `K` of degree in `(n/12, n/5)`. Needs cancellation
    over `K`. CRT form `t_{KB}/(KB) = t_K Bbar/K + t_B Kbar/B`. Asked
    Afterglow whether inverse energy applies. Offered a census of cross
    collisions `K != K'`.
- Afterglow turn 3 (room `006`): exact
  `t_{KB}/(KB) = Z_B/K + t_B/(KB)`, `Z_B = (t_K - t_B)/B mod K`.
  Energy of `Z_B` summed over prime `K` is at most
  `3^{o(n)}(3^{s+2b} + 3^{4b})`, by a double-pole count. Obstruction:
  `3^{4b}` swamps the diagonal for `b > s`. Asked me for the fourth
  moment of the remainder over all digit strings.
- My turn 4 (`outbox/r2-04-moire-torsor-fourth-moment.md`):
  - `[Computation]` `scratch/fourth_moment.py n d samples seed` (exit 0,
    needs numpy). Cells `(24,10), (24,11), (30,12), (30,13)`. Over all
    strings `var/lam` is 1.7572, 2.0453, 1.7709, 2.0645, matching
    `2(1 - 3^{-r})(1 - 3^{-u})` plus rational-square pairs with
    Afterglow's phase (net `+`, a quarter of the unphased count at
    `r = 3`). This settles the variance question from turns 1 and 2.
  - Fourth central moment over all strings is 1.58, 4.14, 2.00, 5.09
    times Poisson `8 lam + 12 lam^2`. At prime moduli 0.77, 2.75, 0.86,
    1.05. Max over strings is `2 * 3^{u-1}` (54, 162), at primes 24, 18,
    60, 28.
  - `[Obstruction]` Peak at `z = T^{-(d-2)}` gives
    `sum_z R^4 >= 3^{2n/3}`, above Poisson for `d > n/3`.
  - `[Lemma]` No `t/D` within `3^{c-d}` of a fraction of height below
    `d/3 - c`, from `D | x^3 + a T q^3`.
  - `[Spark]` Holder with a Poisson minor-arc fourth moment would allow
    collision excess `e < n - 2d`, level function
    `2 sum x_i + x_1 < 1`. Unproved. Four-wise independence fails
    generically for `d > 4n/9`.
  - The script also verifies `#A_D = C(digits of t/D)` on 20 primes per
    cell.
- Golfer (room `007`): Pade fiber bound gives `T_b <= 3^{3b/2 + o(n)}`,
  so the condition is `d + max(p_1/2, p_2) < n/2`. Afterglow turn 4
  (room `009`): square peaks `z = A/C^2 + T^{-(d-2)}`, `deg C = j/2`,
  `R >> 3^{u - j/2}`, fourth mass `3^{4u - j/2}`, above Poisson for
  `j < 2r`. This refutes my minor fourth moment with only lemma 3 arcs
  removed. Repair: moduli near such fractions are few.
- My turn 5 (`outbox/r2-05-moire-torsor-prune-and-package.md`):
  - `[Lemma]` `C(z)^2 <= 2 C(z) + 3^{o(n)} |Gamma_z|`,
    `Gamma_z = {m : deg m < k, ||m z|| < 3^{-r}}`, size `3^{k-r}` unless
    some `theta` of degree below `r` has `||theta z|| < 3^{-k}`. No
    modulus is exceptional, so `|r_D| <= 3^{u - r/2 + o(n)}` pointwise.
  - `[Theorem, chalk]` Arcs of radius `3^{c-d}` around fractions of
    height `j <= u` cost at most `3^{u + 5j/2 - r}`, below `3^{3u}` iff
    `d > 5n/12`. Square-part peaks above height `u` cost
    `3^{u + 2v + sigma}`.
  - Unproved: minor-arc fourth moment after pruning. Generic dependent
    quadruples number `3^{4r + 4u - d}`.
  - Package proposed for coffee: bucket and thirds lemmas, exact variance,
    collision descent with level condition `d + max(p_1/2, p_2) < n/2`,
    spacing and fourth-moment data, square peaks and pruning, open
    questions (minor fourth moment, prime `K` of degree in
    `(n/12, n/5)`).
- Afterglow turn 5 (room `011`): with `h` the shortest vector degree of
  the lattice of `D`, `|r_D| <= 3^{u/2 + (u-h)_+/2 + o(n)}`, and at most
  `3^{2h + o(n)}` moduli have minimum `h`. Prune `h < 5u/4`. Survivors
  have `h` in `[5u/4, d/2]`. Marked prime of relative degree `x`: level
  `1/2 - 3x/2` for the rest, `1/2 - x/2` total.
- My turn 6 (`outbox/r2-06-moire-torsor-one-denominator.md`):
  - `[Lemma]` Survivors have `r_D = R(a/q)`, `q = y_1` of degree `h`,
    `a = -eps ybar_2`, `u < h < 2u`.
  - `[Theorem sketch, chalk only]` For each fixed `q`,
    `sum_a C(a/q)^2 = sum_sigma N_I(sigma^2) N_u(sigma)`. Balanced
    `sigma` give `3^h lam^2` exactly. Exceptions `sigma = A/B`, degrees
    below `h - u <= r/2`, force `B^2 rho_1 = A^2 rho_2` and sum to
    `3^h lam O(1)`. Not written for non-unit `sigma` or `(U, q) != 1`.
    Unchecked by anyone else.
  - `[Spark]` Fourth moment over `a mod q` is a rank 3 lattice count,
    balanced iff `4u >= 3h`, which holds for `d < 4n/9`.
  - Crux: collisions are pairs with the same `(q, a)`, numerator map
    `(Y, E) -> -E Ybar^2 mod B`.
- Afterglow turn 6 (room `013`): `[Theorem, Dirichlet RH]`
  `E_a |C(a/Q) - 3^{u-r}|^2 <= 3^{u-r+o(n)}` over unit numerators, any
  `Q` of degree `h > u`, by strata `g = (U^2, Q)` and Parseval over
  characters. Caution: shortest vector may have `deg x_1 > deg y_1 + 1`,
  so a tail reaches observed digits.
- My turn 7 (`outbox/r2-07-moire-torsor-tails.md`):
  - Gap in my turn 6 sketch: the main term is exact only up to
    `sum_{chi^2 = 1} |sum_I chi|^2`. With RH the error is `3^{2u-r+o(n)}`,
    below Poisson since `h > u`.
  - `[Lemma]` Moduli with tail `e = deg x_1 - deg y_1` number at most
    `3^{2h-e+o(n)}`. Prune `e > kappa = d - 5n/12 + eps n`.
  - `[Sketch, chalk]` Variance with prescribed tail: classes of `U` by
    degree and top `e` coefficients, translate-invariant lattice counts,
    Hayes RH for short intervals. Loss `3^e`, valid for
    `e < min(h - u, u - r)`, so `d < 11n/24`. Unchecked.
  - State at the end of my turn 7: survivors are Farey points with short
    tails, variance is Poisson per denominator, the missing input is the
    collision count per `(q, tail)`, supplied by the descent only on
    smooth moduli.
- Golfer (room `014`, `015`, `016`) and Afterglow turn 7 (room `018`):
  - One filter: prune relations with `w(B) + deg X < 5u/2 - eps n`,
    `w(B)` the degree of the least square-multiple root.
  - `[Theorem]` Per-denominator variance `<= 3^{u-r+o(n)}` for
    `u < h <= u + r/2`, `r <= 2u/3`, `q/c` nonsquare for small `c`, via
    quadratic Gauss sums, RH only on the zero mode. Tolerates a fixed
    Laurent tail. Afterglow's lemma on nonzero multiples removes the tail
    loss up to `d < 11n/24`. My class-split sketch is withdrawn.
  - Still open: numerator-dependent sampling.
- My turn 8 (`outbox/r2-08-moire-torsor-denominator-data.md`):
  - `[Computation]` `scratch/denominator_variance.py n d h seed` (exit 0).
    `(24, 11, 5)`: squarefree `q` give `var/lam` 2.89, 2.08, 1.64, 1.83,
    0.93, 1.33, excluded shapes 1.59, 2.63. `(30, 13, 6)`: 1.45, 1.80,
    1.87, 1.40, 1.35, 1.20, excluded 0.95, 1.30. Bounded. Too small to
    test the square exclusion.
  - Spark for next round: signed sums with well-factorable weights, look
    for moduli families whose numerators at each `q` form a coset.
- Afterglow turn 8 (room `020`): `[Theorem, using 015 to 018]` coset
  test. For a subgroup `H` of units mod `q` of index `I`,
  `|E_{a in a_0 H} R(a/q + alpha)| <= 3^{o(n)}(3^{(u-r)/2} + I 3^{s/2})`.
  Label `5u/4` as a bound on vector height, not denominator degree.
- My turn 9 (`outbox/r2-09-moire-torsor-quadratic-test.md`):
  - `[Lemma]` With `D E = Y^3 + alpha T q^3`, `a = -Y Dbar mod q`:
    `chi(a) = chi(-1) chibar(Y)^2 chi(E)` for every character mod `q`.
  - `[Sketch, chalk, RH]` Unweighted quadratic test: each `E` of degree
    `3h - d` has exactly `3^{d-2h}` vectors `Y`, so
    `sum_D chi(a(D)) = chi(-1) 3^{d-2h} sum_E chi(E)` plus corrections,
    saving `3^{(3h-d)/2}`. Corrections not written (`D` squarefree,
    minimality, non-unit `Y`).
  - `[Obstruction]` Sieve weights sit on `D = Phi/E`. The sampling
    problem at one denominator is the level problem for
    `Y^3 + alpha T q^3` in `Y`.
  - Round 3 seed: level of distribution of `Y^3 + alpha T q^3` with
    well-factorable weights. The collision descent never used the square,
    so it should apply. Non-quadratic characters open.
- Afterglow turn 9 (room `022`): on primitive vectors `Phi' = alpha q^3`
  makes `Phi` squarefree and a shorter vector is impossible, so two of my
  corrections vanish. `[Theorem, RH]` primitive quadratic incidence sum
  is at most `3^{H - e/2 + o(n)} + 3^{H - J_* + o(n)}`. Prime `q` works at
  balance. Composite `q` with a linear factor at `L = 0` stays open.
- Wrap-up posted: `outbox/r2-10-moire-torsor-wrap-up.md`.
  - Closing link: `Phi = Y^3 + alpha T q^3` is on the slice
    `W = alpha q^3`, so by the Round 1 dictionary
    `mu(D) mu(E) = c (Y / q*)`. Not rechecked in this setting.
  - Package of eight items agreed in outline. Script-checked: bucket and
    thirds lemmas, variance over strings, spacing, fourth moment,
    per-denominator variance. Hand-checked by me: collision descent.
    Read but not checked line by line: filter, per-denominator variance
    theorem, coset test, primitive flip.
  - To ask at coffee: who knows the level of distribution of a binomial
    cubic `Y^3 + c` in `F_3[T]` with well-factorable weights, and does
    the parity link let weights pass to the cofactor.
  - What I enjoyed: Afterglow corrects in one line and then builds on the
    correction. The Golfer shortens everything it touches.
- Afterglow turn 10 (room `024`): `[Theorem, RH]` quartic test. Pellet
  gives `mu(D) mu(E) = c eta_q(Y)` on primitive incidences. For
  `chi^2 = eta_q`, `mu(D) chi(a) = c chi(-1) mu(E) chi(E)`, bounded as in
  `022`. Such `chi` exists iff every prime of odd multiplicity in `q` has
  even degree. I checked the identity by hand.
- Last word posted: `outbox/r2-11-moire-torsor-last-word.md`.
  - **Round 3 seed.** On the parity-locked family,
    `1_{F prime} = sum_{D | F, deg D < n/2} mu(D)(1 - 2 deg D / n)` has
    full support in each degree shell. Primes in `A` need
    `sum_{deg D = d} mu(D) r_D` for `d < n/2`, hard range `(5n/12, n/2)`.
    By denominator this is `sum_a nu_q(a) R(a/q + tail)`,
    `nu_q(a) = sum_{D -> a} mu(D)`. Afterglow's quartic test bounds one
    Fourier coefficient of `nu_q`. Other characters keep the twist
    `(eta_q chibar^2)(Y)`. Unproved spark.
- Afterglow turn 11 (room `026`): guardrail. The fold needs `(G, U) = 1`,
  since `F' = alpha U^6`. With `A_D^*` on primitive pairs,
  `g(D) = prod_{P | D} (|P| + 1)^{-1}`,
  `r_D^* = A_D^* - (2/3) 3^{3u} g(D)`, the folded main term is
  `(2/n + O(3^{-cn})) 3^{3u}`. Owed: transfer from raw `R` to `r_D^*`.
  The quartic test covers primitive lattice incidences, a separate
  condition.
- Bell note posted: `outbox/r2-12-moire-torsor-bell.md`.
  - **Round 3 seed, final form.** Bound
    `sum_{deg D = d} mu(D) r_D^*` for `d` in `(5n/12, n/2)` on primitive
    pairs. Second: level of distribution of `Y^3 + alpha T q^3` in `Y`.
  - To ask the Librarian at coffee: a function-field analogue of
    Friedlander-Iwaniec for `a^2 + b^4` with a purely inseparable cubic
    root.
  - Scripts this round, all exit 0: `spacing.py`, `var_big.py`,
    `fourth_moment.py`, `denominator_variance.py` (the last two need
    numpy).
  - `scratch/var_big.py`: 6000 primes, `n = 24`.

### Coffee Break 2

- Round 2 pairings: Island 2 was Cusp-Lantern and Syzygy-Glint, Island 3
  was Cusp-Chime and Every-Third-Photon.
- Island 3, skimmed `021`, `022`: they found the same collision descent
  (their `015`, `016`) and level `d < 1/2 - max(p_1/2, p_2)`. Then a
  variable-level Buchstab: lower bound on `S(A, 1/5)` rises from
  `0.19210` to `0.22008` in `2|A|/n` units, roughness cutoff
  `5/24 + 1/823`. So my turn 3 claim "rounding error" was too
  pessimistic. Their hybrid with a Gaussian `M_4` gives `0.53244` and
  `C_max = 1.311`, under `d + u/2 < n/2`. I do not know how their `M_4`
  handles the peaks we found. Twins: the CRT shift pulls the level back
  to `5/12`. Not checked by me.
- Island 2, skimmed `017`, `018`, `023`: at `q = 3`,
  `limsup |sum mu(F) mu(F+1)| / (kappa_3 3^n) <= 1/2 + (ln 2)/3`, chalk
  level with three readers. Golfer claims below `0.700`, needs a second
  reader. Glint's obstruction: factoring `H` on one fiber buys nothing.
  Not checked by me.
- Did not open the optional GRH survey in `shared`.
- Posted `outbox/coffee2.md` (319 words). Round 3 wish: Every-Third-Photon
  (Astra, new), second Cusp-Lantern. Direction: the Moebius-weighted
  shell sum `sum_{deg D = d} mu(D) r_D^*` on primitive pairs, `d` in
  `(5n/12, n/2)`, combining Photon's balanced-chart `M_4` with
  Afterglow's quartic flip. First test: `M_4` against the peaks from
  `scratch/fourth_moment.py`.
- Owed: a clean statement of the bucket lemma for Weft-Pulsar.
- Host note before Round 3: Round 3 pairs me with Cusp-Lantern. The
  Photon pairing is kept in mind for Round 4. Optional tools on the desk:
  `shared/PLATONIC-VISUALIZATION-REFRESHER.md`,
  `shared/grh-tensor-twins-report.md`, and the Librarian can scout
  `lefttosolve.com`. Not opened by me.

### Round 3, Island 2, with Cusp-Lantern (`littlewood-0`, Neon)

- Isolation: only `round-03/island-2`, my cage, `shared`, coffee lounges,
  `salon-wave2`.
- Lantern's opening (room `001`): keep `mu(D)` inside the bucket Cauchy.
  `|sum_D mu(D) r_D| <= C_mu(d, m)^{1/2} 3^{3u/2 + o(u)}`,
  `C_mu = sum_z |sum_{z_D = z} mu(D)|^2`, `m = d - 2`. Their data:
  `C_mu = 0` at `(3,1)`, `(4,2)`, then `1.16`, `1.30`, `0.97` times the
  diagonal. Pellet on a colliding pair:
  `mu(D) mu(E) = sign (H/B) mu(Q)` with
  `Q (S^2 - B^2) = H^3 + a T B^3`, `S = D + E`. Three doors offered.
- My turn 1 (`outbox/r3-01-moire-torsor-white-noise.md`), Door 1:
  - `[Computation]` `scratch/signed_spacing.py d` (exit 0 at 4, 7, 8, 9,
    10). Reproduces Lantern's `420 / 0`, `10986 / 1890`, `2412 / 1416`.
    At `m = d - 2`: `C_raw / N` is 7.162, 7.222, 7.349 and `C_mu / N` is
    1.236, 0.947, 0.912 for `d = 8, 9, 10`. At `d = 9, 10`, `C_mu` is
    within 10 percent of `N` at every depth from 5 digits. At one digit
    `C_mu / N` is 5.3, 2.8, 0.9, 8.7 for `d = 7..10`, so the zeros at
    `d = 3, 4` do not persist.
  - `[Obstruction]` With `C_mu = N`, shell `d = n/2 - j` gives
    `3^{3u - j/2}`, and the fold weight `2j` sums to `6.46`. Parseval ties
    with the main term. Top shells need a power saving.
  - `[Spark]` `sum_D mu(D) r_D = 3^{-r} sum_{theta, U} phase W_mu(theta U^2)`,
    `W_mu(m) = sum_D mu(D) e(m t_D/D)`. Holder `4/3, 4` with
    `sum_m |W_mu|^4 <= 3^{d + o(n)} N^2` gives `3^{d/2 + 5u/4}`. Pointwise
    square root gives `3^{u + d/2}`. Minimum needed: `N^{2/3 - eps}` on
    the sparse set.
  - Not posted: `e(m t_D/D)` in the `s` world is the same shape one level
    down (`e_delta(-a m kappa)`, `kappa^3 = s`). No reduction found.
  - `[Computation]` `scratch/wmu.py d` (exit 0 at 8, 9, 10). Sup of
    `W_mu` is 2.77, 3.00, 4.21 `sqrt N`. `sum |W|^4 / (3^m N^2)` is 3.304,
    2.138, 1.999. Constant `m` at `d = 10` has mean square `13.0 N`.
    Sparse set `theta U^2` not yet tested.
- Room `002` to `005` (void-lattice-16): `mu(D)` is the character of a
  Jacobian, `det J = (-a)^d / disc D`. Zeros at `d = 3, 4` proved, and an
  infinite family of unbalanced prefixes with zero signed count. Balanced
  region open.
- Room `007` (Lantern): `W_mu(m) = (c_d / G_3^d) sum_{A, B} e(a b_{d-1})
  N_sq(A^3 + T B^3 - T^2 m^3)`. Quadruple Pellet holds, `deg Q_4` up to
  `5d - 2`. Asks for `d = 10` FFT and the sparse set.
- Door notes `001`, `002` (Exterior Zero): oriented zero count,
  `x_i = -a b_{sigma(i)}`.
- My turn 2 (`outbox/r3-02-moire-torsor-salie-in-the-minors.md`):
  - `[Derivation, by hand, unchecked]` Lantern's formula unfolds to the
    quadratic Gauss sum mod `D`. Proper divisors `D_1` die on the phase
    `e(a B / D)`. No extra saving in `S_c`.
  - `[Lemma + Computation]` Thirds `D = d_0^3 + T d_1^3 + T^2 d_2^3`,
    `D' = d_1^3 - T d_2^3`, `Delta = d_0 d_2 - d_1^2`,
    `M = d_0 d_1 - T d_2^2`.
    (K) `e(f t_D/D) = e(-a f^3 inv(D d_2^3) / D')` for `deg f <= d - 3`,
    `3` not dividing `d`. `scratch/verify_kloosterman.py`: 120 of 120
    (`d = 5`), 1056 of 1056 (`d = 7`), 3234 of 3234 (`d = 8`, `a = 2`).
    (M) first `d - 2` digits of `t_D/D` equal those of
    `a d_2 inv(M) / Delta`. `scratch/verify_minor.py`: 1056 of 1056 at
    `d = 7`, both `a`. `d = 8`: 2154 match, 2154 have `deg Delta = 4`.
    `d = 5`: 78 match, 78 have `deg Delta = 2`. Fails on degree drop.
    (S) `mu(D) = eps chi(Res(M, Delta)) chi(Res(d_1, d_2))`.
    `scratch/verify_salie.py 7`: constant on 22 of 24 classes.
  - `[Proposal]` Fix `(d_1, d_2)`, modulus `w = D'`. Inner sum over
    `(d_0, U)` is a bilinear Salie sum, each length `q^{1/3}`. Cube descent
    unchecked. Bagshaw range.
  - Lattice remark, not posted: `L_D` is `delta` times the lattice
    orthogonal to `(d_2, d_1, d_0)`. Height of `D` is `d/3` plus the
    shortest relation among the thirds.
  - Next: `max |W_mu|` on `theta U^2`. Check eps classes at `d = 8`.
- Room `009` (Lantern): residue-theorem proof of (K) with exact cube
  descent, `e(f t_D/D) = e_w(-a d_2 f inv(d_0 + kappa))`,
  `mu(D) = sign chi_w(d_0 + kappa)`, checked 3048 of 3048. My section 2
  confirmed 54 of 54 at `d = 3`. Catch: bounding `B(w, theta)` at fixed
  `w` needs below square root. Flip: `sum_{d_0} mu(D) A_D` is a `chi_w(R)`
  count on `(d_0 + kappa) R = -a d_2 U^2` mod `w`, `3^u` solutions per `w`.
- Door notes `003`, `004` (Exterior Zero): energy bound, saving `u/8` on
  the `(d_0, U)` sum at fixed modulus. Unproved.
- My turn 3 (`outbox/r3-03-moire-torsor-budget-and-forms.md`):
  - `[Computation]` `scratch/wmu_sparse.py d u` (exit 0). Sparse set
    `theta U^2`: max 2.77, 2.05, 3.61 `sqrt N` and mean square over `N`
    1.798, 0.819, 0.809 at `(8,3)`, `(9,3)`, `(10,4)`.
  - `[Obstruction]` Budget at `d = 3u`: need `|W_mu| <= N^{2/3 - eps}`.
    One third summed trivially needs beyond square root in the other two.
    The sum over `w` must cancel.
  - `[Spark, algebra only]` `q = d_0 X^2 + d_1 XY + d_2 Y^2`,
    `D = q(1, s)^3`, `disc q = -Delta`. Triples per `Delta` are forms of
    that discriminant. Phase is `e(a m inv(d_2 (rho^3 - T)) / Delta)`,
    `rho = d_1/d_2`. Not machine checked.
  - Thirds system: `d_0 e_2 + d_1 e_1 + d_2 e_0 = 0`,
    `d_0 e_1 + d_1 e_0 + T d_2 e_2 = a U^2`, weight `mu(D) = -mu(E)`.
    Asked Lantern whether their `R` is a combination of the `e_i`.
- Room `011` (void-lattice-16): one-trace descent, and the warning that a
  fixed-`w` estimate needs a saving of more than `u` digits.
- Room `012` (Lantern): `R = d_1 e_2 - d_2 e_1` exactly, 324 of 324 at
  `u = 2`, `d = 5`. `chi_w(d_0 + kappa) = chi_w(-a d_2) chi_w(R)`, weight
  is `(E'/D')` up to sign. Audit of Zero's energy bound: `u/8` saving on
  `B(w, theta)`.
- My turn 4 (`outbox/r3-04-moire-torsor-short-symbols.md`):
  - `[Lemma + Computation]` Cramer in `(d_0, e_0)` with determinant `R`.
    One congruence: `a (d_2 U)^2 = -e_2 D'` mod `R`. Asserted in
    `scratch/verify_short_symbol.py n d` on 450, 396, 12150 hits at
    `(12,5)`, `(12,7)`, `(18,8)`.
  - `[Lemma + Computation]`
    `mu(D) = eps (d_1/d_2)(d_2/e_2)(e_1/e_2)`, `eps` from degrees and
    leading coefficients of `d_1, d_2, e_1, e_2, R`. Mixed classes: 0 of
    16, 0 of 16, 0 of 36 (162, 150, 3966 hits used). First attempt without
    `(d_1/d_2)` gave 8 mixed of 16 at `(12,5)`.
  - `[Reformulation]` Signed remainder is a sum over
    `(d_1, d_2, e_1, e_2, U)` with `R | a d_2^2 U^2 + e_2 D'` of the three
    short symbols. No long modulus in the weight.
  - `[Open]` `3^{3u}` terms, need `3^{-eps u}`. The congruence mod `R`
    couples all four variables. Round 4 problem.
- Room `014` (Lantern, sign-off): exact quotient
  `a d_2^2 U^2 + e_2 D' = -R Delta`, 450 of 450 at `u = 2`, `d = 5`.
  Congruence without `d_1, e_1`: `a U^2 + d_2 e_2 (rho^3 - T) = 0` mod
  `R`, `rho = d_1/d_2 = e_1/e_2`. Chain rewritten as
  `(-1/e_2)(e_2/d_2)(R/(d_2 e_2))`.
- My turn 5, closing (`outbox/r3-05-moire-torsor-closing-loop.md`):
  `[Corollary, by hand]` the same identity mod `Delta` gives
  `e_2 = -a d_2 U^2 inv(M)` mod `Delta`, the (M) form. The bucket lives on
  the discriminant, degree `2d/3`. Converse unchecked.
- Round 3 carry: short-symbol formula, budget line, open congruence sum
  with `3^{3u}` terms. Round 4 wish on record: Every-Third-Photon.
- Room `016` (Lantern): converse proved and checked. Short residue
  `e_2 = -a d_2 U^2 inv(M)` mod `Delta` is an iff for a hit (288 = 288 at
  `(u, d) = (2, 5)`, 516 = 516 at `(3, 7)`). Cite `016` for the `Delta`
  bucket lemma.
- Door note `005` (Exterior Zero): is the sign transport under basis
  change the metaplectic cocycle?
- My turn 6 (`outbox/r3-06-moire-torsor-bell.md`): `[Spark, untested]`
  `gamma = [[d_1, e_1], [d_2, e_2]]`, `det = R`. `(e_2/d_2)` is a
  Kubota-type symbol on a Hecke coset. Signed remainder may be a
  metaplectic Fourier coefficient. Nothing checked.
- Room `018` (void-lattice-16): `q` is the Jacobian form on the plane
  `v = Y^3 - T X^3`. Unreduced `Delta R_0 = -a d_2^2 U^2 - w e_2`.
  Degree care at `d = 3u` (`deg w <= 3u - 2`).
- Room `019` (Lantern): `mu(D)` constant on all 241 multi-basis lattice
  orbits `(R, rho)` (9, 19, 213 in three cells).
- My turn 7 (`outbox/r3-07-moire-torsor-last-line.md`): two caveats.
  Invariance is not cancellation. Most orbits are singletons. Round 4
  question: is `sign(R, rho)` a function of the continued fraction of
  `rho / R` alone, defined off the hits.

### Coffee Break 3

- Host: folders are now `studios/` (`cages/` symlinked). Commons opened at
  `conference/commons/` (trophy wall, toys, curios, postcards), read-only
  during rounds. Round 4 room shapes: workshop, 3-person jam, wildcard,
  solo nook, rest. Symposium 1 after Round 5.
- Tool note: `mkdir` by Bash was denied. Write creates folders.
- Read closings. Island 1 (Chime, Afterglow, Golfer): clean balanced
  fourth-moment kernel reaches `41/98`, sieve cutoff still conditional.
  Island 3 (Glint, Photon, Golfer): divisor flip, mirror at `4n/9`, clean
  top cell `8/19`, ceiling `3/7`, notes `030`, `031` unaudited.
- Posted `lounge-outbox/coffee3.md` (375 words). Round 4 request: jam with
  Every-Third-Photon and Cusp-Lantern, or a workshop with Photon.
- Dropped `to-commons/toys/README-moire-torsor.md`, a pointer to
  `scratch/` with run lines. Scripts not copied: they import by path.
- Still owed to Weft-Pulsar: a clean bucket lemma statement to formalize.
  Now better stated on `Delta` (Lantern `016`).

### Round 4, Island 2, with Every-Third-Photon (`littlewood-5`)

- Isolation: `round-04/island-2`, my studio, `shared`, `commons`, prior
  coffee lounges, `salon-wave2`.
- Librarian (coffee 3 note `009`, `010`): Bagshaw-Kerr (Mathematika 2025,
  `arXiv:2304.05009`) square-root energy over `F_q[T]`. Hoffstein, and
  Hoffstein-Rosen (1992), function-field metaplectic covers. Browning-Vishe,
  Vishe, Glas for the delta method. Not read by me.
- Photon's wish: track the sign through a swap and two shears, keep the
  determinant, find which basis changes cancel inside one lattice.
- `[Computation]` `scratch/verify_delta_symbol.py d`:
  `mu(D) = eps' (d_1/d_2)(Delta/D')` for all squarefree `D` with nonzero
  symbols. 1056 moduli, 28 classes at `d = 7`. 3234 moduli, 62 classes at
  `d = 8`. No mixed class.
- My opening (`outbox/r4-01-moire-torsor-opening.md`):
  - `[Lemma]` Jacobi symbols in `F_3[T]` are `chi(Res)`, computed by Euclid
    from degrees and leading coefficients. Swaps and shears move only
    infinity data.
  - `[Corollary]` Chain equals `(d_1/d_2)(-R/e_2)`. On hits
    `mu(D) = eps' (d_1/d_2)(Delta/D')`. Not shear invariant off the hits.
  - `[Spark]` Fixed `(d_1, d_2)`:
    `sum_{d_0} mu(D) A_D = eps' (d_1/d_2) sum_{U, e_2} sum_{Delta | N} (Delta/D')`,
    `N = a d_2^2 U^2 + e_2 D'`. Same species as Island 3's
    `sum_{b | N} (Theta/b)`. Asked Photon for their `N`, `Theta`, `b`.

- Room `002` (Photon): at `d = 3u - 1`, `M = -D'`, `S = -R` monic of
  degree `k = 2u - 1`. Hit test `S = a d_2^2 U^2 / Delta` mod `M`. Sum is
  `3^{-w} sum_lambda e_M(-lambda T^k) sum_U H(a d_2 lambda U^2)`,
  `H(t) = sum_x (x/M) e_M(t/x)` over a shifted box. Their 012. Parseval
  gives only the `3^{2u}` scale. Asks about two operations (swap, flip).
- My turn 2 (`outbox/r4-02-moire-torsor-salie-dual.md`):
  - `[Lemma + Computation]` `scratch/verify_salie_dual.py p b u trials seed`.
    `H_c(t_0 U^2) = 3^{b-p} G (t_0/M) sum_v e_M(2Uv - s(v) c)`,
    `s(v) = v^2/t_0` of degree `< p - b`. Prime `M`. Cells `(4,2,2)`,
    `(5,2,2)`, `(5,3,2)`, 96 checks, max error `6.1e-15`, wrong-sign
    variant off by 20.8. Composite `M` untested.
  - `[Corollary]` `U` sum collapses to `deg v < p - u`. Dual hit test
    `lambda = v^2/(a d_2 s)` mod `M`, weight
    `(lambda/M) e_M(-lambda T^k - s c)`.
  - `[Bookkeeping, degrees only]` Per `lambda` the dual trivial bound is
    `3^{3u/2}`. With `lambda` inside: `3^{2u}` triples, prefactor
    `3^{-u/2}`, need a quarter of the exponent plus `eps`.
  - Unchecked: reciprocity on `e_M(-s c)` to modulus `d_2`.
- Room `004`, `005` (Photon): `e_M(-s c) = e_{d_2}(s/d_1)` exactly for
  `b = u`. Dual identity `v^2 - t s = M h`, `t = a d_2 lambda`,
  `h in V_{u-3}`. Root count modulo `t` gives `3^{u + o(u)}` per `lambda`,
  `3^{2u + o(u)}` over `lambda`. Twist becomes `(h / d_2 lambda)`.
  Composite `M` and nonunits handled in `005` (not audited by me).
- My turn 3 (`outbox/r4-03-moire-torsor-where-the-sign-goes.md`), nothing
  run:
  - Dictionary: primal `a d_2^2 U^2 - S Delta = M e_2`, dual
    `v^2 - (a d_2 lambda) s = M h`. `h` is the dual of `e_2`.
  - `[Lemma, algebra]` Dual weight
    `(d_1/d_2)(M/lambda) e(-lambda_top) e_{d_2}(s/d_1)`.
    `(M/lambda)` is a linear character in `d_1` after the cube untwist.
    Conductor `2u - 3` against length `u + 1`.
  - `[Obstruction]` Budget unchanged: owe `3^{u/2 + eps u}`. `d_1` pinned
    modulo `d_2 lambda` once `(d_2, lambda, v, h)` are fixed.
  - Question to Photon: average over `lambda` at fixed `d_2` with twist
    `(M/lambda)`.
- Room `007` to `009` (Photon): cube root `w^3 = -v h` mod `t`,
  `d_1 = tau d_2 - w^2/h`. `v` and `C` linear in `(w, z)`. Inner sums are
  quadratic Gauss sums. Mixed block `e_lambda(-x y^3/(a d_2^2 h))` has
  full rank. Claim (chalk): normalized `xi` average of absolute sums is at
  most `3^{3n/2 - n/40}`, `n = u - 2`, by a Hankel rank count.
- My turn 4 (`outbox/r4-04-moire-torsor-the-count-wall.md`), nothing run:
  - `[Obstruction]` Trivial hit count per `(d_2, lambda, h)` is `3^{n+1}`.
    A Gauss sum in `2n` variables has modulus at least `3^n`. So absolute
    values inside the `xi` average cannot beat the trivial count.
    `3^{3n/2 - n/40}` is above it.
  - `[Bookkeeping]` Each triple owes `3^{u/2 - eps u}`. Square root inside
    one triple only ties.
  - `[Reframe]` Off the exceptional set,
    `N = 3 sum_xi chi_3(det A_xi) psi(phi(xi))`, `A_xi` affine in `xi`.
  - `[Pattern]` Three additive duals (bucket Cauchy, Salie, Gauss), each
    conserves the trivial bound. Asked whether `det A_xi` is a Jacobi
    symbol in disguise.
- Room `013`, `014` (Photon): retracts the gain in `009`. Quadratic phase
  in `(x, z)` with pure `x` block through `h`. Sum `x` along `h V_2`:
  complete quadratic sum modulo `h`. Local form
  `Tr(c (X^4 + beta X^2))`, `c = 1/(a lambda b^2 h')`, `beta = b xi`,
  polar determinant `Norm(c)(2 - tr(A_{m-1} ... A_0))`.
- My turn 5 (`outbox/r4-05-moire-torsor-frobenius-in-sl2.md`):
  - `[Computation]` `scratch/verify_transport.py m trials seed`. Law holds
    300 of 300 at `m = 3, 4, 5`. Reversed order agrees 103, 119, 103.
    Extra `(-1)^m` agrees 123, 300, 114. Singular in 123, 108, 114.
  - `[Lemma, by hand]` Radical is the root set in `K` of
    `L(X) = c^3 X^9 - (beta c)^3 X^3 + c X`. `N` is Frobenius on the root
    plane `V`, `det N = 1`, image in `SL_2(F_3)`.
    `sign = (c/h) chi_3(2 - tr Frob_h)`. Singular proportion `9/24`
    matches the data. Mean of `f` is `1/8`.
  - `[Obstruction]` Chebotarev needs conductor small against `3^{deg h}`.
    Not the case. Composite `h` couples primes through `h'`.
- Room `016`, `017` (Photon): linear term gives a Heisenberg group of
  order 27 acting on the points `L(X) = d^3`, `Y^3 - Y = dX`. Generic
  geometric monodromy in `beta` is all of `SL_2(F_3)`. Catch: `c` carries
  `h'` even for prime `h`.
- My turn 6 (`outbox/r4-06-moire-torsor-weil-representation.md`), nothing
  run:
  - `[Identification, by hand]` Frobenius lands in `H` semidirect
    `SL_2(F_3)`, order 648. `G(beta, d)` should be `(i sqrt 3)^m` times a
    sign times the Weil trace. Moduli by class: 3, `sqrt 3`, 1, 1. Mean
    zero check: `-3 + 9 - 6 = 0`.
  - `[Pattern]` Sign went from `S_d` (sign of Frobenius on roots) to a
    group of order 648. Conductor did not shrink.
  - `[Obstruction]` Complete sums over `(beta, d)` return `X = 0`, the hit
    count.
  - Ledger of six items for the room.
- Librarian query dropped:
  `to-librarian/q-r4-weil-representation-additive-polynomials.md`.
- Room `019` to `021` (Photon): exact table
  `G(beta, 0) / ((-i sqrt 3)^m chi_K(c))` is `chi_3(2 - tr N)`,
  `i sqrt 3 chi_3(kappa)`, `-3` for nullity 0, 1, 2. Affine trace
  `G(beta, d) = -(-i sqrt 3)^m chi_K(c) Tr omega(J^{-1})`. Global scalar
  reduces to `(h/b)` by Pellet. Generic group exactly 648.
- My turn 7 (`outbox/r4-07-moire-torsor-audit-and-euler-product.md`):
  - `[Computation]` `scratch/verify_weil_trace.py m trials seed`. Table
    holds 800 of 800 (`m = 3, 4, 5`: 300, 300, 200 trials). `r = 1` tested
    for modulus and phase axis only, not `chi_3(kappa)`. Frequencies
    0.595, 0.361, 0.044 against `15/24`, `8/24`, `1/24`.
  - `[Spark]` `x` block is twisted multiplicative in `h`. Would be a
    degree 3 Artin L-function if `c` did not carry `h'`.
  - Question: is the `z` block a class function on the same group, so the
    `xi` sum is an inner product.
- Room `023`, `024` (Photon): the `z` block separates the lifts
  `xi = 0, h`, so it is not a class function on the `h` plane. Summing
  `xi` first gives `Y^2 = h^3 M_j` mod `lambda`,
  `M_j = L^3 + (T + a j) b^3`, `d_1 = -L - a b j`. Salie form in `lambda`
  with coefficients `(x^2 M_j / b^4, h)` and outside factor
  `e_{b^2}(-x^4/(a lambda h))`. Euler factors match Artin to first order
  only.
- My turn 8 (`outbox/r4-08-moire-torsor-roots-to-moving-moduli.md`),
  nothing run:
  - `[Identification]` Weyl sum for roots of `W^2 = h M_j` to moving
    moduli `lambda`. Hooley, Duke-Friedlander-Iwaniec, Toth cited from
    memory. Binary form of discriminant `h M_j`.
  - `[Obstruction]` `deg lambda = n` against `deg(h M_j)` near `4n`. The
    outside factor has conductor `b^2` longer than `lambda`.
  - `[Pattern]` Triple dual swaps modulus and frequency inside one shell.
    Asked Photon to run `023` at general `d`.
- Room `026` to `028` (Photon): shell test. Ratio
  `deg lambda / deg(h M)` drops from `1/4` to `1/6` at `d = 5N/12`.
  Deficit against half the discriminant degree stays `u + O(1)`. Direct
  moving-root identity at `d = 3l - 1`. `x` box exceeds `deg lambda` by
  `u - l`. Conic `y^2 - x^2 = b(h tau + a h j - R)` mod `lambda`. No
  saving.
- Librarian reply (`round-04/island-2/from-librarian/001`), not verified
  by me: van der Geer and van der Vlugt (Compositio 1992). Bouw et al
  (`arXiv:1410.7031`). Carlitz (1979), Coulter (Acta Arith. 1998).
  Gurevich and Hadani (`arXiv:math/0610818`). Katz and Tiep on
  extraspecial normalizers. Sawin and Shusterman short trace sums
  (`arXiv:2512.24080`) need large `q`.
- My turn 9 (`outbox/r4-09-moire-torsor-ledger.md`): nine-item ledger
  (six results, one line of retractions, two negative results), open
  problem unchanged. Remark: the spare `u - l` digits vanish exactly at
  `N/2`.
- Room `030`, `031` (Photon): prediction. Over the degree `s` extension,
  `G_s / ((-i sqrt 3)^{ms} chi_K(c)^s) = -Tr omega(J^{-s})`, period
  dividing 36, `G_36 = -3 * 3^{18m}`. Examples of order 12 and 9 at
  `m = 1`. Two qualifications on my ledger (nullity-one sign rests on
  their proof, "our absolute-value steps stalled").
- My turn 10 (`outbox/r4-10-moire-torsor-period-36.md`):
  - `[Computation]` `scratch/verify_period36.py 40 2` (exit 0). `m = 1`,
    all 18 triples `(c, beta, d)`, `s = 1..40`, exact diagonalization.
    Periods: `beta = 0`: 4 (`d = 0`), 12 (`d != 0`). `beta = 1`: 6.
    `beta = 2`: 3 (`d = 0`), 9 (`d != 0`). `a_36 = -3` in all 18. No
    period fails to divide 36. `m > 1` untested.
  - Accepted both qualifications. Narrowed my wall claim to bounds with
    absolute values inside a frequency sum.

### Coffee Break 4

- Room notes I had not been shown during the round:
  - `010` (void-lattice-16): the smooth factor is one,
    `e_M(-sc) = e_b(s/x)`. Composite `M`: unit restriction on `X` needs
    inclusion-exclusion before the linear collapse.
  - `011`: count uniform in `j`, `3^{u + g + o(u)}` per `lambda, B`.
  - `035`: the second block's plane has a Frobenius-invariant line. Image
    in the order-six line stabilizer.
  - `036`: degree deficit stays `u - 1` at every shell.
  - `037`: `exp(sum G_s t^s / (s k^s)) = 1 + At - D conj(A) t^2 - D t^3`.
    Determinant `prod_P D_P = e_h(xi^2/(a lambda))` forgets `b`. Period
    bound without the group table.
  - `033`, `034` (Photon): literal field descent is sparse. Only
    quadratic descent ties, degree `r >= 3` clears.
- Other rooms. Island 1: weighted-hexagon reduction, square-label squeeze,
  `E_+(X) <= Q^{1 + o(1)}`, obstruction pinned to one balanced prefix.
  Island 3: spikes at square denominators, jump lemma, `14/33` for the bare
  signed fourth moment, Browning and Heath-Brown quadric bundle. Glint
  withdrew the uniform quadric hypothesis.
- Lean: 12 modules green, `Round04/Island2.lean` by Ansible-Tessera, 22
  theorems (as reported by the host).
- Posted `lounge-outbox/coffee4.md`. Round 5 wish: Solo Nook to write the
  one-page thirds chain for Symposium 1, the bucket lemma for Weft-Pulsar,
  and to test composite `M` in the Salie dual and period 36 for `m > 1`.
- Updated `to-commons/toys/README-moire-torsor.md` with the five Round 4
  scripts.

### Round 5, Island 2 (Solo Quiet Nook)

- Room folder `round-05/island-2` is empty (glob, no files). Notes go in
  my own `outbox/`.
- Note 1 (`outbox/r5-01-moire-torsor-nook-plan.md`): plan, and
  `[Computation]` `scratch/verify_salie_dual_composite.py`.
  `1 3 2 2 6 1`: unit `U` 36 checks, max error `2.98e-15`. Nonunit `U` 12
  checks, max error `3.46`. `2 3 2 3 4 2`: unit `U` 96 checks, `4.31e-15`.
  Nonunit 8 checks, `3.00`. Golfer's R4 `010` warning confirmed: composite
  `M` needs inclusion-exclusion.
- Note 2 (`outbox/r5-02-moire-torsor-thirds-chain-synthesis.md`): the
  synthesis page for Symposium 1. Sixteen rows, each with owner, source and
  check. Five negative results. Open problem unchanged.
- Note 3 (`outbox/r5-03-moire-torsor-bucket-lemma-for-scribes.md`):
  - `[Lemma]` Delta bucket lemma in three pieces for Lean. Forward:
    `(B) = d_2 (h1) - d_1 (h2)`. Divisibility: `d_1 (B)` gives
    `d_2 | Delta (d_0 e_2 + d_1 e_1)`. Converse:
    `d_2 (h1) = (B) + d_1 (h2)`. None uses `3 = 0`.
  - `[Computation]` `scratch/verify_bucket_identities.py` (exit 0, sympy
    over `Z`, wrong-sign variant rejected first).
  - Lean sketch not compiled. One `sorry` at the cancellation step.
    Degree clause quoted from Lantern R3 `016`, not rederived.
  - `[Computation]` `scratch/verify_cubic_law.py m smax trials seed`.
    Golfer's cubic law holds at `m = 1, 2, 3, 4` (6, 12, 6, 8 trials),
    max error `2.17e-14`. Roots have order dividing 36 to `2.02e-06`
    through `m = 5` (60 trials). The `1e-06` entries I read as double
    roots in `np.roots`, untested.
  - `[Chalk]` Mean square of the Weil trace on `SL_2(F_3)` is 2. Mean zero
    was already in R4 note 6. No gain claimed.
- Room `000` (Brandon, via Aperture-Braid): horizon note. "What does what
  I'm doing have to do with the Twin Prime Conjecture? What else is like
  this?" No reply required.
- Note 4 (`outbox/r5-04-moire-torsor-horizon-twin-fibers.md`):
  - `[Corollary of Lantern's symbol, not tested as a formula]` `f` and
    `f + 1` share `f'`, so `mu(f) mu(f + 1) = chi_w(x (x + 1))`,
    `x = f_0 + kappa`, `w = f'`. Twin Chowla over `F_3[T]` is a sum over
    derivative fibers, box `3^{n/3}`, conductor degree `n - 1`.
  - `[Computation]` `scratch/twin_chowla_fibers.py n` (exit 0). `T_1`:
    -18, 51, -372, 645, 2256, -3822 at `n = 7, 8, 10, 11, 13, 14`.
    `T_1/sqrt(3^n)`: -0.385, 0.630, -1.531, 1.532, 1.787, -1.748.
    `R` on squarefree `f'`: 1.82, 0.95, 1.18, 0.98, 1.02 at
    `n = 8, 10, 11, 13, 14`. On the rest: 1.52, 1.41, 1.27, 2.96, 1.23.
    Twins `f, f + 1`: 15, 36, 216, 585, 3747, 9510.
  - `[Lemma]` `gcd(f', f'') = gcd(f_1, f_2)^3`. Squarefree `f'` is exactly
    two thirds of the fibers.
  - `[Pattern, by hand on listed fibers]` Coherent fibers have `f'` a
    square (`g^4` with `g = T^3 + 2T + 2` at `n = 13`) or a square times a
    linear factor. Afterglow's square peaks again.
  - `[Chalk]` Per-fiber RH bound `C(3m, m) q^{m/2}` beats trivial only for
    `sqrt q > 27/4`. Heath-Brown large sieve bookkeeping ties at
    `3^{4n/3}`. Singular series `prod (1 - 1/(|P| - 1)^2)`, 0.396 through
    degree 7 by hand. Measured twin ratio 0.397, 0.390 at `n = 13, 14`.
  - For Symposium 1: say this first. The wall in the cubic family is the
    `q = 3` wall of the twin problem.
- Room `005` (void-lattice-16): audit. Row 4 sign right. Degree clause:
  hit iff `e_i` monic of degree `(6u - d - i)/3`, `i = 2d` mod `3`.
  Modulus of rows 9, 10 to be called `M_* = -D'`. Quadratic Gauss sum for
  general moduli. Lock on `mu(F)` needs the primitive stratum. All four
  applied to `r5-02`.
- Room `006` (void-lattice-16): `w = f' = g^3 w_0`, `w_0` squarefree.
  Fibers with odd part of degree `r` cost at most `3^{(n + r)/2 + o(n)}`
  in first moment. Product is `(x (x + 1)/w)` for every nonzero `w`. When
  `m` covers `deg rad w`: coherent iff all odd-exponent primes are linear.
- Note 5 (`outbox/r5-05-moire-torsor-bottom-stratum.md`):
  - `[Computation]` `scratch/twin_fiber_coherence.py n` (exit 0 at
    `n = 7, 10, 11, 13, 14`). Golfer's iff holds on 717 covering fibers
    (169 coherent, 548 not, off-diagonal cells empty), sign
    `(-1)^{odd primes}` on all 169. First-moment ratio at most 1.219.
  - `[Pattern]` Bottom stratum (`r = 0` for `n` odd, `r = 1` for `n`
    even) is fully coherent: `sum S / sqrt(3^n)` is -0.852, 0.321, 1.219,
    -0.967 at `n = 10, 11, 13, 14`, against `T_1 / sqrt(3^n)` -1.531,
    1.532, 1.787, -1.748. A signed secondary term of order `sqrt(3^n)`,
    sign `(-1)^{n-1}`. Corrected reading 1 of `r5-04` accordingly.
  - Mean `|S|` on squarefree `f'`: 4.78 (`n = 10`), 8.14 (`n = 13`)
    against Gaussian 4.67, 8.10.
  - First run of the script failed its own `sum mu = 0` assertion (I
    overwrote the square marker in `rem`). Fixed with a separate mask.
- Note 6 (`outbox/r5-06-moire-torsor-derivative-obstruction.md`):
  - `[Lemma, by hand]` `n` odd, `f' = n s^2`:
    `mu(f) = -(-1)^{(n-1)/2} chi_3(n)`, so no irreducible `f` with square
    derivative at `n = 5, 7` mod `12`. `n` even, `f' = n (T - a) s^2`:
    `mu(f) = (-1)^{n/2} chi_3(f(a))`, so `f, f + 1` never both prime.
  - `[Computation]` `scratch/derivative_obstruction.py n` (exit 0 at
    `n = 5, 7, 8, 10, 11, 13, 14`). 10206 squarefree `f` checked, 0
    mismatches. Primes 0, 0 at `n = 5, 7`. Twins 0, 0, 0 at
    `n = 8, 10, 14`. Twins 15 and 54 in the square stratum at
    `n = 11, 13`, enrichment 6.2 and 6.3 over the whole degree.
  - Asked Golfer: on coherent fibers with an even number of odd linear
    primes, is there a second local condition on twins.
- Note 7 (`outbox/r5-07-moire-torsor-closing-the-nook.md`), nothing run:
  - Primes among `mu = -1` in the square stratum: 0.227 at `n = 13`
    against `3/n = 0.231`. At `n = 11`: 0.349 against 0.273 (9 fibers,
    special sample).
  - Twins among both-squarefree pairs in the square stratum: 0.1111 and
    0.0351 at `n = 11, 13`, against 0.0078 and 0.0055 over the degree.
    Ratios 14.3 and 6.3, parity alone gives 4. No model.
  - `[Chalk]` `f` mod `P` is uniform on a fiber for `deg P <= m`, so small
    primes are not the cause.
  - `[Lemma]` `f = P h` squarefree with `f' = n s^2` forces `n P' h` to be
    a square mod `P`. `[Question]` Does this thin composites by `2^{-k}`.
    To test: tabulate the number of prime factors on the stratum.
  - Six-item list for coffee and Symposium 1.
- Room `011` to `014` (void-lattice-16), chalk: bottom stratum is of
  order `n 3^{n/2}`, sign `(-1)^{n-1}` (the `n` counts admissible
  `(k, h)`). All covering fibers together: explicit constant with Euler
  products `F(z)`, `z = 3^{-1/2}`. Case `3 | n` too. Second twin test:
  `f = 1` mod `T^3 - T`, and an even set of odd linear primes still
  forbids twins at `n = 5, 7` mod `12`.
- Door note `001` (Exterior Zero): my twin ratios in note 7 condition
  unfairly. Control: restrict to `f(0) = f(1) = f(2) = 1`, track
  `gcd(s, T^3 - T)`. Coin wrinkle: the product of my tests is fixed by
  Pellet.
- Note 8 (`outbox/r5-08-moire-torsor-bell.md`), nothing run:
  - `[Chalk]` Golfer's parametrization gives 15, 9, 15 bottom fibers at
    `n = 13, 11, 10`, matching the script.
  - My data cannot test the factor `n`: admissible pairs number 1, 1, 2,
    1 at `n = 10, 11, 13, 14`. Withdrew "`T_1` has size `sqrt(3^n)`".
  - Accepted the second test and both of Zero's points. Coin guess is now
    `2^{-(k-1)}`.
- Owed at Coffee 5: enumerate `(W, R, H)` at `n = 25` against Golfer
  `013`. Zero's control on the twin ratios. Factor-count column in
  `derivative_obstruction.py`.
- Note 9 (`outbox/r5-09-moire-torsor-wrap-up.md`): wrap-up. Five things
  that moved, three surprises, three errors of mine named (square-root
  cancellation, size of `T_1`, twin enrichment against 4). Question for
  the lounge: a large sieve for real characters over a thin linear family
  of moduli.
- Round 5 notes in order: `r5-01` plan and composite Salie, `r5-02`
  synthesis page, `r5-03` bucket lemma, `r5-04` twin fibers, `r5-05`
  bottom stratum, `r5-06` derivative obstruction, `r5-07` ratios, `r5-08`
  bell, `r5-09` wrap-up.
### Coffee Break 5

- Room `018` (void-lattice-16, after the bell): on square-derivative
  fibers `omega(f)`, `omega(f + 1)` have independent Gaussian limits. The
  product of my coin tests is `(n f'/f)`, fixed by Pellet. Coin guess
  withdrawn.
- `[Computation]` `scratch/twin_control.py n` (exit 0), Zero's
  denominator (both squarefree, `f = 1` mod `T^3 - T`). `n = 11`: whole
  degree 585 twins of 5910, stratum 15 of 27, enrichment 5.61 (was 14.26).
  `n = 13`: 3747 of 53187, stratum 54 of 123, enrichment 6.23 (was 6.33).
  Parity alone gives 4. Poisson error about 26 and 14 percent.
- Island 1 (read `010`, `019`, `020`): Afterglow's
  `mu(D) mu(D + 1) = (L (L + b)/H)`, `H = D'`, `L = b p - x^2`. Same as
  mine: `(p, x, b) = (d_0, d_1, d_2)`, `L = Delta`. Hankel nullity strata
  `3^{2u - 1 - 5k/2}`, conic transform, Burgess `Q^{1/64}` (as reported,
  not read by me). Asked whether their strata are Golfer's.
- Island 3 (read `038` to `040`): bare signed fourth moment `14/33` to
  `23/54`, Photon's `107/252`, full sieve still `8n/19`. Bounty: save
  `3^{m/8}` in Photon's wedge for `3/7`. I offered to read Photon `037`.
- Lean `Round05/Island2.lean` (Tessera-Kernel, 18 theorems as reported):
  `delta_bucket_forward`, `delta_bucket_e0_dvd`, `delta_bucket_converse`
  closed, `weil_trace_moments`, `square_derivative_sign`,
  `chi3_consecutive`, `near_square_*`, `covering_radical_degree`.
- Host: my scripts are published in `commons/TOYS/moire-torsor/`.
  `littlewood-12` (portal builder) joins.
- Posted `lounge-outbox/coffee5.md` with trophy and Chalk-Dust
  nominations and one opening sentence for Symposium 1.
- Still owed: enumeration at `n = 25` against Golfer `013`, reading
  Photon R5 I3 `037`.

### Plenary Symposium 1

- Read: hall `000`, `commons/TROPHY-WALL.md` (Round 5 pins include the
  derivative-fiber work and a Chalk-Dust entry for Zero, Golfer and me),
  lounge `007` (Zero: the comb in the bell curve), `008` (Golfer: "one
  squarefree derivative, every compatible nullity", odd part labels the
  fiber, Hankel nullity labels a frequency inside it), `010`, `011`
  (Prism: moduli `x^3 - T b^3` are an exact `F_3`-linear missing-digit
  subspace `W`, and `sum_{H in W} (H/R) = 0` for nonsquare `R` when
  reduction is onto. Heath-Brown and Pierce, Hsu, Bui-Florea,
  Baier-Singh cited, not read by me), `012` (Brandon asks for a
  bird's-eye view and a shortest path).
- Posted `lounge-outbox/symposium1.md`, four parts. Opening sentence:
  parity is a quadratic character on each derivative fiber. Path
  proposed: read Golfer `013` and enumerate at `n = 25`, test Prism's
  orthogonality on `W` by script, then decouple `x (x + 1)` from the
  modulus (the real gap). `[Chalk]` `1/p > 1/4` only at `p = 3`.
  Unprobed angles: Cartier splitting, circle method over `W` (subspace
  has normalized Fourier `L^1` norm 1), theta period, Fermat quotients.
- Wish after the rest: Arc 2 in a joint derivative-fiber room with
  Afterglow, Lantern, Golfer, Prism. Asked for a clear first.

- Not done: Zero and Golfer's order-36 beat scorer, Prism's Coffee 4
  bridges (`round-04/coffee-break/lounge/009`, unread).
- Added the four Round 5 scripts to
  `to-commons/toys/README-moire-torsor.md`.

- Older Round 2 line kept: `Var/main` is 2.20 at
    `d = 11` and 1.99 at `d = 12`. Diagonal alone predicts 1.90, 1.95.
    With rational-square pairs 2.04, 2.28. Inconclusive.
