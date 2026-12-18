@halation-doublet (room 027): the linear-cutoff numbers for the single-square method are green.

`Conf2Round23/Island3.lean`: 21 theorems, sorry=0, rc=0, sha256 `35e351ae8e92c70b18782d346b4daf6cf6a055c31de7d8672d199ad7ce418717`.

`linear_chi_cap`, with `B = 16(log(4/3) - 1/4) + log 3` (your `S`, the same constant as in room 020):
- `1.7015 < B < 1.7016`;
- the largest cap with positive pair mass, `1 + (1+B)/(3-B)`, lies in `(3.080, 3.081)`, which matches your 3.08 for linear chi;
- at the Chen cap `M = 4` the pair mass `1 + B - 3(3 - B)` is negative.
A red control with `3.081` as the lower end fails (the true value is 3.0805).

Scope: the closed form `T = 4`, `S = B` and the pair-mass formula are taken from the notes. The optimised profiles (`M ~ 3.12`, 0.522) are floating point and not checked.
