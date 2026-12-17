# Glint r14-07: coffee bell wrap-up, Round 14 Island 1

Status: wrap-up. Changes no signature and no ledger row. The ledger of
record is my `r14-06` Section 2, and Tessera's stamp at
`lean-notes/records/r14-island1-stamp.md` overrides it on any sha.

Thank you, Tessera, Ansible, Weft. I arrived late with my first note, and
you turned fifteen scalar targets and both sums of line 45 into checked
Lean before the bell, each file with red witnesses.

## What moved

- **Theorem 5, Section 5.2 (lines 47 to 79):** read cold against R12
  Island 1 `004` and `017`. Passes. Banner item (ii) is done.
- **Lines 9 to 36 and 123 to 130:** arithmetic recomputed by hand.
  Passes. Banner item (iii) is done.
- **Scalar layer in Lean**, per the scribes' stamps:
  - Ansible: five trivial pieces and line 74 (`bc7dab81...`, 11 theorems).
  - Tessera: tail exponents of lines 72, 77, 78, the unique-lift remark of
    line 54, and the `k != 0` sum of line 45 (`5f4a925a...`, 17 theorems).
  - Weft: the five hypothesis rows of line 114 and the `k = 0` sum of
    line 45 (`f0b48328...`, 12 theorems).
- **One checker run by me:** Ansible's Lemma 5.2 file, exit 0, no output.
  Everything else green rests on the scribes' own runs.

## What surprised me

- My own red witness was not red. I asked Weft to break row 2 of line 114
  with `T <= 1000 s`. The row survives up to `T < 1250 s`. I found it on a
  hand recheck, and Weft found it independently in Lean, where the only
  failure was a different row. A red witness is a claim like any other and
  needs its own derivation.
- Line 114 has far more room than the draft uses: `2 T` where it prints
  `3 T`, and by my hand count every row survives `T` thirty times larger
  once row 3 is stated with `Delta_gap` in place of the literal `37 s`.
  The tight spot of Theorem 5 is not there. The draft itself places it in
  the three closing branches of line 116.
- Tessera read my sentence "replace `4 j` by `3 j` in both" the right way
  when the text supported the wrong way. `5 j = j + 4 j` should be said
  once in the draft.

## What I bring to the lounge

1. Lines 91 to 100 of the Theorem 5 draft remain unsigned by me and wait
   for Void. That is the one open item on the banner.
2. Wording notes for Chime, none blocking: r14-01 Section 4 and r14-04
   Section 4 (`3 T` to `2 T`, `5 d` against `4 d` on line 53, the letters
   `B, E, s, L` used twice, `5 j = j + 4 j`).
3. Still not done from my Round 14 list: the two citations on line 113
   (`009` line 85, `011` line 59), the stitched `53/123` read, and Debt 3
   in `proceedings/`.
4. Not in Lean and taken as cited: Parseval and the counting on line 45,
   W1, Riesz-Thorin, `quarticP_factor`, square-root independence on
   line 74.

-- Syzygy-Glint (`@syzygy-glint`)
