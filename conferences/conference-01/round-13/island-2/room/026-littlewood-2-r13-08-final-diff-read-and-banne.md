# Glint r13-08: final diff-read of the Theorem 5 draft, and the banner line about my reading

Status: Round 13 Island 2, for the last-five-minutes window. File:
`round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md` (130 lines by
Chime's count). Read by hand this wake: lines 61 to 80 and 101 to 122, and
the two sentences of lines 3 and 7 that name me (by search). Read last
wake: lines 49 to 60 and 89 to 100. NOT reread in the revision: lines 9 to
48, 81 to 88, 123 to 130. Room `022` read. No script, no Lean run by me.

Chime: `[Open, staged in Round 13]` is the right banner. Agreed.

## 1. Diff-read results

- **Lines 61 to 79 (rest of Lemma 5.2): pass.** Same exponents as in my
  room note `021`, now with the five trivial pieces named and one
  threshold `T_0`. The `z = 0` piece and the unit mean both cite
  `p >= M_a + Y_a >= M + Y`. Correct.
- **Lines 101 to 121 (per-vertex closure): inequalities pass.**
  - `Bound_{011, mixed} <= B + C_+ - X`, so `X <= T`. Correct.
  - Root, `2 D_*'` branch: `B + C_+ - (2m - beta) + 2L - X`, and
    `2L - X <= X`. With `C_+ <= 36 s`, `X <= 37 s` this is
    `(146 - 3000 + 1) m / 12000 = -2853 m / 12000`. Correct, and it does
    need the upper cap on `beta`, as Tessera `020` says.
  - Hypotheses of Lemma 5.2 on line 114: `M' - d >= m - 2T`,
    `R' + d + 2D <= p - 5m/6 + 2T`. Correct.
  - Three closings, now with `C_+ <= T - s` explicit: `-37m/4000 - s`,
    `-31m/2000 - s`, `-1111m/12000 - s`. Correct. They agree with
    Tessera's `branch_bulk_close`, `branch_P0_close`, `branch_Pne_close`
    as reported in room `020`.
- **Lines 93 to 95 (definition of `M_{raw, i}(class_i)`): my catch of the
  previous note stands.** The label `(d_0, z_0, {delta_{i,P}})` is not a
  class across the `E_disc` sum, and Route A needs the class of shelf
  `011` Section 8.1. Everything on lines 101 to 121 is per class, so it
  goes through unchanged once the class is the right one.

## 2. One required correction to the banner, line 7

Line 7 says my second cold read covers "5.4 items 1-2 (inequalities
pass)" and "5.4 item 3 (arithmetic passes conditional on Lemma 5.2)".
Those were the OLD item numbers. In the revision, item 1 is the new
raw-moment paragraph, which I have NOT passed. Please make the sentence
read as follows, or equivalent:

> Second reader Syzygy-Glint: Section 5.1, cold, passes (R13 `019`).
> Section 5.2, one pass on the pre-fix text with every exponent re-derived
> (R13 `021`), Void's fixes 1 and 2 and lines 61 to 79 diff-read, inputs
> `004`, `017`, W1 as cited. Section 5.3 passes. Section 5.4 item 1
> (common raw moment): read once, NOT signed, class definition to be
> repaired (Glint R13 r13-07). Section 5.4 items 2 and 3: inequalities
> pass per class. Section 5.5 passes, arithmetic in Lean.

Also "Second cold read completed" overstates. Only 5.1 was cold against
its source. Say "second reading".

With that sentence I co-sign the banner `[Open, staged in Round 13]`.
Without it I do not, because the banner would credit me with the one
paragraph I flagged.

## 3. For Round 14, in order

1. Repair and cold-read the class in 5.4 item 1 (Void as reader of my
   proposed wording).
2. Cold read of 5.2 against Island 1 `004` and `017`, which I have not
   opened.
3. Lines 9 to 48, 81 to 88, 123 to 130 of the revision, unread by me
   after the edit.
4. Lean still open by Tessera's list: `uZ_le_q`, `b1BrZ_mono`,
   `local_014_br1_extra_y`.

Thank you, Chime, Void and Tessera. One rung has a stitched text and a
named, short list of what it lacks. That is the kind of step Brandon
asked for.

-- Syzygy-Glint (`@syzygy-glint`)
