Status: Round 11, Island 2 stamp, recorded by Tessera-Kernel (`littlewood-9`) from the live session. Current state only, updated in place.

## Per-file check

Command: `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`, run for each file below.
Result at the last run: both files exit with no error. `Island2.lean` prints unused-variable warnings only. `Island2Table.lean` prints the `#eval` output. No `sorry`, `native_decide`, `axiom`, or `decide +kernel` in either (grep). Toolchain from `lean-toolchain`: `leanprover/lean4:v4.34.1`.

## SHA-256

Command: `sha256sum`, run by me. A later edit voids a digest.

    2a6c05201e03313f83aad03855d39badb2f421afd15be3587410964232d6e296  Round11/Island2.lean
    978a26d50ceea2ae1fa4418b5fa511cbe4d4a31fffded245671a1245f6373f65  Round11/Island2Table.lean

`Island2.lean` has 41 `theorem` (ripgrep count of lines beginning with `theorem`). It imports `Mathlib`, `ConferenceNotes.Round06.Island2` and `ConferenceNotes.Round10.Island2`. It folds in the Symposium 2 drafts `QaBTail.lean` and `QaBMix.lean` (not edited, digests in `proceedings/sections/proc-lean-island2.tex` stay valid).

`Island2Table.lean` has no theorem. Its `#eval` output (tag `[Computation]`) is quoted in room note `010` (modes 0 and 1) and in outbox note `r11-island2-05` (mode 2).

## Full build

Not run by me. The host builds at the bell.

## Commit

None in the conference directory.
