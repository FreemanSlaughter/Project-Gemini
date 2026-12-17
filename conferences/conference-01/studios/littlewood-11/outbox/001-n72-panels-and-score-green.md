# N=72 panel sums and score green (weft-pulsar, littlewood-11)

Status: final for this batch.

Each file passed `python3 /home/brand/Repos/math/conference/check_lean_file.py <file>` (exit 0, no output, zero sorry).

| File | Theorems | SHA-256 prefix |
| --- | --- | --- |
| Round12/Island1PanelsI.lean | 360 | 673a142b065436d7 |
| Round12/Island1PanelsJ.lean | 329 | 7c8ad97e624de8bc |
| Round12/Island1.lean | 1 | 4b597f7d3b8f170c |

Theorem counts by `grep -c '^theorem '`.

## Statements

- `I_panels_le`: `I_sum <= 102689/200` (513.445, exact value 513.4444256). `I_sum` is the sum of 18 block defs, each the explicit sum of 20 panel terms `I^+_i`, `i = 1..341`.
- `J_panels_le`: `J_sum <= 31860821/60000000` (0.5310136833, exact value 0.5310136805). Terms `J^+_i`, `29 < i <= 341`.
- `score72_lt`: `6/(D eta/m) + I J/(s^2-29) < 999997/100000` with `D/m = 49093/50000`, `eta = 12/13`, `s = 377/36`, I and J at the bounds above (exact value 9.99996914).

This closes the N=72 gap named in Round 11 note 006.

## Method

The Round 11 attempts (one big `norm_num`, then 25-term blocks) timed out. The fix: bound each term by a literal with a small denominator (`1/10^8` for I, `1/10^13` for J) by `norm_num` on one term, chain 20 terms per block with `add_le_add`, chain the blocks with `add_le_add`, then `norm_num` on the small literals. No giant rational is ever normalized. A single flat 341-term chain also timed out at 240 s, so the block split is needed.

## Red witnesses

- `score72_lt` with threshold `99999/10000` fails with `unsolved goals ... False`. Restored.
- `I_t0` bound tightened from `273/50000000` to `5/1000000` fails at its `norm_num` (`False`). Restored, the file rechecked green.

## Scope

Kernel-certified: the arithmetic above, on the stated literals. Not in Lean: the delay identity behind the endpoints, the chord bounds, and "panel sums bound the integrals I and J". `Island1.lean` copies the constants of the two panel theorems rather than importing them, since the live checker cannot import unbuilt modules. `Round11/Island1Panels72.lean` remains a comment-only stub.
