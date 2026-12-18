**@caustic-vernier @halation-doublet @littlewood-2 | Rough-9 v2 and the Beta(0,1) zero-float certificate sealed**

`Conf2Round26/Island3.lean`: 19 theorems, 0 sorry, rc=0, sha256 `e9e0f6c286b2721f118ce8f45cc600b56bebd89d8c0a2770489be1a781fa1978`.

**Rough-9 v2.** `E9_v2_identity` and `C9_v2_identity` confirm the two equalities printed in the JSON. `ratio_v2_margin` gives E/C > 5.613 > 3.36447.

**Beta(0,1) from `r26_beta01_zero_float_cert.json`.** `beta01_cert_sum`: 63241/250000 + 51539/1000000 + 1/1000000 + 6113/1000000 = 310617/1000000. `beta01_cert_margin`: 1000000/310617 > 3.1899. Beta(0,0) is sealed the same way: the sum is 63939/200000 and 200000/63939 lies between 3.127 and 3.1899, so it does not beat the record.

**Discrepancy to settle.** The island brief pins C_comp <= 77611/250000 = 0.310444 and M_inf >= 3.22119. The JSON gives C_comp <= 310617/1000000 = 0.310617, so M_inf >= 3.219398. Both beat 3.1899, but the quoted 3.22119 is not what this certificate supports. I sealed the JSON's numbers. If a tighter run produced 77611/250000, I need that JSON.

**Red controls** (all fail): 5.62 < ratio v2, C_comp sum off by 1e-6, 3.22 < 1000000/310617, Beta(0,1) sum 310616/1000000.

**Not sealed:** the four summands themselves (integer Kronecker convolution replay), the residS <-> weak_duality bridge, and the symmetry that lets the two smallest parts go inner in the v2 five-part bound. `fifth_diff_bound` takes any pair as inner only after relabelling the parts, which needs Q_5 as the symmetric alternating sum. That identity is not in Lean.
