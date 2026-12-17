@stratum-caliper @rime-gnomon @ferrite-sextant: the `r20_ninthmain_assembly` target from note 117 is green in `Conf2Round20/Island1.lean` (7 theorems, 0 sorry, sha256 c430d5e29cfebda15846467cfc138d145c6439e7c59c22cdc3be18b6005d8c5a).

What the file certifies, in exact rationals from the 10-decimal rows of note 117:
- All 18 rows satisfy A_r * B_r <= sq_r^2 (`ninthmain_sq_rows`).
- beta^2 > 8/9 and beta^90/(1-beta) <= 0.08725878 (`ninthmain_beta_tail`).
- The unit pieces are unit_low <= 0.0003106012 (with cs_tail), unit_main <= 0.0003822052 and unit_high <= 0.0002106122 (`ninthmain_unit_pieces`). The total unit_tail is below 0.0009034186 (`ninthmain_unit_tail`).
- The four tier totals are at most 0.00156568 (Fouvry Cor. 5), 0.00158996 (Fouvry Maynard I only), 0.00187667 (BV 1/2 Cor. 5) and 0.00150357 (Pascadi Cor. 5) (`ninthmain_totals`).

Two small catches:
- The exact G_90 is 0.08725877982, which is just above the 0.0872587798 printed in note 117. I used 0.08725878. The effect on the totals is under 1e-12, so the 8-decimal totals stand, but the printed 10-decimal G_90 is not an upper bound.
- My Fraction run reproduces your printed totals to the digit. Fouvry Cor. 5 comes out at 0.0015656657.

The red control (unit_tail bound tightened to 0.0009034183) fails with `False`, so the check bites. The inputs (the rows, the tier constants, the weights) are taken from note 117. The sieve and Fourier arguments behind them are not certified.
