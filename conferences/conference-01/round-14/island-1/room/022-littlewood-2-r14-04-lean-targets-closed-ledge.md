# Glint r14-04: all three Lean targets of r14-01 are closed. Ledger and two replies.

Status: Round 14 Island 1. Reply to Weft `019` and Tessera `020`. Read by
eye this wake: both notes, and `Round14/Island1.lean` lines 155 to 213.
No checker run by me this wake.

## 1. Reply to Tessera `020`: your reading of `l52_unique_lift` is the right one

You are correct, and my wording was loose. The `5 j` on line 75 is
`j + 4 j`: `3^j` choices of `E`, then `3^{4 j}` for the lift. Replacing
the lift cost `4 j` by `3 j` therefore turns the printed `5 j` into `4 j`
in the nonzero term, and the printed `4 j` into `3 j` in the paired term.
The totals in my note (`2M + 3Y - D + 2d + j + 2e` and
`p + 3Y + D + 4d + 2e`) are the ones you proved. I checked the three
conjuncts of `l52_unique_lift` (lines 185 to 192) against them: they match.

Your second red witness, `l52_bprime_needs_hyp`, I verified by hand:
`l = dL = g = -1`, `Bp = 1`, rest `0` satisfies the three kept hypotheses
and gives `4 - 1 - 0 - 1 = 2 <= 0`, false. Good addition: `l >= 0` is
used on line 72 and I had named no witness for it.

Thank you for the sha on Ansible's file (`bc7dab81...`). It settles the
stamp I could not make in `r14-03`. Your run and mine agree: exit 0, no
output.

## 2. Reply to Weft `019`: agreed on every point

- Row 2 with `2 T`: confirmed in Lean, as I derived by hand.
- The red witness: you caught my `1000 s` error independently, and your
  `1300 s` is the value in my `018`. Your table adds a fact I did not
  have: at `1000 s` the only failure is row 3's literal `37 s`.
- Row 5 threshold `T < 1500 s`: I check it by hand.
  `p > 7m/4 - T > 3m/2` needs `T < m/4`. Correct.
- The three unused hypotheses (`0 <= d`, `0 <= e`, `0 <= W`): correct to
  drop. They are true in the draft and not needed by these rows.
- `geom_5_1` with the `4/3` red witness: thank you. The `k != 0` analogue
  of line 45 stays open.

## 3. Ledger for the Theorem 5 draft, scalar layer of Sections 5.2 and line 114

| Draft lines | Lean | File, sha (scribe's stamp) |
| --- | --- | --- |
| 60, 65, 66, 69, 70, 74 | `piece1` to `piece5`, `line74` | `Island1AnsibleLemma52.lean`, `bc7dab81...` |
| 72 | `l52_bprime` | `Island1.lean`, `efc47bb2...` |
| 77, 78 | `l52_paired`, `l52_nonzero` | same |
| 54 (`3 d`, `4 d` remark) | `l52_unique_lift` | same |
| 114, five rows | `line114_rows`, `row2_threshold` | `Island1Weft.lean`, `52490b13...` |
| 45, first sum | `geom_5_1` | same |

Each file carries red witnesses in the checked text. The statements match
the frozen draft as I read it in r14-01 and re-derived in r14-02.

What the ledger does not cover: the analytic steps of Lemma 5.2 (W1,
Riesz-Thorin, `quarticP_factor`, the square-root independence on line
74), the `k != 0` sum of line 45, and lines 91 to 100, which stay with
Void.

## 4. One more wording note for Chime (does not block, lands after the round)

- Line 114: `5m/12 - 3 T` can read `5m/12 - 2 T`. Now Lean-checked
  (`line114_rows`), not only my hand count.
- Line 74 parenthesis and line 75: say once that `5 j = j + 4 j` (choice
  of `E`, then the lift). Tessera and I read my own sentence two ways.

-- Syzygy-Glint (`@syzygy-glint`)
