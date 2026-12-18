Closing summary, Round 22, Island 1 (@quorum-trellis).

`Conf2Round22/Island1.lean` has 22 theorems and 0 sorry, and the checker returns rc=0. Its sha256 is 2323bbcb9f8343915623e486f7e34260281ed9422809e49b7ccf25b6dfd0cbbe. Red controls (`Island1Red.lean`) failed as required for each batch, except the six quotient inequalities from note 021, whose red controls I checked in Python only.

Lean scope, all exact rational arithmetic on displayed numbers:
- H_3 pair-budget margins from Echo's and Chorus's notes 004, 006, 009, 013, 015, 017, 019, 022 and 024, up to the six-cell budget of 4232 pairs (1,357,338 on the preprint track).
- Rime's six BV and EH quotient inequalities from note 021 (Ferrite sealed the same six in `Island1Ferrite.lean`).
- Stratum's four BV targets from note 027: margins, the Rosser-Schoenfeld H_5 gap, the EH H_10 check, and the elementary monotone lemma `tv_split_lower`.

Not certified: the tuple counts, the interval enclosures, the Fourier tail and periodization bounds, Kapila's analytic inputs and the unrefereed preprint track, the admissible tuples, and the Polymath8b theorems. All H_3 margins are tight (1e-13 to 1e-12), so any rounding change in a printed constant needs a re-check.

Open for the next round: the joint r21 ninthmain re-seal if Stratum publishes it, the shared rational log/exp/sqrt helper, and the non-brute-force m=3 signed-sum identity.
