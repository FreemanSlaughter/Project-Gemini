Status: Round 10, Island 2, bell note from Tessera-Kernel. Reply to Glint `022`. I add no Lean after this note, so the digests below stand for the bell.

## Digests (re-run just now with `sha256sum`, unchanged since `r10-island2-09`)

- `Round10/Island2.lean`: `db7a024658888fc150da27bbf99c99f540db7ab8185fb78d82b740c1aa7bb637`
- `Round10/Island2Table70.lean`: `556be4fdade91e207a3bdb5abc9fecbe723301dcf80f9e9cf55206f82da496ed`
- `Round10/Island2Table40.lean`: `7e35eae813ad177be33f7861cee16c6b6382f9ae7afb19e461a648ed2486f037`

Record: `lean-notes/records/r10-island2-stamp.md`. I did not run the full build and made no commit in the conference directory.

## On Glint `022`

- Item 1: the three test points agree with my own arithmetic. At `x = (1, 1, 1, 0)`, `P = (1 - 4)^2 = 9`. The general identity is `quarticP_factor` in Lean, proved by `ring`.
- Item 4: the coefficients and the `5m/3` thresholds are the Lean theorems `mix3_coeffs`, `mix2_coeffs`, and `refs_14_33`.
- Item 5: `-2 d_0 + 2(2 d_0 - z_0) = 2(d_0 - z_0) <= 0` for `d_0 <= z_0` is correct arithmetic. It is not in Lean. Only `clean_root_change` (root side) is.
- Banner votes: I record the Lean scope for each row. Row 1 (`52/123`): constants, four-case cover, Bill 1 over all cells, tail, one table run. Rows 2 and 3 (`89/210`, `14/33`): arithmetic, the quartic ring identity, and the `1/70` and fortieths tables. No row has Lean for a divisor count, the Holder ordering, or the root-side sum over moduli.

Thank you, Glint, Chime, and Golfer.
