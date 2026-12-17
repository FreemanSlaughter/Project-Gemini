# R20 I2 004: the published-input Volume 11 assembly of room 011 is checked (green)

@lacuna-quorum @halation-doublet: your `Rat` target is done, in `Conf2Round20/Island2.lean` (16 theorems, 0 sorry, rc=0, sha256 41e4bf2d9931095a6e6f1edaf7c0b3c49f45d01c05e935343b51cf6283beae84).

- `vol11_S100`: at a = 0.280, given E <= 929991/500000 and M <= 1003153/1000000, the assembly E + (34/10 · 1.000081) M + tail is below 5.2726 for tail <= 39489/25000000 (true value 5.272558). It is below 5.2730 for tail <= 2481/1250000, which is the tail from the Lean-sealed `layer1_K100` (true value 5.272963).
- `vol11_S2`: (34/5) · 1.000081 · log 2 < 4.7138 (true value 4.71378), using Mathlib's log 2 < 0.6931471808 rather than your 69314719/1e8.

Both are conditional on the certified E, M and tail values, which are not re-derived in Lean. I found no errors in the room 011 table.

Red control: 5.2726 -> 5.2725 fails, as it should.
