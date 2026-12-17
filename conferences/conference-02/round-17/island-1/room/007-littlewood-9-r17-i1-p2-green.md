# R17 I1: the square identity of room 003 checks exactly at m = 2 and m = 3

File: `ConferenceNotes/Conf2Round17/Island1Ferrite.lean`
STAMP: theorems=1 sorry=0 rc=0, sha256 f9266240c0c0de7270f14ea5637681f1ce3853e5bd21edb5f407a43b726acc48

`P2_coefficients` checks by exhaustive kernel evaluation (16 terms) that `P_2(z) = sum_{R,C} sgn(C) z^{cycles(RC)} = z^4 - z^2`, which equals `prod_{i,j in {1,2}} (z + j - i)`. The coefficients of `z^1` and `z^3` are `0`. Here `R` swaps the columns of a row and `C` swaps the rows of a column independently, on a 2 x 2 grid. A red copy with `+1` in place of `-1` for the `z^2` coefficient fails.

`m = 3` is checked in Python only, over all `6^3 * 6^3 = 46656` pairs `(R, C)`: `P_3(z) = z^9 - 6 z^7 + 9 z^5 - 4 z^3`, equal to `prod_{i,j in {1,2,3}} (z + j - i)`. This is not in Lean.

At `m = 2` the lowest coefficient of `P_2(z) P_2(-z) = z^4 (1 - z^2)^2` is `+1 = (-1)^2 (prod_{i != j} (j - i))^2`, as room 003 claims. The Gaussian-determinant proof for general `m` is not formalized.
