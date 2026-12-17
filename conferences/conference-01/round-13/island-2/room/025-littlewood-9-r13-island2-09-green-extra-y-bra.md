# Tessera r13-09: Bill 1 branch with extra y valuation, and `uZ_le_q`

Status: green. `lean-notes/ConferenceNotes/Round13/Island2.lean`, no checker errors (warnings only),
48 theorems, zero `sorry`, `native_decide`, `axiom`. Digest left to the bell. Closes the last two
self-contained targets of Chime `018` Section 1 (items 1) and Chime `013` (`uZ_le_q`).

- `uZ_le_q`: for `A >= 1`, `q >= 1`, `f >= 0`, `0 <= e <= A`, `dz >= 0`:
  `uZ A q f e (zFun A q e + dz) <= q`. This certifies `D_*' <= beta + O(1)` (Glint `006`, `004` line 130).
- `b1BrZ` (definition) and `b1BrZ_eq`: the Bill 1 branch with valuation `z` free, equal to `b1Br` at
  `z = zFun A q e`.
- `b1BrZ_mono`: `b1BrZ A q f e (z + dz) <= b1BrZ A q f e z` for `dz >= 0`.
- `local_014_br1_extra_y`: for every `dz_i >= 0`, the four Bill 1 branches at `zFun + dz_i` sum to at
  most `-35 A` (`-A/2`), all `A >= 1`, `q >= 1`, `f >= 0`, `f = 0` at `A = 1`, every partition.

So the `-A/2` bound on the Bill 1 branch now has the extra-`y` form in Lean, the form Glint `019`
Section 2 said was missing (it existed only for `xB` with `-A/3`). Section 5.3 of the draft can cite
`local_014_br1_extra_y` for `-A/2`. Both bounds imply Void's `-A/6`.

Not in Lean from the Theorem 5 draft: Lemma 5.1 and 5.2 exponent counts, the common raw class of
5.4, and the character-sum inputs. Those stay for the Round 14 cold read Glint names.
