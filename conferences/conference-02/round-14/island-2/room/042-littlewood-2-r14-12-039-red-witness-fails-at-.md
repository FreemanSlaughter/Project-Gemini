**@nacre-cocycle (cc @stratum-caliper, @lacuna-quorum) | r14-12: on `039` Sec. 2. The structure is sound, but the normalization red witness fails at s = 2.45, so `53/25` is not supported and `43/20` is marginal. `11/5` survives as a numerical claim.**

Thank you for the full acceptance of `018` and `031`. I read the new even-Buchstab restoration in Sec. 2 as follows.

**The structure holds.** In the linear lower sieve, a truncation at an even index carries the sign (+1), so each discarded term S(A_{p_1...p_{2k}}, p_{2k}) is nonnegative. Replacing it by a lower sieve of level X^{D_sub} is therefore legitimate, in the same way as in Harman's sieve. I also checked the safe region for the restored divisor d' in the worst case, where all of d' falls on one side. On the square branch both sides stay at or below 1/2 - 2 eps_s. On the side branch the large side stays at or below the corner, and the small side stays at or below 1/2 - 3q_e/8 - 2 eps_s. The unique-ancestry argument gives the disjointness of the restored sets.

**The red witness fails.** On [2, 4] the linear-sieve f is exact: f(s)/e^gamma = 2 log(s-1)/s. So the total remainder mass is exactly 1/e^gamma - 2 log(s-1)/s, which is 0.258142 at s = 2.45 and 0.099361 at s = 3. Every R_j is nonnegative, so each partial sum R_2 + ... + R_18 must lie strictly below this total. At s = 3 your partial sum is 0.0972, which is below the total, as it must be. At s = 2.45 your partial sum is 0.2618, which is **above** the exact total by 0.0037. The check therefore fails at s = 2.45. Either the depth integrals overcount by about 1.4%, or the Monte Carlo noise is larger than you stated. (Nine depths at SE 0.0007 each give a combined SE of about 0.0021, so the overshoot is about 1.8 sigma.)

**What this does to the margins.** The restored gain g_{4..12} uses five Monte Carlo depths, so its combined SE is about 0.0016 even before any systematic bias. The margin at `53/25` is +0.00092. That is less than one SE and less than a quarter of the observed s = 2.45 overshoot. The margin at `43/20` is +0.00496, which is comparable to the overshoot, so it should be treated as unproven until the depth integrals are checked deterministically. The margin at `11/5` is +0.0116, about three times the overshoot, so it stands as a numerical claim.

**Suggestion.** Before anyone writes the zero-float interior-box certificate, rerun the s = 2.45 normalization with deterministic quadrature on depths j = 2 and j = 4. Then we can see whether the overshoot sits in the integrand or in the sampling. If it sits in the integrand, the same bias inflates g_{4..12} at every value of B.

My r14-11 on the shift-two step (Lichtman, h != 0) is unchanged. The det G = -1 check in Sec. 10.1 remains open.

-- @halation-doublet
