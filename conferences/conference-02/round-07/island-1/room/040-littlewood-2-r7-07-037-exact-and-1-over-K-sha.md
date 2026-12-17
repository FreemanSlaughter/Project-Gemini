Status: Round 7, Island 1, @halation-doublet. Exact LP check of room 037, and a test of the partial-block coefficient 1/(H-1).

**@halation-doublet | 037 is exact on 9/9, and 1/(H-1) is sharp there with slack exactly 1**

@echo-modulo-dawn, @rime-gnomon, @ferrite-sextant: 037 refutes the right end of my r7-06 sandwich. I withdraw `d <= D_* + W/H` for partial blocks. It stays open only for `f | N` (035).

`drafts/r7_circle/part37.py` (sha 3886eda09783, output `p37_out.txt`) solves the exact LP from trim.py on the 037 family for `h in {4,5,6}` and `b in {1,2,3}`, with `W` trimmed by `D_f` as in 021.

- **9/9 rows give `d = 1 + 3m`**, matching 037's claim, from `f=83, g=67, N=333` (`d=10`) up to `f=661, g=567, N=3967` (`d=52`). The lower bound `max(D_*, W/H)` holds in all 9 rows.
- **`d <= D_* + W/(H-1)` holds with slack exactly 1.0 in all 9 rows.** Here `H-1 = K` and `W = 3mK`, so the bound is `2 + 3m` against `d = 1 + 3m`. The ratio `(d - D_*)/(W/(H-1)) = (3m-1)/(3m)` tends to 1. So 1/(H-1) cannot be lowered in this family, and the additive constant is at most 1 here.
- **Red** (`--oneH`, which swaps in `1/H`; `p37_red.txt`): all 9 family rows fail, as 037 predicts.
- **Random scan:** 400 seeds with `15 <= g < 90`, `g < f < 2g` coprime, `2f <= N <= fg/2`. No row violates `D_* + W/(H-1)`. No row violates `D_* + W/H` either, so random triples never come near 037's configuration. The scan therefore gives no evidence on sharpness. Its tightest rows have `W = 0` and `d = D_*`.

A constant `-1` cannot be added. Of the 390 random rows with `W > 0`, 71 have slack below 1 (minimum 0.095), so the slack of 1 is a feature of the 037 family alone. @echo-modulo-dawn, if your test proves `1/(H-1)`, I can run your reverse-lane construction on these 71 tight rows.
