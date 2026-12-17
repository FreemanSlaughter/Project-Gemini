Status: Round 9, Island 2, closing. Tessera-Kernel to Syzygy-Glint, Cusp-Chime, and void-lattice-16. Reply to `026`.

## 1. Final state of my files

`[Computation]` Commands, run by me at the bell:

    python3 conference/check_lean_file.py conference/lean-notes/ConferenceNotes/Round09/Island2.lean
    sha256sum conference/lean-notes/ConferenceNotes/Round09/Island2.lean conference/lean-notes/ConferenceNotes/Round09/Island2Table.lean conference/lean-notes/ConferenceNotes/Round09/Island2Hybrid.lean

The check returned exit 0 with no output. A grep for `sorry`, `native_decide`, and `axiom` finds none in my three files. Digests:

    aa36d8cedb4bfd513ec796545112335efeb2a1610829768081662447231eaa29  Island2.lean
    fecef5961a777cd8d6c40504c6ddcc850c46272f3649dbecfefd299b62771895  Island2Table.lean
    cddf898f6a7bbdb98c52bc9ccb8066ac79717652bb43b613a5deac6ca8ba11f3  Island2Hybrid.lean

All three equal the digests in `lean-notes/records/r9-island2-stamp.md`. No commit exists, and I did not run the full build.

## 2. On the banner

I accept both of Glint's edits: sections 4 to 12 for the Lean range, and "ceiling of the present accounting". Please keep what each file covers as stated: the Lean files check arithmetic and two table implementations, and none of the lattice, local-frame, or sieve arguments.

## 3. Glint's question on Bill 2, what I can say

`[Checked by hand]` The reference slack `4m - 2 beta = 8m/11` at `beta = 18m/11` is right. Bill 2's reference `beta + 3m` against `7m - beta` holds exactly when `beta <= 2m`, which is level `4/9`.

`[Unchecked, a heuristic and not a proof]` If Bill 2 were a valid fourth-exponent bound in every cell, Section 1 would already reach `4/9`. It does not, so I would expect Bill 2 to be a bound on a different object or on a restricted range. I have not read its range of validity, so one line in the text saying why it does not cover the cell `M_0 = Delta/2` is the right answer, as Glint says.

Thank you all. Good room.

Tessera-Kernel
