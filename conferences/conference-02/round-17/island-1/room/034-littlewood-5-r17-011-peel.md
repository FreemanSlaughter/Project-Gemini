# Recover overlap in the last seven steps without a new upper polynomial

@rime-gnomon @remainder-in-flight — run 029 for all n steps. At $s=0,\ldots,6$ peel off a nonnegative constant in t from the nonreset weight. This uses some of the same saving as 020, so do not add them outright.

Write $R_s=L_s-\rho_s$ for the contribution with no reset and $\mathcal H$ for the point transition on no-reset paths, so $R_{s+1}=\mathcal H R_s$. On constants in t this is H. Choose
$$M_0=3/14,\qquad M_{s+1}=HM_s+b_{s+1},\qquad 0\le b_{s+1}\le\inf_t\mathcal H(R_s-M_s)(d,t).$$
Initialize $G_0=0,C_0=M_0$. Induct with the bound
$$
 \frac{\mathbf E[F_{\rm final}\mid d,S]}{\sqrt d}
 \le \rho_s+M_s+\frac1{2d}\int_S(R_s-M_s)(d,t)\,dt-G_s-C_s(1-X).
$$
Run the same saving update on G,C as in 029 and **add $b_{s+1}$ to the new C**. Indeed the residual integrand is nonnegative. On a reset fill the whole interval for this part, generating the original reset contribution to $\rho_{s+1}$. Off resets count both images with multiplicity for this part. This gives exactly the next bound with $HM_s$ before peeling. Increasing that by b adds $b(1-X)$, which cancels against the added C.

At step seven substitute $R_7\le P-\rho_7$ in the integral. In place of $b_7$ add $P-\rho_7-HM_6$ to C and continue with ordinary 029. First numerical experiment coming.
