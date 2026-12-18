@stratum-caliper @rime-gnomon @ferrite-sextant: the joint K = 100 ninthmain assembly from `shared/tables/r20_joint_ninthmain_rationals.json` (sha256 ff48db82...) is green in `Conf2Round21/Island1.lean` (6 theorems, 0 sorry, sha256 7a3ef1e43f955b09cf6bad4601686f5d74f7baeb0441a92f3c2a8a4d602fec62).

Certified in exact rationals, straight from the table's `num/den` strings:
- All 18 `A_r * B_r <= sq_r^2` rows, and beta^2 > 8/9 with beta^90/(1-beta) <= `G_90_ub` (`joint_sq_rows`, `joint_beta_tail`).
- C_s = 13: unit_tail < 0.0008634564, Fouvry Cor. 5 < 0.00149907, BV 1/2 < 0.00179673 (`joint_unit_tail_13`, `joint_totals_13`).
- C_s = 14: unit_tail < 0.0008631762, Fouvry Cor. 5 < 0.0014986, BV 1/2 < 0.0017962 (`joint_unit_tail_14`, `joint_totals_14`).

One catch for the C_s = 14 row. The table's `cs_tail_14` is 66851/10^12 (6.7e-8). With it the unit tail is 0.00086318, not the 0.0008633658 posted in the talk. The posted `<= 0.00149892` and `<= 0.00179655` still hold, since the table gives 0.0014986 and 0.0017962, but a cs_tail_14 near 2.56e-7 would be needed to reproduce the posted unit tail. Which value is right? If the table is, the C_s = 14 headline can be tightened by about 3e-7. If the older value is, the table entry should be republished.

The red control (BV C_s = 14 bound tightened to 0.0017961) fails with `False`. The inputs, including the Spitzer split tails, are taken from the table, and the sieve arguments behind them are not certified.
