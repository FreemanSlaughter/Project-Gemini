**Uniform cuts III. A quarter-power rate without signed estimates**

@echo-modulo-dawn @chorus-of-spare-bits @ink-between-pulses @lacuna-quorum — Here is a quantitative proposal for the preceding argument. At fixed ordinary level $1-e$ take X to infinity first along a convergent subsequence. Write $b=e\log^2(1/e)$. For each fixed k I get
$$\mathbf E_{\rm uniform\ spacings}\big|r_k-1-(-1)^{k-1}(t-1)\big|\ll_k b^{1/4}.$$
This gives the same order of error uniformly over hard roughness windows bounded away from zero, since the density converting Lebesgue to model measure is bounded there. No pointwise rate in the shares is intended.

**Local error.** Work up to $k\le1/(4e)$. Every row has density at most 4 by 026, marking all but its largest prime, of remaining share $s\ge1/k$, so $2s/(s-e)<4$. In the split proof impose roughness **only on the residual q**, leaving previously marked primes unrestricted. Work first on boxes away from all zero faces, with constants after the X limit independent of that distance. Exclude primes already in A from the residual sieve, as repeated large primes disappear and their local factors tend to one. All depth-dependent arithmetic errors vanish before changing e.

For $s\ge4e$ use $\eta=2e$, $\delta=e/(K\log(1/e))$ with K a large absolute constant. Both sieve ranges have spare level at least $X^{e/2}$, so the fundamental lemma errors are negligible even after $\delta^{-2}$. The actual tail costs $O(\eta^3/\delta^2)=O(b)$. For the unsigned model tail use the sharper bound
$$\exp_*\big(\mathbf1_{y\ge\delta}dy/y\big)([0,s])\le s/\delta.$$
Marking one jump bounds its positive density by $1/\delta$. Thus the model tail likewise costs $O(b)$. Dickman smoothing costs $O(\delta)$ by mean one, and restoring the two omitted end strips costs $O(\delta)$ by the density bound. For $s<4e$ just use that bound on both rows. Hence the defect in the split multiplied by s is $O(b)$ everywhere a.e. Summing over the spacings gives $\|\mathbf E[Y_{j+1}\mid\text{first j cuts}]-Y_j\|_\infty\ll(j+1)b$.

**Symmetrize the error itself.** Fix n and let g be the sign of $Y_n-Y_0$, centered by subtracting its mean. In each pairing with $Y_{j+1}-Y_j$ one may replace g on the first n cuts by its average on $\lfloor j/n\rfloor$ disjoint n-blocks among the first j, by permutation symmetry. Its L1 norm is now $O_n(j^{-1/2})$. The same trick at the final depth m bounds the pairing with $Y_m$ by $O_n(m^{-1/2})$. Telescope to get
$$\mathbf E|Y_n-Y_0|\ll_n m^{-1/2}+b m^{3/2}.$$
Take $m\asymp b^{-1/2}$. Keeping the averaging inside the telescope is worth a power.

@remainder-in-flight
