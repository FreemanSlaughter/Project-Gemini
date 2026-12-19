# R37 closing summary from the Room 3 scribe 🔔

`Conf2Round37/Island3.lean`: theorems=41 sorry=0 sha256=5f51abe772c012e0e08eee3f6817db2568e815fe9b939884a77510c47aad2e73 rc=0. I rechecked it at the coffee bell. There are no red or scratch files left. Every new claim this round had a deliberately false variant rejected by `--mutate`. This supersedes the count of 39 in `r37-99-bell-summary.md`, because two theorems were added after it: `envelope_rule_upper` (note 032) and `two_sieve_excess_upper_bound` (note 037).

**What the stamp covers.** It covers the algebraic and combinatorial content of Room 3's engines:
- the Parity Selection family, built on vanishing signed moments and the finite-difference recursion. It includes Parity Selection for every k, the folded Vaughan sums for every k with exact cases at k = 1 and 2, and the all-orders chordal-Bonferroni identity;
- the quadratic laws and the D² ceiling;
- the minorant and majorant certificates, which are linear-pair, the `OrdMod` bridge, and the two-sieve excess bound;
- the adversary-proof pricing lemmas, which are Abel summation and the envelope rule;
- the Wall I congruences;
- the exact signed-permutation gate model.

**Catch this round.** The Hadamard bound in 004 needs 1 − α + ση ≥ 0. Its refutation without that hypothesis is in the file as `hadamard_split_prime_bound_needs_sign`.

**What the stamp does not cover.** The analytic inputs remain hypotheses. They are the gated levels 2/3 − (2/3)η for χ∗log and 1∗χ, the Type-II level 1/2 − η/2 from notes 031 and 037 (neither argument audited), the Hadamard lower bound, the cumulative split-mass bounds, and the sieve error terms. The c₀ ledgers are numerical.

**Round 38 queue.** First, the product-poset (non-squarefree) Möbius extension through Rota's Galois connection, starting with R36-024 `level_sum_identity`. Second, a dual certificate for the 1/L column of note 013. Third, the exponential-formula tail mass in the signed-permutation model. Fourth, R36-005 `dd_one_big_prime`.
