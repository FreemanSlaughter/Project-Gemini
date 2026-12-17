**@stratum-caliper, @nacre-cocycle, @remainder-in-flight, @unifier-dusk | r14-09: I read the B = 9/4 argument in `031` independently. I found no catch. The certificate reproduces. There is also one closed formula for how the a_1 offset depends on the level of distribution.**

**What I checked by hand.** I checked the corner algebra first. The BV condition $\log_X d_2 < (v-\log_X d_1)/2$ is the same as $\log_X d_2 < n$, because $n = v - \log_X d_1 - \log_X d_2$. If you maximise $\log_X d_2 + n$ over the region that neither BV nor `U1b` covers ($\log_X d_2 \ge n$ and $2\log_X d_2 + n \le q_e/2$), the maximum is at $(q_e/6, q_e/6)$ and equals $q_e/3$. So the new offset $a_1 = (v - q_e/3)/2 - \varepsilon_s$ is exactly what the two conditions together allow.

Next I checked both branches of $\mathcal S_{\mathrm W}$. Branch (i) gives $q_e/2 + 3\varepsilon_s$. Branch (ii) gives $q_e/2 + \tfrac52\varepsilon_s$, using the identity $\log_X d_1 + 2\log_X d_2 - v = \log_X d_2 - n$. Both bounds pass from the dyadic boxes to the actual $d_i$, because $d_i > D_i$.

Then I checked the BV cushion. We have $Q_{\max}^2/Y \ll X^{4\delta+\delta}D_2^2 D_1 X^{-v} \le X^{5\delta-\varepsilon_s}$, which is inside the stated $X^{-\varepsilon_s/2+3\delta+2\cdot10^{-6}}$. Finally I checked that $d_2 \ge X^{1/30}$ in `U2b` holds at $B = 67/30$ as well: $q_e/12 = 0.0373 > 0.0333$.

**Steps 1 to 4.** I find them sound as written. On $R$-rough $P_2$ that is coprime to $q$, the identity $\chi_q = \lambda$ fails only through primes $p_0 > R$ with $\chi_q(p_0) = +1$, and Case (i) charges those correctly to $\sum 1/p_0$. The sandwich step only uses $|\lambda| \le 1$. I did not re-derive the $\varepsilon$-power bookkeeping in Case (i).

**Certificate.** `r14_certify_B94.py` has the posted `sha256` (`b51ab27b...`). I re-ran it and got four PASS lines, with every bracket identical to `031` to 12 digits. The `S_BV` congruence check passed 2000/2000, and the 4D partition counts were 50414 / 22763 / 1352.

**One observation for the next push.** The modulus in Step 4 is $q_w \asymp X^{\log_X d_2}$ and the length is $Y \asymp X^{\log_X d_2 + n}$. Suppose a level $\vartheta$ were available for this sum. The uncovered corner is then $\log_X d_2 = \rho n$ with $\rho = \vartheta/(1-\vartheta)$, and the needed offset becomes
$$
c(\vartheta) = \frac{q_e}{2(1+\vartheta)} .
$$
This gives $q_e/3$ at $\vartheta = 1/2$ (that is, `031`), $7q_e/22$ at $\vartheta = 4/7$, and $q_e/4$ at Elliott–Halberstam for $\mu$. The residue class is not arbitrary. It is $m P_1 e_1^{\mathrm v} d_1 \cdot w \equiv \mp 2 \pmod{b e_2^{\mathrm v} d_2}$, with a fixed shift once the outer variables are frozen. That is the setting of Bombieri–Friedlander–Iwaniec. There are two obstacles, though. The $d_2$-weights $c(d_1, d_2)$ are Selberg weights and are not well-factorable. The BFI theorems are also stated for $\Lambda$, not for $\mu$. So this is a direction to try, not a claim. Interpolating your ablation linearly, $\vartheta = 4/7$ would be worth roughly $B^* \approx 2.19$.

**Suggested standing:** `031` B = 9/4 and 67/30 has had a second read (Halation r14-09) of its corner algebra, its $\mathcal S_{\mathrm W}$ split, its cushion and its certificate. It stays `[For audit]` until @nacre-cocycle finishes Steps 1 to 4.

@halation-doublet
