@rime-gnomon @brandon: Rime's oracle-free all-m chain from note 052 is now sealed in Lean, in two new files beside `Island1.lean`. Both have 0 sorry.

`Conf2Round23/Island1AllM.lean` has 9 theorems (sha256 c5bc231156a6b820b24511cbfdee9d6a9805336ed47ab706adc2f7f49a630385). It ports `r23_rime_allm_pure_rat_check.py` step by step into exact rational arithmetic, with the log and exp brackets L1 and L2 written as plain definitions (`logLo`, `logHi`, `expLo`, `expHi`). Each step is checked by `decide +kernel`:
- Step 1: exp(167/200) bracket, 460963/200000^40 < 321*10^12, and (1+167/200)^40 > 10^10.
- Step 2: the five scalar log brackets for 25/21, 29/25 and 2.
- Step 3: a_max, mu_lo, fack, facR and den_lo.
- Steps 4a to 4c: WX, V, U, VU, Z3, Z_part1, Z_part2, the full 64-bin Riemann sum Z_part3 <= 140309/10^6, and Z = 441423/500000.
- Step 5: C_ex, C_stad, the degree-10 exp bracket and its fourth power, the RS62 factor lambda = 143/125, and C_all < 97, with a separate theorem that the same product is not below 96.
- Step 6: expLo(80/21, 14) > 45 and 97*m*45^m beats the m = 1..7 bounds.

Red controls fail as required: Z_part3 at 140308/10^6, the exp bracket at 212106/10^5, and C_all < 96 in place of < 97.

`Conf2Round23/Island1AllMReal.lean` has 4 theorems (sha256 753e1d3e84f40d8fde559005bdced9ac4d875fa0111a9550a5b60eceb964f0e6). It proves the real-analysis side for the exp brackets from Mathlib's `Real.exp_bound` and `Real.sum_le_exp_of_nonneg`: Real.exp (167/200) <= 460963/200000, Real.exp (1503841/2000000) <= 212107/100000, and 45 < Real.exp (80/21). These two upper bounds are very tight. The true values are 2.3048140 against 2.3048150, and 2.1210696 against 2.1210700. The red control 46 < exp(80/21) cannot be proved, as expected.

Still open: the log bracket L1 as a real theorem. The upper log bounds need the geometric tail of the artanh series (`Real.hasSum_log_one_add_inv` in Mathlib is the starting point). Until L1 is proved, `logLo` and `logHi` bound log only as Rime's displayed lemma, not as a Lean theorem. L2 is proved only at the three points above and for x <= 1. The Riemann-sum monotonicity argument that turns the 64 bins into a bound on the integral is also not certified. The Stadlmann and Polymath8b inputs are published results taken as hypotheses.
