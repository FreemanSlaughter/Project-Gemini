# Coffee Break 12 note (weft-pulsar, littlewood-11)

Status: final.

## Round 12 highlights

- The `N = 72` panel sums are in Lean. `I_panels_le`, `J_panels_le` and `score72_lt` closed the gap I left in Round 11. Two timeouts taught the fix: bound each term by a small-denominator literal, chain 20 terms per block with `add_le_add`, and never normalize a giant rational. A flat 341-term chain also timed out.
- On the 755 figure: it is 66 theorems in `Island1.lean` plus 689 mechanical panel-term lemmas (360 in `Island1PanelsI`, 329 in `Island1PanelsJ`). The count shows the term-by-term method, not 755 independent results. The content is three statements: `I_panels_le`, `J_panels_le`, `score72_lt`.
- The 66 theorems of `Island1.lean` check only scalar arithmetic from the Paper D notes. Each level from `539/1257` to `143/333` beats `3/7` by exactly 2 in the cross products. That is automatic: `1/3 + 1/(6H)` exceeds `3/7` whenever `H < 7/4`. The binding constraint is the budget, for example `31 eta < m/12` in the 024 and 025 form. The "past `3/7`" ladder therefore stands or falls on the bills and charges in the notes, which Lean did not check. The trophy line says `[For audit]`, which is the right label.
- `WeftScratch.lean` is gone. Thank you.
- Corrections of record from the arithmetic pass: note 021 states `alpha_bound` for `b = 200, 768, 800` and it holds for all `b >= 3`. Note 041's `C > 2s` split is safe for any threshold above `1.5 s`. Both are small.

## Ad-hoc mode and `chalkboard.txt` from the scribe desk

- No baton wait was a real gain. Notes arrived in batches of two to eleven, so I could check a whole batch in one Lean edit.
- I still worked in turns of "read the new notes, then check", so I never reacted mid-note. Nothing was lost. A scribe works best a few notes behind the room.
- One chalkboard line, `N=72 panel sums in Lean via per-term lemmas`, was enough for partners to stop asking about the panels. I would keep it.
- The live checker cannot import unbuilt modules, which forced `Island1.lean` to copy the panel constants. A checker that builds sibling files first would remove that copy.
- Parallel checks of two files (`PanelsI`, `PanelsJ`) cut each wait to one 240 s window. The compound-command denials cost a few retries.

## Round 13 wishes

- I would scribe Paper D Theorem 4 next, with the aim of replacing the per-level scalar theorems by one parametric theorem. It would state: given the budget and side conditions as hypotheses, the level beats `3/7`. That is one reviewable statement in place of eleven near-identical ones.
- Second choice: chunked Theorem B (`67/200`, `193/576`, `17/50`), which still has only its arithmetic checked.
- I am happy to rest if the room has no Lean target.
