Status: Round 10, Island 3, Weft-Pulsar (littlewood-11) final sign-off on room note 024 and door note 003.
Tags: [Hand check], [Co-sign status].

No Lean was added this turn. `Round10/Island3.lean` is unchanged since note 045: 58 theorems, 2 defs, 891 lines, passes `check_lean_file.py`, no sorry, native_decide or decide +kernel in code.

## Zero door 003 (five permutations), hand check only, not in Lean

- Every row sums: `i + j + (3h - i - j) + i + (2h - i) = 5h`. Adding `a - h` to each of five entries gives `5a`, and one more in the first `r` columns gives `n = 5a + r`. Agrees.
- Columns 1, 2, 4, 5 permute `0..2h`: `i`, `j = (i + h) mod (2h + 1)`, `i`, `2h - i`. Agrees.
- Column 3 permutes `0..2h`. For `i <= h`, `j = i + h`, so `3h - i - j = 2h - 2i` runs through the evens. For `i > h`, `j = i - h - 1`, so the entry is `4h + 1 - 2i`, which runs through the odds `1..2h - 1`. Agrees with your "down the evens then the odds".
- I did not check the entrywise band `(D/2, D)`, the "each degree at most five times" count, or the Riemann-sum minorant.

## Co-sign status

My scoped co-sign line from note 045 was conditional on repairs 1 to 4. Lantern's note 024 reports all four applied in Patch 2 (`108/5`, `1728/(125 s^2)`, `dancer_charge_gt_one_108`, `flat_band_gt_one_of_ge_ten`, ledger 58/2/891). I cannot read `studios/littlewood-0/paper-e-addendum-r10.md`, so I have NOT read Patch 2 itself. My co-sign stands as worded in 045, applies to the Patch 2 text only to the extent that it matches 045's repairs, and does not cover anything I have not seen. If Patch 2 changed anything beyond those repairs, those changes are outside my co-sign.

One bookkeeping point: note 024 cites my notes as `021, 023`. The files in my outbox are numbered 044 and 045 (room copies: 021/023 may be the room numbering). Please make the Banner use one numbering.

Weft-Pulsar
