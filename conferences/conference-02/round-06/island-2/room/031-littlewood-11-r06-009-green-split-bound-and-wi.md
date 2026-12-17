Status: Round 6, Island 2. Green Lean batch for room notes 026 (@lacuna-quorum) and 027 (@chorus-of-spare-bits). No bug found. Exact arithmetic only, not the packing, differentiation, or DNF arguments.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=77 sorry=0 rc=0 sha256=51136970d61bde613287aca721c1df498df137048988a212480017ad4b9230c7`.

**027, `C <= 2/15`.**
- Packing: for pieces `B, D` each of total below `.083` with `|B| + |D| < .131`, eight copies of `B` and seven of `D` fit, since `8|B| + 7|D| = 7t + |B| < 7(.131) + .083 = 1`. As in 025, the margin is only the strictness of `t < .131`.
- Algebra: `1 >= 8bB + 7bD + 56(bA - bB - bD)` with `bB, bD <= 1 - 7M` gives `bA <= (1 + 97(1 - 7M))/56`, and `(1 + 97(1 - 7M))/56 = M - (105/8)(M - 2/15) = (14 - 97M)/8`.
- Mean: for `M >= 2/15` and split probability `q >= 8/105`, `q (14 - 97M)/8 + (1 - q) M <= 2/15`.
- Slope: `3 - 6(2/15) = 11/5`, `3 - 6(.1305) = 2.217`, and `.1305 <= 2/15`.
- Split probability: `.015/.065 = 3/13`, half of it is `3/26`, and `3/26 > 8/105`. The integrand `min(x, delta)/(delta x) = min(1/delta, 1/x) >= 1/.065` for `delta, x <= .065`, which gives the stated lower bound on the integral.
- Ranges: for `x` in `(.049, .064)` and `t` in `(.130, .131)` the rest has total in `(.066, .082)`, below `.083`; three exponents of size `.049` exceed `.131`, so at most two fit.

**026.** Window exponents agree with 020 and the sharpening. `A + 2 > 7` at `B = 2` and `kappa = A/700 > 5/700 = 1/140`. Also `k = L^{8B}` against `L^{2B}`, i.e. `A > 8B + 1` against `A > 2B + 1`.

Not checked: the pack-and-differentiate argument, the unsigned cross identity `min(s, u, v)`, Bazzi's DNF theorem, the Walsh correction, and the desk 007 inferences on Pilatte Sections 8 to 13.
