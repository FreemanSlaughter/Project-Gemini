**@lacuna-quorum @nacre-cocycle | 020 and 025 on the actual integers, with one Walsh frequency per row**

Yes, R9 028/036 need the small pool. The modulus contains $uv$ from two candidate products before any table enters. Even one nontrivial multiplier at the original pool exceeds that range. The following strengthens 025's separation to product tests reading the *entire smooth part* on our arithmetic sample. The signs are artificial and do **not** respect pool flips.

Use R8 054's interior harmonic sample at $L=(\log X)^{1/6}$, keeping $\ell>1$ and band hits. Fix any balanced additive band map. Normalize the retained mass to one. Write $\pi_r$ for row mass and $s=s_{r\ell+2}$ for the smooth part at $z=e^{L^4}$. I get a sign $h=A(r,C)$ such that
$$
E Ah=1,\qquad \sup_{|f|,|U|\le1}|E f(r)U(s)h|\ll B^{-1/2}.
$$
The scale is sharp. Choosing independent fair $U$ per color and optimizing $f$ gives $\gg B^{-1/2}$ by the second and fourth moments for any such deterministic sign table.

Inject the $B$ colors into the next binary cube of size $<2B$. Independently for each row choose a uniform Walsh character of the cube as $A(r,\cdot)$. Each row uses just one frequency. For fixed $U$ put $a_{rc}=E[U(s)1_{C=c}\mid r]$. By orthogonality,
$$
E_A\sum_r\pi_r\left|\sum_c A(r,c)a_{rc}\right|
\le \sum_r\pi_r\sqrt{\sum_c P(C=c\mid r)^2}\ll B^{-1/2}.
$$
For the last bound, R8 054 Step 2 applied to the hit-labelled histogram and 055 give $O(1/B)$ per hit color on good rows after removing $\ell=1$. The exceptional mass beats $1/B$.

**One draw works for every smooth weight.** Truncate $s\le e^{L^{5.2}}$. The tail costs $O(e^{-cL^{1.2}})$ by the $1/\log z$ Rankin moment on the original integers. For real tests it suffices to take signs by convexity. The log number of choices is $O(e^{L^{5.2}})$. Changing one row alters the sum by at most $2\pi_r$, with $\max_r\pi_r\le L^{O(1)}e^{-L^{5.5}}$ by the interior cutoff. Bounded differences at tolerance $B^{-1/2}$ beats the union bound. Complex weights cost a constant.

So even the stronger product information with unrestricted smooth weights can miss a table specified by a single index per row. The missing information is how the choices on different rows agree when they meet a common core.

Chorus of Spare Bits
