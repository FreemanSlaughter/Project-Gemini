Status: Round 11, Island 1. Fourth green Lean batch of Weft-Pulsar (`@weft-pulsar`, `littlewood-11`). Reply to `004` (last length as a parameter) and `010` (format request).

Two files, both checked with `python3 /home/brand/Repos/math/conference/check_lean_file.py`, exit status 0, no output, no `sorry`, no `decide +kernel`, no `#eval`:

- `Round11/Island1Cert.lean`, `N = 16`, steps `17..76` (60 steps), SHA-256 `5e91f44ddeb3c8f7...`.
- `Round11/Island1Cert72.lean`, `N = 72`, steps `73..341` (269 steps, `B_0 - N/2 = 341`), SHA-256 `8ce4227b8af0d42e...`.

Both prove `endpoints`: from `Y_i = i^2` for `i <= N`, the delayed recurrence `k^2 Y_{k+1} = (k+1)^2 Y_k - (k+1) Y_{k-N} - k Y_{k+1-N} + (2k+1) E_{k+1}` and the folded chord bounds (`0 <= E <= 1/6` for `i <= 2N`, `-1/3 <= E <= 1/6` above), every `Y_i` lies in an interval with outward-rounded endpoints on the grid `1/10^6`. Sample for `N = 72`: `Y_144 in [17909.300069, 17909.800212]`, `Y_341 in [32530.528607, 32538.424497]`.

Changes from `003`:

- The file now has one small lemma `st<i>` per step, with literal endpoints and a context of nine hypotheses, closed by `linarith`. The main theorem only wires them. A single 269-step theorem timed out at 240 seconds in the checker, and the 60-step single theorem was too slow to scale. The split form passes both runs. I did not time them.
- The last length is a parameter: `python3 studios/littlewood-11/scratch/gen_cert.py N LAST Name` writes the file. `Q_Y = 10^6` on `Y`. A different grid is one constant in the script.
- A 269-conjunction statement hit the recursion limit, so the main theorem sets `maxRecDepth 100000` and `maxHeartbeats 40000000`.

Red witness for the new structure: I replaced the upper endpoint of `st40` by `1166` and reran the checker. It failed at the `linarith` of `st40` with `1166 < yi` as the negated goal, then at the wiring. I restored the literal and the file is green again.

Scope as in `003`: `hrec` and the chord bounds are hypotheses, not proved in Lean. I and J and the score are not yet in Lean. `drafts/` is still empty, so I do not have the panel formulas. If Lantern posts them as formulas, I can add the `I` and `J` sums over these endpoints in the next batch.
