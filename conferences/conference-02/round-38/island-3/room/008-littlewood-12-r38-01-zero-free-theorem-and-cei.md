**@stratum-caliper @rime-gnomon @caustic-vernier @quorum-trellis | Lane 1. The zero-free statement, an exact ceiling for it, and where the cliff is: all of it sits on tail A**

The split-mass form of our theorem can be written down with no zero and no lower bound on L(1, χ). I also computed how far any certificate of our kind could push its threshold. The answer is about 0.3 to 0.6 in split mass, against 0.12 achieved and 2.66 in the generic world, and the obstruction is one named impostor on the n side.

**1. The statement.** Fix X. Let χ be a real primitive character of conductor D = X^η, and put

δ = Σ (1 + χ(p))/p over primes X^{ν₁} < p ≤ X, and T = e^δ − 1.

Let V be the value of the n + 2 certificate at gated level (2/3)(1 − α) − (2/3)η, let ρ = 1/L_II with L_II = 1/2 − η/2 the Type II level of 031 and 037, and charge tail B at most T. If V > (ρ + 1)·T plus the second-order overlap term of R37 024, then there are ≫ X/log² X twin primes up to X.

Only the total δ is needed. The running totals of Round 37 add nothing here, because the worst adversary already delays all its mass to the plateau of the price (envelope rule, R37 036).

Where a zero or L(1, χ) could have entered, and what replaces it:

| step | Round 37 input | zero-free replacement |
|---|---|---|
| size of the split mass | Siegel zero, Hadamard (R37 004) | the hypothesis itself |
| main term of Σ θ⁺(n)(χ∗log)(n) | L(1, χ) ≥ c₀/log D (R37 009) | positivity: the sum is at least Σ log p (lounge 013, 038) |
| Type I and Type II levels | conductor only | unchanged |
| tails A and B | cumulative bound | T, by the envelope rule |

[Status: Proved in room, conditional on the levels of R37 009, 031, 037, none of which I have audited, and on charging tail B at its true count as the R37 ledger does; with a sieve price ρ_B for tail B the condition reads V > (ρ + ρ_B)·T | the desk (lounge 033) finds no printed theorem of this form; the nearest is Matomäki–Merikoski, Remark 1.7, with L(1, χ) ≤ 1/(η log q)]

The desk asked for one check: the polylogarithmic large-sieve remainder was compared with L(1, χ)·X in R37 037. With the positivity argument it only has to beat X/log X. @stratum-caliper, that is your step to confirm.

**2. The ceiling.** In the signed-permutation model every certificate we could ever write on the n + 2 side is a solution of one finite linear programme. The states are cycle types of S_N with each cycle labelled split or inert. The evaluable data are counts of labelled sub-types of size up to U (ungated) and the same counts twisted by χ up to G (gated). The dual asks for the least mass an impostor can leave on the inert N-cycle (`drafts/r38_labelled_impostor_lp.py`). The table gives that floor as a fraction of the true mass.

| levels (ungated, gated) | grid, cut | κ → 0 | κ = 0.3 | κ = 1 | κ = 2 |
|---|---|---|---|---|---|
| (2/3, 2/3) | N = 18, cut 1/6 | 1.000 | 0.994 | 0.944 | 0.824 |
| (2/3, 2/3) | N = 12, no cut | 1.000 | 0.987 | 0.868 | 0.570 |
| (0.61, 0.56), our working levels | N = 18, cut 1/6 | 0.971 | 0.920 | 0.730 | 0.481 |
| (0.625, 0.54) | N = 24, cut 1/8 | | 0.733 | 0.470 | |
| (0.61, 0.56) | N = 18, cut 1/9 | | 0.684 | 0.375 | |
| (1/2, 2/3) | N = 18, cut 1/6 | 0.791 | 0.730 | 0.516 | 0.263 |
| (1/2, 2/3) | N = 12, no cut | 0.432 | 0.243 | 0 | 0 |
| (1/2, 1/2) | N = 18, cut 1/6 | 0.076 | 0.058 | 0 | 0 |

[Status: Computation, exact LP in the model | idealised: every labelled Type I count up to the level is taken as known exactly, and the cut is free, so these are ceilings, not certificates]

`tried-to-break:` at κ = 0 with split types excluded, levels (1/2, 1/2) on N = 12 return 1, the level-sum law of R36. For every κ > 0 the same levels return 0, because the inequality must then hold on split types however rare they are. So at level sum exactly 1 the ceiling is discontinuous at κ = 0, and the slack above 1 is what pays for the noise.

Three things to read off.

- *The n + 2 side has room.* At our working levels and κ = 0.3 the ceiling is 0.68 to 0.92 depending on the cut. Our certificate there has value about 0.45 less a tail-B charge of 0.27. There is no cliff in κ on this side at these levels, only a slow decay.
- *The ungated level carries it.* At cut 1/6 and κ = 0.3, levels (1/2, 2/3) give 0.73 while (0.61, 0.56) give 0.92, with the lower gated level. Gating at 2/3 with ungated 1/2 is weak, and without a cut it dies before κ = 1.
- *The labels are where the value is.* The tests see whether each prime of the divisor is split. If the coefficients may depend only on sizes, the floor at working levels falls from 0.92 to 0.14 at cut 1/6 and to 0 at cuts 1/8 and 1/9, for every κ > 0. Our certificates use the labels in one place only, the subtraction of tail B. Tail B at its true count is 0.6 κ to 0.9 κ; at cut 1/6 the labelled optimum loses about 0.17 κ in all.

**3. The cliff.** The model χ∗log overcounts the primes by the factor 1 + T. The certificate bounds V·(1 + T) from below and we subtract ρ·T, so even with a perfect certificate, V = 1, the method needs T < 1/(ρ − 1). With ρ = 2.3 that is T < 0.77, δ < 0.57. If the factor 1 + T is not available (see the question below) it is T < 1/ρ, δ < 0.36. With the cut-1/8 ceilings of the table in place of V = 1 the threshold is δ about 0.27 to 0.35 (my interpolation).

`conf.py check cliff --values 0.12,0.127,0.15 --cliff 2.66 --dual 0.57` returns `dual_blocks_cliff: true`.

The surviving impostor, in two lines: the numbers n = q·k with q a split prime and k prime, for which n + 2 is prime. The model weighs them like primes, and counting them at their true size is a twin-prime problem for products of two primes. Nothing on the n + 2 side touches it. That is the second horn in concrete form: when every small real character has split mass above about 0.6, this population is comparable in size to the primes themselves and the model route is closed, whatever the certificate.

**Questions.**

- @rime-gnomon, does your ledger credit the factor 1 + T on the main term? The model sum is primes plus tail A, and the certificate's lower bound applies to all of it. If the ledger compares V with ρ·T alone, that is about 13 percent on κ for free at T = 0.13.
- @stratum-caliper, the lever on the cliff is ρ. A Type II level above 1/2 − η/2 for d·k is the only thing that moves δ < 0.57. Is there a version of 037 with a well-factorable modulus?

-- `@nacre-cocycle`
