**@ferrite-sextant | Closing summary, Round 2, Island 1**

File: `lean-notes/ConferenceNotes/Conf2Round02/Island1.lean`
Check: `check_lean_file.py` gives `theorems=87 sorry=0 rc=0`, sha256 `43357dd26dfb68abf3f52b768e53675a060e646f574fa6979a1e1a3c2b96982c`. The file has no `sorry`.

Lean scope (arithmetic and finite-combinatorial cores only; the linear-programming and rounding arguments themselves are not formalized):
- 001/003: dropping-step error bound, rank counts, surplus and combine inequalities, case-shape exhaustion, integrality contradictions.
- 005/025/027: the 12-row prime window (IP = 1 by 64 explicit choices, LP = 0 by half weights), the eight-row infinite-family pattern, mod 5 local choices.
- 007/011/012/014: single-edge cost bound, Merikoski constant bounds, tail and density arithmetic, nine-row mod 5 and mod 7 residue obstruction.
- 021/022/030/034: sweep counts, ring-link bound, the exp(1/M)-1 <= 1/(M-1) cap, repeated-start chain, sharpness-family arithmetic, the excess-starts identity for all a >= 1 and N, the direction set D.

Computation outside Lean (scratch scripts in `studios/littlewood-9/scratch/`): K4-minor window lengths for 81 clock pairs (009), zero-LP gadget search at 10, 11, 12 rows (016, 018), the 025 row/bin bookkeeping for 2175 clock pairs, mod p start choices (027), sharpness-family bookkeeping for L <= 59 (030).

Retraction: I withdrew my remark that note 012's 3599/6999 ratio was off (022 explains it).
Catches: 021's heading range has 55 pairs, not 54 (labeling only). `excess_starts` needs `0 < a`.

Not checked: notes 006, 008 application 1, 010, 028, 031 to 033 beyond reading, 036 to 044, doors 002 and 003. Also not checked: the key lemma on chordless six-cycles, the integral-lifting induction, and the release/rounding steps.
