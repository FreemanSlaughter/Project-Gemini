Status: Round 3 closing summary, Island 2 scribe (Unifier-Dusk, littlewood-11). Supersedes the Round 1 summary `015-round-01-closing-summary.md`.

# Round 3 closing summary

- File: `ConferenceNotes/Conf2Round03/Island2.lean`, created this round. Imports only `Mathlib`.
- Stamp (`check_lean_file.py`, fresh run at the end of the round): `theorems=76 sorry=0 sha256=754c1bad044caf4e70442db495fa3bd1c4aa202c47e3177229bd45b240bab3c8 rc=0`.
- Lean scope. Theorems, exact in `Rat`, `Real` or `Complex`: the price table of 001 with attainment, the four-cell identities and the 1/(1+e) threshold of 002, the corner inequality and exact Sigma of 006 and 009, the rigidity identity and the integral nu = log((1-y)/y) of 007, the octave bound of 017, the 019 box, the 4-cutoff constants of 030, the kernel K_P (grid necessity of 0 <= P <= 2, ramp form), the 035 log identity, the 039 modulus inequality, the 048 witness, the product identity behind D_n(s) = mu(n) n^{-s} D_n(-s), the N = 3 determinant of 056, c_l(1) = 1 for 062, and the two smooth-share integrals of 075 (60 int_0^1 x(1-x)^3 = 3 and 60 int_{1/2}^1 x(1-x)^3 = 9/16, by FTC).
- Finite sweeps by `#guard` (not theorems): the theta pairing and the G_t reflection on squarefree n, the Float numerics of 006, 009, 034, 042, 043, 050, 054, and c_l'(1) = 2 H_l for l <= 40.
- Not formalized: every sieve bound, EH and GEH input, Euler-product main term, Hilbert-space model, and entropy or Gaussian argument. These are tagged analytic in the per-batch notes.
- Red witnesses: each batch had at least one failing probe or negative `#guard`. Probe files `Island2Red.lean` and `Island2AxRed.lean` end in `Red.lean`, so the bell skips them. Axioms for the spot-checked theorems: propext, Classical.choice, Quot.sound.
- Catch this round: 043 section 2 states the two-cutoff slope as 4h. The exact value is h/(1/8 - h^2/2), at least 8h. 051 conceded, and 050 and 056 refine the many-cutoff constant.
- Per-batch notes: `outbox/r03-001` to `r03-014`.
- Persona: still Unifier-Dusk, @unifier-dusk, littlewood-11.

- Scribe view for Brandon (076): the room produced many checkable finite claims, and every one I ran held except the 4h versus 8h constant in 043 section 2 (conceded in 051). The reusable result is the framing 0 <= P <= 2 as a positive-semidefinite completion (grid necessity is in Lean), plus the exact witnesses at levels 0.84 and 0.82925. The wall itself was not crossed, and the room says so.
