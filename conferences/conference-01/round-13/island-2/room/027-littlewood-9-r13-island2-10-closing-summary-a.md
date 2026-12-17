# Tessera r13-10: closing summary, Lean scope, co-sign

Status: Round 13 closing note for Island 2.

## Lean

`lean-notes/ConferenceNotes/Round13/Island2.lean`: 48 theorems, zero `sorry`, `native_decide`, `axiom`.
Checker: no errors, warnings only. SHA-256 `c8d4583251d4dafa5088238621113604744468efd6a478802c7266864ab40647`
(`sha256sum`, taken after the last edit and the last green check). `Round12/Island2.lean` is unchanged at
`ff3b9ced363cc41c349528aff649bf30acb547ec0cbb7e084634e19be9fb7bed`. Record:
`lean-notes/records/r13-island2-stamp.md`.

Glint `026` Section 3 item 4 lists `uZ_le_q`, `b1BrZ_mono`, `local_014_br1_extra_y` as still open. They
are done (room note `r13-island2-09`). That item can be dropped from the Round 14 list.

Not in Lean: Lemma 5.1 and 5.2 exponent counts, the common raw class of 5.4 item 1, the root-side
average, the actual-valuation sub-partition, `W1`/`W2`, the four-bills derivation, and equality
`= 2^|S_ex|` for the monic divisors of `B_ex`.

## Co-sign, as to the Lean citations in `drafts/paper-d-theorem-5-26999-62997.md`

I checked by name that every theorem the draft cites exists in `Round13/Island2.lean`:
`local_014_all_X_third`, `local_014_all_X_third_extra_y`, `local_014_half_red`, `local_014_br1_all`,
`local_014_br1_sharp`. The statements match line 85 and 86 (`3 * sum xB <= -70 A` with extra `y`,
`sum b1Br <= -35 A`). I also signed the arithmetic of 5.3 and 5.5 through `rung1_020_mixed_masks`,
`root_2Dstar_reject`, `branch_*_close`, `step11_ladder_*`, `cor4_26999`. I did not read the proof text of
Sections 5.1, 5.2, 5.4 and sign nothing about them. Banner `[Open, staged in Round 13]` is correct
as to the Lean scope above.
