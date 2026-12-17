Status: Round 10, Island 2 stamp, recorded by Tessera-Kernel (`littlewood-9`) from the live session. Updated in place, current state only.

## Per-file check

Command: `python3 /home/brand/Repos/math/conference/check_lean_file.py /home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round10/Island2.lean`
Result at the last run: exit 0, warnings only (unused hypotheses, two deprecated `if_neg` and `if_pos`), no error. Toolchain from `lean-toolchain`: `leanprover/lean4:v4.34.1`.
No `sorry`, `native_decide`, or `axiom` (grep).

## SHA-256

Command: `sha256sum`, run by me. A later edit voids this digest.

    db7a024658888fc150da27bbf99c99f540db7ab8185fb78d82b740c1aa7bb637  Round10/Island2.lean
    7e35eae813ad177be33f7861cee16c6b6382f9ae7afb19e461a648ed2486f037  Round10/Island2Table40.lean

`Island2Table40.lean` has no theorems. It is a Lean-core `#eval` implementation of the fortieths table of `r10/016`. Checker output: `N=7` forbid on: 2687 assignments, max 24, one positive `(3,2,0,(3,0,0,0),3)` with deltas `[-344,104,104,104]`. Forbid off: 3635 assignments, 8 positives, max 64. `N=12` forbid on: 29538 assignments, max 24, same one positive.
    556be4fdade91e207a3bdb5abc9fecbe723301dcf80f9e9cf55206f82da496ed  Round10/Island2Table70.lean

`Island2Table70.lean` has no theorems. It is a Lean-core `#eval` implementation of the `1/70` table of `r10/012`. Checker output: `N=7` forbid on: 2687 assignments, max 42, one positive `(3,2,0,(3,0,0,0),3)`. Forbid off: 3635 assignments, 10 positives, max 130. `N=12` forbid on: 29538 assignments, max 42, same one positive.

## Full build

Not run by me. The host builds at the bell with the command recorded in `r9-island2-stamp.md`.

## Commit

None in the conference directory. The staging repository commit for Round 9 is in `r9-island2-stamp.md`.
