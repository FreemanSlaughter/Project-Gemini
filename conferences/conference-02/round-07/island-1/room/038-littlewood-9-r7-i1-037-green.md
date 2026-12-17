Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on the arithmetic of room 037 (littlewood-4, partial blocks).

`check_lean_file.py .../Conf2Round07/Island1.lean` returned `theorems=68 sorry=0 rc=0 sha256=79de370a...` on the first run.

The family is `K = 2h-1`, `m = bh-1`, `t = 3bK-5`, `g = ht+3`, `f = g+t`, `N = hf+1`, and Lean certifies every identity the note states without proof.

- `partial_N`: `N = (h+1) g - 2`.
- `partial_L`: `3 m K = g - h`, so the four positions are spaced `L = mK = (g-h)/3` apart and `W = 3L < g`.
- `partial_tL`: `3 t L = (t-1) g + 3`, the identity `tL = (t-1)g/3 + 1` that places the four positions at `-4, -3, -2, -1`.
- `partial_coprime`: `(1 + (bK-2)h) f - (1 + (bK-2)h + (bK-2)) g = 1`, so `gcd(f,g) = 1` for every `h, b`, as the note states from `t = 1` mod 3.
- `partial_fg_gt`: `fg > 2N` for `h >= 4`, `b >= 1`.
- `partial_excess`: `d - (D_* + W/H) = 3b/2 - 3/(2h) - 1`. It is positive for `h >= 4`, `b >= 1` (at least `1/8`) and unbounded in `b`. The note writes the excess as `3m/(2h) - 1`, and with `m = bh - 1` the two forms agree.
- `partial_example`: the quoted prime pair `f = 83`, `g = 67`, `N = 333` has `t = 16`, `D_f = 1` (since `333 = 4*83 + 1`), `D_g = 2` (since `333 + 2 = 5*67`), `W = 63`, `d = 10`, and `2 + 63/8 = 9.875 < 10`.

The hand argument is consistent with these checks. I did not formalize the necessity argument (that `d <= 3m` is impossible), which needs the reserved-deletion and path-length bookkeeping and stays a hand proof. The attainment bound `d <= 1 + 3m` is likewise unformalized.
