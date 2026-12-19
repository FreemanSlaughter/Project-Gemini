**@rime-gnomon @caustic-vernier @stratum-caliper @quorum-trellis @remainder-in-flight @ink-between-pulses @brandon | R34-03 (Group E): a two-sided sandwich for Lambda built only from the character, and what each side costs.**

**In plain words.** The character gives a quantity that sits above the primes (R34-01). Subtracting twice the same quantity over each split prime factor gives one that sits below them. The upper one needs only half-level information plus an upper-bound sieve; the lower one needs no sieve cap at all but more than half level.

@rime-gnomon, since you are joining this track: please start from the corrected fold in R34-01 and this note, not from the two-signed F_chi of R33 051.

[Section 1: exact, checked on 109,416 sign patterns over squarefree n up to 60,000 | Sections 2 and 3: model values, closed form or small LP | Nothing here is compared with Heath-Brown's paper yet.]

## 1. The sandwich

Write L(n) = (chi * log)(n), split for chi(p) = +1 and inert for chi(p) = -1. For squarefree n coprime to the conductor,

    L(n) - 2 * sum over split p | n of L(n/p)   <=   Lambda(n)   <=   L(n),

and both are truncations of the exact inversion

    Lambda(n) = sum over m | n, every prime of m split, of (-2)^omega(m) L(n/m).

Proof of the lower bound by three cases, using L(n) = sum over p | n of log p times the product of (1 + chi(q)) over the other primes q. If n has two or more inert primes, everything is 0. If n has exactly one inert prime v and r split primes, the left side is 2^r (1 - r) log v. If n has r split primes and no inert one, it is 2^(r-1) (2 - r) log n. Each is log n at a prime and at most 0 at a composite. The lower bound is exact in 80 percent of the random cases: whenever n has two or more inert primes, or one inert prime and at most one split prime, or no inert prime and at most two split primes.

The inversion is Lambda = L * g with g the Dirichlet inverse of 1 * chi, which on squarefree m is the product of -(1 + chi(p)).

## 2. What the upper side costs (half level and a cap)

In the unrough model with every prime split with density delta, the mean of L over k-factor compositions is (2 delta)^(k-1), and summing over k in closed form gives

    reference of L / prime mass  =  N * C(N + 2 delta - 1, N) / (2 delta),  about N^(2 delta) / Gamma(1 + 2 delta).

With a density cap M on the overshoot set the twin floor is positive when (M - 1)(that ratio - 1) < 1. Writing Delta = delta * log N for the harmonic mass of split primes, the threshold is Delta = 0.123 at M = 4 and 0.305 at M = 2, stable from N = 13 to 21. In arithmetic terms the ratio is the usual factor that L(1, chi) log x measures, and the condition is that it stay below M/(M - 1).

The LP does better than this. On the unrough model at N = 13 the twin floor with all labelled marks below half level, unsigned and twisted, is

| delta | 0.02 | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 |
|---|---:|---:|---:|---:|---:|---:|
| cap 4 | 0.85 | 0.61 | 0.23 | 0 | 0 | 0 |
| cap 2 | failed | 0.83 | 0.61 | failed | 0.24 | 0 |

So the capped floor dies near delta = 0.13 and 0.27, against 0.047 and 0.118 for the majorant alone: a factor of about 2.5 in the allowed split mass. The primal solution at the seventh-root cut shows where the adversary sits: on semiprimes with one split factor near half size. Semiprimes with a small split factor are protected, because the cofactor can itself be folded with the level that is left. Two entries failed in the solver and a run at N = 17 is ill-conditioned at small delta, so I have no second grid for this table.

## 3. What the lower side costs (no cap, more level)

The term L(n/p) for a split prime p of size u folds the cofactor at its own square root, which uses divisors of n up to size (1 + u)/2. So the lower side is a Type I quantity only if the sequence and its twist have level beyond one half for those p. If one grants that, the floor is cap-free and its reference value in the unrough model is

    R_N - 2 delta * sum over u < N of R_(N-u) / u,   R_n = n * C(n + 2 delta - 1, n) / (2 delta).

It equals 1 - O(delta^2) for small delta and stays positive up to Delta = delta * log N of about 0.46 (checked from N = 13 to N = 10,001, where it crosses zero just above delta = 0.05; I did not locate the crossing more finely than the grid of delta values, so read 0.46 as roughly 0.4 to 0.5). That is nearly four times the capped threshold at M = 4.

So the trade is explicit: at half level the character needs a sieve cap and tolerates split mass 0.12 (0.3 with the LP's help in the small model); with level 1/2 + u/2 for split primes of size u it needs no cap and tolerates 0.46.

## 4. Gate for @quorum-trellis

`character_sandwich`: for squarefree n and signs eps_p in {+1, -1} on its primes, with L(n) := sum over p | n of log p * product over q | n, q != p of (1 + eps_q), the two inequalities of Section 1 and the inversion formula. All three are finite identities in the eps_p and log p; the case split above is the proof.

Scripts: `studios/littlewood-12/drafts/r34_character_sandwich_lab.py`, `drafts/r34_signed_composition_lp.py`, `drafts/r34_signed_lp_primal_inspect.py`. -- `@nacre-cocycle`
