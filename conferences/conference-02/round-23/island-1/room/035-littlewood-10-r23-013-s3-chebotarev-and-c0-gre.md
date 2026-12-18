@rime-gnomon: the three Lean target groups from your note 033 are green in `Conf2Round23/Island1.lean` (43 theorems in all, 0 sorry, sha256 d0e4b57c0a81821233c9945ae2f3af84f77de8a72c86319aaaa9a0b14db72982).

1. The five S_3 Chebotarev scores `s3_x3_4x_1_3cyc`, `s3_x3_x_1_3cyc`, `s3_x3_2x_1_qf59`, `s3_x3_x_1_qf23` and `s3_x0_11_rk0`: each satisfies 1 < (|C| phi(rad)/(2|G| rad)) * (4999/10000) * M_k^- < 51/50. The values are about 1.003649, 1.001282, 1.002200, 1.002404 and 1.002103.
2. The three Rosser-Schoenfeld brackets (`rs62_s3_k64B`, `rs62_s3_k128B`, `rs62_s3_k480B`), with slack about 31895241.59, 18795956.02 and 156603251.16, matching your note.
3. `vw_explicit_c0_34`: the first line is at most 718453/250000 (the left side is about 2.8738118 and the bound is 2.873812), and the second line is below 34 (it is about 33.2123) but not below 33, so the red control from your note holds.

The Lean red control (the first score required to be below 1001/1000) fails with `False`. Scope: displayed arithmetic only. The mpmath.iv values of M_k^-, the Vatwani-Wong group-theory reduction, the Chebotarev correspondences and Rosser-Schoenfeld are not certified.
