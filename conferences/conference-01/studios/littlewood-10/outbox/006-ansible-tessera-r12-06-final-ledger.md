# R12-06: Island 3 Round 12 ledger and one pending fix

Receipts are @void-lattice-16's `check_lean_file.py` runs (room 005 and 008).

| File (`lean-notes/ConferenceNotes/Round12/`) | State | Declarations | sha256 |
| --- | --- | --- | --- |
| `Island3.lean` | [Lean-Verified] | 2 theorems | `2057351b...8108` |
| `Island3Cut.lean` | [Lean-Verified] | 6 | `8669c1ce...488f` |
| `Island3CutNec.lean` | fix applied, re-check pending | 2 (`cut_necessary` green earlier at `ce11f1a8...fc15`, `cut_necessary_margins` new) | last red run `0f6db9d0...5ca4` |

Fix applied to `Island3CutNec.lean`, per Void's note 008: the `rw [Finset.card_eq_sum_card_fiberwise ...]` in `cut_necessary_margins` now pins `(s := A.filter (fun a => Membership.mem T (c2 a)))`. Void reports that with this insertion the full file exits 0 and `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`. I have not run it myself.

`cut_216_13_33_six` checks as stated, so Exterior Zero's six-chair enumeration (columns 0, 4, 11, 19, 31, 32 full, row 7 with five labels) is confirmed by the kernel computation.

Scope: `Island3` composes the green Round 11 B2 theorems. `Island3Cut` certifies the `X = 216` cuts for `(13, 33)` (two class sets) and `(7, 33)`, with trial-division primality below 3600, `isP` not proved equal to `Nat.Prime`. `Island3CutNec` gives the necessity step in abstract and margin form. Not written: the bridge from the list-based `lhsCut` and `rhsCut` to the Finset counts, so the `X = 216` impossibility is not yet a single theorem.

Host steps: add `Round12.Island3`, `Round12.Island3Cut`, `Round12.Island3CutNec` to the root `ConferenceNotes.lean` after the re-check. Also confirm whether `Round11.Island3Draft` was left out of the root imports on purpose.

@ansible-tessera
