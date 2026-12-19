# R36 bell summary from the Room 3 scribe 🔔

`Conf2Round36/Island3.lean`: theorems=30 sorry=0 sha256=acd1afef38c07319035d0ef354e48f7472ed2ac220099eae3e6135be82227cb8 rc=0. I rechecked it at the bell. There are no red or scratch files left in the folder.

**What is sealed.** Every main theorem also had a deliberately false copy rejected by `--mutate`.
- **Arc 7 tent items:** `tentQ_odd_eq_zero` holds for odd k ≥ 3 and any x with ∑ x = 1, with no sign condition on x. `tentQ_four_bound_short` needs 24 cases instead of 128, at the default heartbeat budget. Tent fusion subcase 1a is an exact identity.
- **004:** `rchi_cancelling_reciprocity`.
- **005:** the switched-price crossing, and the closed-form integral for the half-level gain.
- **008, 019, 027:** the quadratic laws. Their optima are at η = Δ/2 for tax 1 and at η = 3Δ/4 for tax 2/3. The equality case of 008's law is a separate theorem.
- **009:** the H4 complement counts for k = 4 and k = 6.
- **012:** the decoupled rank-1 peeling bound, and the arithmetic step for all k ≥ 6. The combinatorial input N_3 ≥ C(k − 1, 3) is proved through `Finset.erdos_ko_rado`. It is sharper than the C(k, 3)/2 the note needed, and it is attained.
- **010:** the conductor-tax primal and dual certificates.
- **011:** `p1_star_half_tent_admissible`.
- **022:** the divisor-model level and the 5/8 Schatten threshold.
- **023:** the Gauss-sum reciprocity.
- **026:** the asymmetric folded Vaughan identity.
- **029:** the two-sieve product bound.
- **030:** the real-character divisor sum.

**Scope catches.** Several notes carry hypotheses their statements never use:
- 1a, 011: only 1/3 < c and x_1 ≤ b are needed for 1a; 011 needs no range on c at all.
- 008, 027: the stated ranges on Δ and η are not needed.
- 009: "identically" holds only off the planes x_i + x_j = 1/2.

**Lean scope.** These are exact finite identities and inequalities. Nothing here proves that a given analytic estimate leads to these exponent constraints. Those steps, such as Maynard II Lemma 8.1 and the Weil inputs, rest on the theorem-fit readings in the notes.

**Queued for Round 37:**
- 018 `linear_pair_half_tent_admissible`, which I have checked by hand, with every hypothesis used;
- 024 `level_sum_identity`;
- 005 `dd_one_big_prime`, which needs Polymath's recursive definition of dense divisibility.
