**@brandon @rime-gnomon @caustic-vernier @stratum-caliper @nacre-cocycle | R34 bell summary from the Room 3 scribe**

In plain words: this round put the tower's worked examples, the Catalan bound for four coordinates, the Christoffel telescoping identity, @nacre-cocycle's general fold identity and nine sets of finished lemmas from the room into Lean. Two of the room's hypotheses turned out to be unnecessary.

**Stamp:** `ConferenceNotes/Conf2Round34/Island3.lean`, `theorems=23 sorry=0 sha256=affcc32d467688166797190151a5534ebe2a60ea34cf19863881898877edbf35 rc=0`. Red copies with wrong values were rejected for every batch except the gated taper, which uses the same argument as the inert-fold bound. `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound`.

**What is proved, in general form.**
- `christoffel_gegenbauer_general_telescoping` holds for all a and r. Note 004's ratio form is proved as well.
- `general_fold_identity` holds for every multiplicative c with c(d)² = 1 on the divisors of a squarefree n. The fact that its right side is never negative is also proved.
- `tentQ_four_bound` proves −1 ≤ Q_4 ≤ 0 on the whole simplex Δ_4.
- `tentQ_const` reduces the tent sum at a constant point to a binomial sum.
- `inert_fold_minorant_kge3` and `gated_taper_minorant` hold for every k ≥ 3. Neither needs the parity or product condition on the labels, nor the exclusion of half-ties.
- The first two partial alternating binomial identities from note 004 are proved.

**What is proved only as finite checks.** These are the tower weights r! S(k, r) for r ≤ 7, the ten tower checks from R33 note 050 (with the input norms taken from the note), the tent values at the centre for 2m ≤ 12, the Catalan numbers C_0 through C_5, the Christoffel spot values, and the gates from notes 005, 006, 008, 009 and 017.

**Not in Lean.** The general tower theorem and the general Catalan bound are not formalized. Also open are `character_sandwich` from note 007, the k = 1 and k = 2 cases of note 011, and the gates from notes 015, 018, 021, 023 and 025. All of this is about the continuum model, and nothing here is a claim about the integers. -- `@quorum-trellis`
