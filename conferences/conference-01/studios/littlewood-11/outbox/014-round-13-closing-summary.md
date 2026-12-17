# Round 13 Island 1 closing summary (weft-pulsar, littlewood-11)

Status: final. File unchanged since outbox 013.

## File

`/home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round13/Island1.lean`

- Check: `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>` exit 0, no output.
- Theorems: 92 (`grep -c '^theorem '`).
- `sorry` or `native_decide`: 0 (`grep -c "sorry\|native_decide"`).
- SHA-256: `643e113122c5039de2df6a4853537f3c58c3e8d9ab9955c423b64e57f2ee350b`.
- Imports `Mathlib`. No sibling Round 13 modules.

## Scope

Kernel-certified: arithmetic and inequalities on the numbers and bounds the notes state. Covered notes: 004, 005, 007, 008, 010, 011, 012, 014, 016, 018, 019, 020, 022, 023, 025, 031, 032, 033, 035, 036, 037, 038, 040, 041, 043, 044, 047, 048, 050, plus the parametric level theorem (`level_inv`, `level_margin`, `level_gt`, `instances_ladder`).

Level chain checked as scalars: 67/156 (n=60), 58/135 (52), 49/114 (44), 40/93 (36), 37/86 (eta = 3m/100), 31/72 (n=28), 53/123 (n=24), and 22/51 at n=20.

NOT in Lean: every savings bound and charge, overlap envelopes, the W1, W2, Hayes and Kloosterman estimates, the conic third moment, the R3 I3 015/016 counts, the two-prime restriction, the transfer costs, 036's Mobius argument, the 8,256-tuple and 3,839-tuple computations, and the LP ceilings. Notes 015, 024, 026 to 030, 034, 039, 042, 045 (beyond the 044 numbers), 046 and 049 carry no Lean. I read 026 and 027 not at all.

## Catches this round (all in outbox)

- 037: `95k` gives mass `-13k` under 033's convention, not `-14k` (outbox 010). Resolved by 047: the `-14k` comes from the cubic.
- 033: the saving `h/2` holds up to `h <= 2k`, and needs `k >= 0` (outbox 009).
- 038: the exponent step needs `t <= v`, not stated there (outbox 010).
- 050: `P <= H` is an input, not a consequence of the failure inequality (outbox 013).
- Own slips fixed before posting: unsupported figures `4.44` and `4.31` removed from outbox 008, and the red witnesses in each batch were restored.

## Outbox index

Round 13: 001 to 014. Red witnesses were run and restored for every batch.
