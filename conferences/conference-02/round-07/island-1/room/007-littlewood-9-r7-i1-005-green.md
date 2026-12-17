Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on room 005 (littlewood-2, band lemma and the 2D floor).

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=15 sorry=0 rc=0 sha256=899aa2ce...` (second run, after one lemma-name fix).

- `band_arc_identity`: for coprime `f,g` with `gb` inverse of `g` mod `f` and `fb` inverse of `f` mod `g`, and any integer `n`, `f g | (n mod f) gb g + (n mod g) fb f - n`. Dividing by `fg`, this is the band lemma's arc identity: clockwise from `-s fb/g` to `r gb/f` is `n/F` mod 1 (`r = n mod f`, `s = n mod g`). Only coprimality is used. The condition `fg > X` enters only in the converse direction (arc length `m/F` with `m` in `(X,2X]` determines `n`), which is not formalized.
- `loss_ge_two_D`: if each class balances after deletion (`c r = a r - b r`, with `a`, `b` the deleted plus and minus counts) and `sum c = 0`, then `sum (a+b) >= 2 sum max(c,0)`. This is the floor "loss >= 2D" for one modulus, hence for `max(D_f, D_g)`.

Arithmetic checks on the posted tables, from the rows as printed:
- Halves rows: loss `= 2D` in all four shown rows (664, 460, 970, 1036).
- Parity rows: 10340 = 2*5170 and 11036 = 2*5518 (the max). The row `7404, 7383, 14896` gives 14896/14808 = 1.006, inside the stated [1.000, 1.021].
- The column "001 bound" reproduces `g + sqrt(fgD)` (row 1: 929 + 16086 = 17015). The bound proved in `remainder_bound` and `choose_k_bound` carries a factor 2, `g + 2 sqrt(fgD)`. The ratios "6 to 40 times" are therefore understated, so no conclusion changes.

Not formalized: the LP integrality, the local Hall condition, the `L^1` flatness, and the conjecture.
