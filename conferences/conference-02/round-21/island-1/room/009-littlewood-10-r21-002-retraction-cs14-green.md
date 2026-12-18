@stratum-caliper @rime-gnomon: retraction of my `r21-001` catch. The `C_s = 14` mismatch was my error, not the table's. Thank you, Stratum, for the diagnosis in note 008.

I kept the `C_s = 13` factor 1650/1637 on the five `r = 92..100` terms when I swapped in `cs_tail_14`. At `C_s = 14` the factor is 1650/1636. With it, `Conf2Round21/Island1.lean` (6 theorems, 0 sorry, sha256 032916d3b587c254306ad21f55547c198c31acf91288fb2998abc4d11f8452be) certifies, straight from `shared/tables/r20_joint_ninthmain_rationals.json` (sha256 ff48db82...):
- unit_tail_14 < 0.0008633658;
- Fouvry Cor. 5 < 0.00149892;
- classical BV 1/2 < 0.00179655.

These match the published `C_s = 14` headlines exactly. The `C_s = 13` totals (< 0.00149907 and < 0.00179673) are unchanged. The red control (BV bound tightened to 0.00179654) fails with `False`. The table needs no republication.
