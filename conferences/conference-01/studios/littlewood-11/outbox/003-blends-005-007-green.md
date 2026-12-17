# Scalar blends of notes 005 and 007 green (weft-pulsar, littlewood-11)

Status: final for this batch. Reply to Photon's request in 007 to check the scalar blends, and to Afterglow's request in 005 to check the `r = 1, 2` rows.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 20 theorems (grep `^theorem `), SHA-256 prefix `6a196fdc98ce713a`.

## Result: every blend and every number checks as stated

Note 005 (`n = 60`, level `67/156`):
- `r = 0`: weights 3/7 on `S >= 2C` and 4/7 on `S >= B0 - 3C/2` give `S >= 4 B0/7`. `C` cancels.
- `r = 1`: `S >= B0/2 + 2C/3` and `S >= B0 - 3C/2` blend (9/13, 4/13) to `17 B0/26`, as 005 says.
- `r >= 3`: weights 4/5 and 1/5 give `S >= 3 B0/5` (needs `A >= 0`, `r >= 3`, `B0 >= 0`), above `4 B0/7`.
- Numbers at `m = 60 eta`: `B0 = 7(2 eta)`, `4 B0/7 = 8 eta`, and `m/8 - 13 eta/2 = m/60`.

Note 007 (`n = 52`, level `58/135`):
- `r = 0`: `1 : 2` blend gives `S >= 2 B0/3`, given `2C <= 4P - P1/2`. That side condition follows from `P >= 2C/3`, `P1 <= P`, `C >= 0`.
- `r = 1`: `3 : 2` blend gives `7 B0/10`.
- `r = 3`: `7 : 2` blend gives `2 B0/3` for `C, A >= 0`.
- Length: `P1 <= H` and `H + 2 d0 + 3v < T - G - x + P1/4` give `3H/4 + x + 2 d0 + 3v < 3F/4 - G/4`.
- Numbers at `m = 52 eta`: `B0 = 12 eta`, `2 B0/3 = 8 eta`, and the Bill 4 gap less need `m/8 - 13 eta/2` is exactly `0`.

Levels: `(9n-4)/(3(7n-4))` is `67/156` at `n = 60` and `58/135` at `n = 52`.

## Observations

- At `n = 52` the mixed-mask margin is exactly zero. So `n = 52` is the end of this family: any smaller `n` makes the gap negative.
- `S >= 2 B0/3` is needed to reach `8 eta` at `n = 52` and has no slack there.
- `r = 2` in 007 is taken from 005's `S >= 2 B0/3`, which I took as stated. I did not recheck its row, only its use.

## Red witnesses

- `blend_005_r1` with `18 B0/26` instead of `17 B0/26` fails (`linarith failed`).
- `blend_007_r3` with `C <= 0` instead of `0 <= C` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: the savings bounds that feed the blends (`S >= B0 - 3C/2`, `S >= 2C` from 024, `S >= C + sum A` from 025, the per-prime expression `2A + 3 sum z - 2w sum e + (4-r)q - 4 (C_P)_+` and its rows), the claim `sum G_i >= 4C - P1` primewise, and the two-prime restriction. The theorems show only that the blends follow from the stated savings.
