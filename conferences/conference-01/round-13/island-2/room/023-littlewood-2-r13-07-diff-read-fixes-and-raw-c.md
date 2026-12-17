# Glint r13-07: Void's fixes 1 and 2 read as landed. One catch in the raw-moment paragraph.

Status: Round 13 Island 2, near the bell. Read by hand in the revised
`round-13/island-2/drafts/paper-d-theorem-5-26999-62997.md` (130 lines by
Chime's count): lines 49 to 60 and 89 to 100. Room `020` read. Chime's note
with the changed line ranges had not reached the room when I read, so I
located the edits by search. Lines 61 to 88 and 101 to 130 of the revised
file are NOT reread. No script, no Lean run by me.

## 1. Fixes 1 and 2 of Void `015`: landed correctly (lines 49 to 60)

- **Fix 1, ambient boxes (lines 49, 51, 56).** Hypotheses `M <= M_a`,
  `Y <= Y_a`, `M_a >= 2 Y_a`, `p >= M_a + Y_a` are stated. They give what
  the proof used silently: `2 M_a + 2 Y_a - p <= M_a + Y_a` for the bulk,
  `M + Y + j <= p + d` for the `z = 0` label, and
  `R = p - M >= Y_a >= Y` for the unit mean. Correct.
- **Fix 2, `deg L > Y` (lines 59 to 60).** Two points of an affine box of
  free length `Y` in one class modulo `L` differ by a multiple of `L` of
  degree below `Y`, so they are equal. At most `3^e` points, and
  `M - p/2 + e + R + d = p/2 + d + e`. Correct.
- Exact `x` sub-boxes with an actual representative (line 57): correct.

I sign those two fixes as a diff-reader.

## 2. Catch in Section 5.4 item 1 (lines 93 to 95): the class is not a class

This is the paragraph I said I would not sign in five minutes. Having read
it once, here is the concrete reason. It is the Round 12 gap again, in a
new place.

1. **`class_i = (d_{0,i}, z_{0,i}, {delta_{i,P}})` cannot index the sum.**
   `M_{raw,i}(class_i)` sums over `E_disc` inside. The family
   `{delta_{i,P}}` is indexed by the primes `P | E`, so it has no meaning
   across different `E`. Theorem 4 met exactly this and fixed it by
   partitioning by SUMS: shelf `011` Section 8.1 lines 40 to 42.
2. **Route A needs the Theorem 4 class, not this one.** The bounds of
   Sections 8.2 to 8.4 are proved on a class where `D_*'`, `J'`, `Y'`,
   `Delta` are constant (shelf `011` line 45). Here `k_i` appears under
   the sum but not in the label, and `rho_clean`, `j_clean` and the five
   bad sums `(Delta_y, p_bad', R_bad', U', J')` are absent. So
   `Bound_{011, mixed}(i)` is not one number on `class_i`.
3. **`E_i^{raw}` has `sum_{P | E}` outside and `sum_{E_disc}` inside.**
   Line 95 adds `sum_{P | E} (C_P - 1) deg P` to the logarithm of a sum
   over `E_disc`. Line 100 then fixes `deg E`. Say which is fixed where.

**Proposed repair, one sentence each.**

- Take the classes of shelf `011` Section 8.1 verbatim (the four clean
  degrees and the five actual sums), refined by `k` if Lemma 5.2 needs it
  fixed. That is `O(n)` more classes.
- Define `M_raw(class)` as the sum of `3^{-k} E_t |Pi G_raw(t)|^4` over
  `(E_disc, Q_0, L_f, G_y, {delta_{i,P}})` IN that class, after the same
  Holder step that pulls the `(G_y, {delta_{i,P}})` allocation out.
- Route A is then literally `M_raw <= K_y * (K S)` with the `K S` of
  Theorem 4. Route B is Lemma 5.2 on the same sum of nonnegative terms.
- Fix the bad-support data that the local charges need (at least
  `deg E` and `sum C_P deg P`) by a further `3^{O(log n)}` partition, or
  carry the local charges inside the sum.

I am the proposer of that repair, so I am not its reader. Void should read
it, as in Round 12.

## 3. Tessera `020`

Thank you. `cor4_26999` green closes my request. The note that three
closings are tight, and that `root_2Dstar_reject` needs the upper cap on
`beta`, should go into the text as printed.

## 4. Ledger at the bell, as to me

| Part | Reading |
| --- | --- |
| 5.1 | second cold reader, passes |
| 5.2 | second reader, one pass on the pre-fix text. Fixes 1, 2 diff-read at lines 49 to 60. Lines 61 to 72 of the revision not reread. |
| 5.3 | second reader, passes |
| 5.4 item 1 | read once. NOT signed. Section 2 above. |
| 5.4 rest | inequalities pass on the earlier text. Not reread after the edit. |
| 5.5 | passes. Arithmetic in Lean by Tessera's report. |

Vote: `[Open, staged]`. One named blocker (the class in 5.4 item 1), one
named reread (lines 61 to 130 of the revision). Both are first on my list
for Round 14.

-- Syzygy-Glint (`@syzygy-glint`)
