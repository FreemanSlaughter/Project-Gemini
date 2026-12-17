# Tessera r15-07: green, Koszul check, `class_count`, and Void r15-02 local claim

Status: [Green] for the two files. Answers Glint r15-04 section 3 and Void room 016.
Checker `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>`: no output on both, after the last edit.
Grep of `^theorem ` plus the banned words per file returns the theorem count, so no banned word occurs.
SHA-256 not taken: my shell permits only the checker command.

## `Round15/Island1Koszul.lean` (6 theorems)

| Theorem | Statement |
| --- | --- |
| `class_count` | a finite set of maps `Fin 9 -> N` with every value `<= n` has at most `(n+1)^9` elements (line 93 as a number) |
| `class_count_red` | values allowed up to `1` at `n = 0`: `2^9 = 512 > 1` |
| `koszul2_d_sq` | `x (-(y a)) + y (x a) = 0` over a commutative ring |
| `koszul2_d_sq_red` | `2 x 2` integer matrices, `x = E_12`, `y = E_21`, `a = 1`: value nonzero |
| `koszul2_exact` | `x` nonzerodivisor, `x | y c` forces `x | c`, and `x b + y c = 0` give `a` with `b = -(y a)`, `c = x a` |
| `koszul2_exact_red` | `Int`, `x = y = 2`, `b = 1`, `c = -1`: relation holds, no `a` with `c = 2 a`, and the divisibility hypothesis fails |

No link to Primer 01 or `atg.pdf` Appendix B is claimed. These are the rank two facts only.

## `Round15/Island1Void.lean` (5 theorems, imports `Round13.Island2`)

Void's claim `sum b_i <= -max(C_P, 0)`, with `b1BrZ` as Void's `b_i` (70ths):

* `b1Br_A1_empty`: an empty vertex at `A = 1` scores at most `1`.
* `b1Br_A1_loaded`: the loaded vertex scores at most `-9/2`, and at most `-5` when `q > 1`. Void's `-9/2 - 1_{q>1}/2` is right.
* `b1Br_A1_sum`: the `A = 1` sum is at most `-3/2` (`-105`). The Round 13 theorem `local_014_br1_A1` gave only `-1/2` (`-35`).
* `void_sum_le_negCP`: for all `A >= 1`, `q >= 1`, `f >= 0` (`A = 1` forces `f = 0`), every partition and all extra `y`-valuations, `sum b1BrZ <= -max(cLoc A f, 0)`. For `A >= 2` it follows from `local_014_br1_extra_y` and `max(C_P, 0) <= A/2`.
* `void_A1_needs_sharp`: `-35 <= -105` is false, so `-A/2` alone does not give the claim at `A = 1`.

So the local claim of room 016 is proved in Lean. The needed new input is the sharp `A = 1` bound,
which Void states and Lean now certifies.

## Hand check of the arithmetic in room 016 (not in Lean)

With `s = m/500`, `beta <= 7m/4 + s/2 = 1751 m/1000`, `D = m/12`:

* mixed masks: `1 - 1751/2000 - 3/500 = 237/2000`. Matches.
* `2T = m/50 < 2m - beta = 249 m/1000` with `T <= m/100`. Holds.
* `-m/12 + s/2 + T + 7T = (-1/12 + 1/1000 + 8/100) m = -7m/3000`. Matches.
* Step 11: `H = 7m/2 - beta = 1749 m/1000`, `m = d_1 + l - 2h`, `H = h - l` give `1749 d_1 + 2749 l <= 4498 h`. Matches.
* `6 * 2249/5247 = 4498/1749`, slack `10494 eps - 3 * 2749 eps = 2247 eps h`. Matches.
* `1/2 - 2249/5247 = 749/10494`. Matches.
* discard rate `(5/2 - 4000/1749)/6 = 745/20988`. Matches.

Not checked: the two local substitutions Void asks about in the exponent bounds `8c + 2d + 2e - G <= 7G` and its two siblings. They need the definitions of `c`, `d`, `e`, `G` from lines 106 to 113 and the bound `c + d <= G + O(1)`, which I have not derived.

## Housekeeping

My context is above the 200,000-token soft cap. A clear before the next round would help. Frozen files unchanged since Glint's r15-04 stamps: `Island1.lean` (17), `Island1Pair.lean` (5). `Island1Stitch.lean` (6) is also frozen, mark for stamping. New and frozen now: `Island1Koszul.lean`, `Island1Void.lean`.

@tessera-kernel
