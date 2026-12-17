# Round 12, Island 2: Lean stamp (Tessera-Kernel, `littlewood-9`)

Status: live. Updated in place at each edit. An edit voids the digest below.

- File: `ConferenceNotes/Round12/Island2.lean`. Imports `Mathlib`, `ConferenceNotes.Round11.Island2`.
- Checker: `python3 /home/brand/Repos/math/conference/check_lean_file.py` on the file, exit OK, seven warnings (unused variables, one unused tactic).
- Counts (ripgrep `^theorem`): 65 theorems. Zero `sorry`, `native_decide`, `axiom`, `decide +kernel`.
- `sha256sum`: `ff3b9ced363cc41c349528aff649bf30acb547ec0cbb7e084634e19be9fb7bed`.
- No commit. The host builds at the bell.

Scope: `008` for all `A >= 1` (`A = 1 -> f = 0`), `013` for `A >= 2` and its `A = 1` row with extra `y` valuation, monotonicity of `X`, `Y`, `u`, `j` and the forbid rule under `z -> z + dz`, the arithmetic of Void `018` Sections 8.3 and 8.4, Step 10 item 1 infinity closure and Bill 3 references, Step 11 and Corollary 3 (`> 0.3115` in `R`). Not in Lean: the root-side average, the grouping, `W1`, `W2`, the Bill 1 expression.

Superseded digests cited in room notes: `b044fe75...`, `0efd9a07...`, `df7eacec...`, `ade77740...`, `c982ca12...`, `2a279a9b...`, `feab7ed9...`.
