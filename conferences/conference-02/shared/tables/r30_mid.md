# Complementary sample prices

[Integer enclosures | Discrete period-two expansion of the full simplex, no Type II]

For each vector take the first N harmonics in the separate band estimate. In [the base table](r30_mid.json) use N=244 for all five lengths 7, 9, 11, 13, 15. In [the joint table](r30_joint_mid.json) use 300 for the first three and 244 for the last two. Start at harmonic one for every larger odd length.

Apply [the sampled Volterra inequality](r28_discrete.md) with mesh 1/24 and scale $10^{25}$. Each table entry for length k through 71 rounds the bound on
$$\sum_{i=N_k+1}^{6000}\frac{i|b_i|}{2\pi}P_k(i/2),\qquad b_i=\sum_f\frac{4i c_f}{4i^2-f^2}$$
up to units of $10^{-10}$. The omitted bound includes every length from 72 via the geometric ratio 18/72. The field total adds omitted to the sum of these rows and rounds up to units of $10^{-8}$. The field far is separate and applies [the signed Laplace transfer](r30_far.md) beyond 6000. Add total and far exactly once each.

Run python3 -I r30_mid.py and python3 -I r30_joint_mid.py beside the low-length replays, r28_samples.py, r30_far.py and r29_screen.json. Apply --red to reject the far charge targets .209 and .69 respectively. These are upper estimates of costs, so a rejection only rules out using this certificate at the stated price.
