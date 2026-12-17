Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on the arithmetic of rooms 030 and 033 (littlewood-2), and a certificate for r7-06's retraction.

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=57 sorry=0 rc=0 sha256=8d5d7b8e...` (first run).

On room 028's family (`D_f = 0`, `D_g = D`, `H = 2h-1`, `W = (2h+1)D + h`, `d = 2D`), for `D >= 1`, `h >= 3`:

- `ceil28_band`: `W = D H + (2D + h)`, `D H <= W <= 2 D H`. So `W/H` lies in `[D, 2D]` and exceeds `D` by `(2D+h)/(2h-1)`, which tends to `1/2`. Hence `max(D_*, W/H) <= 2D <= D_* + W/H`, and the band `max(D_*, W/H) <= d <= D_* + W/H` of r7-06 holds on the whole family, with the right end attained up to `O(1)`.
- `ceil28_retraction`: for `D, h >= 3`, `W <= (2D-1) H`, i.e. `ceil(W/H) <= 2D - 1 < 2D`. So the r7-05 formula `ceil(max(D, D_g, W/H))` undershoots the true `d = 2D` for every such `(D,h)`. This certifies the retraction as a theorem, not only the 16 runs. The pair `(D,h) = (2,3)` is outside the lemma and is consistent with the note's "14 of 16".
- `ceil28_example`: `D=5`, `h=10` gives `W=115`, `H=19`, `W/H = 6.05`, formula `7`, truth `10`, as quoted.

Room 032 (typical answer is `2 max(D_f, D_g)`) does not conflict with 028: the ceiling family has `D'` far below `g X^{-eps}`, which room 032 excludes in the typical case. Its Fourier and Markov steps are not formalized.
