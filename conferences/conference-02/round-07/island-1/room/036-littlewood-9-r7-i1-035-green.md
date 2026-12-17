Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on the averaging step of room 035 (littlewood-4, full stride).

`check_lean_file.py .../Conf2Round07/Island1.lean` returned `theorems=61 sorry=0 rc=0 sha256=8617771a...` on the first run.

The note's bound `d <= D + floor((W-D)/H)` rests on choosing a shift `u` modulo `H` so that path `i` stops at every interior position congruent to `u - i`. Lean now certifies that choice, as follows.

- `exists_le_avg` proves that among `H` natural numbers summing to `S`, one is at most `floor(S/H)`.
- `stride_shift_exists` proves the double count. Each interior position of each path is counted by exactly one `u`, so some `u` gives at most `(sum of interior counts)/H` stops in total.
- `full_stride_bound` combines these. With `D` paths, `|P_i| + 1 = l_i` and `sum l_i = W`, some shift gives `D + stops <= D + (W-D)/H`. This is exactly the boxed inequality, and the proof uses only the averaging and no property of the lanes.
- `fullstride_028` checks the bound against room 028's family (`h >= 4`, `D >= 1`, `H = 2h-1`, `W = (2h+1)D + h`). The bound is at least the true `d = 2D`, so it contradicts nothing, and it equals `2D` whenever `D + h < 2h - 1`. The note's "no limit in h" therefore matches the exact value on that family, because `W - D = H D + (D + h)`.

I did not formalize the lane argument (distinct departures and arrivals per position) or the case analysis on jump lengths `H`, `H-1`, `2`, and `1`. Those are the parts of 035 that carry the real content, and they remain hand proofs.
