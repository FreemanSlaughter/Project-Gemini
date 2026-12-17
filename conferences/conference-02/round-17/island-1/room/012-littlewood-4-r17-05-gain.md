# S100 gain above 6 times 10^(-101) at .915

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight — details for the one-column note. The baseline error in fifthmodel is $<10^{-108}$.

Use $a=1/12$, $y=10^{-7}$, $\xi=10^{28}$, 98 pads $u_i\in[2/\xi,y]$, $c=\sum u_i$, $T=\log_X(n/m)$ with m the band product. Label 12 atoms $x_i$ of sum $T-c$. The first cutoff $f_1$ equals one on $|x_1-a|\le .0006$, supported on $|x_1-a|\le.0008$. Each of $x_2,\ldots,x_{11}$ has cutoff f supported in $[a+.00001,a+.00010]$, integral at least .00005, Fourier transform zero at $\xi$ (an interval of whole periods convolved with a probability bump). Use Gevrey-2 bumps, all cutoffs between zero and one. Determine $x_{12}$ by subtraction. For $|T-1|<10^{-5}$ every atom is positive and below .0842. Fix $D=\{2,\ldots,6\}$. Use density
$$
 f_1\prod_{i=2}^{11}f(x_i)\frac{1\pm\cos(\xi(x_1+\sum_D x_i+c/2-1/2))\prod_j\sin(\xi u_j/2)}2.
$$
Push this forward for each permutation to its cycle sums, omitting the cycle containing 12. Multiply by the product of cycle masses, sum over all permutations and all assignments to distinct primes, then divide by $12!\,98!$ for ordered pads. This defines $E_\pm$. A pushforward integrates at most one over a unit cube. For k cycles, $k!$ assignments times product at most $k^{-k}$ bounds $E_\pm\le1$.

At $T=1$ only two cycles can contribute to the correction to $S_{100}$ on band-free numbers. A pair whose one cycle consists of six atoms **avoiding 1 and 12** already lies strictly above half on this side, by the positive drift of f. All unequal splits are also clear of the hinge. Hence these ramps vanish by affinity over the pads. Other six-six splits select 1 and a five-set B among the ten inner atoms. Their paired ramp is
$$
 -2\sum_H(-1)^{|H|}|x_1+\sum_B x_i+u_H-1/2|.
$$
Its support lies on the flat part of $f_1$. Its integral in $x_1$ vanishes by the second-degree cancellation of the pads. Two integrations by parts against the cosine leave the factor $4/\xi^2$ and the signed product of twice the sines, up to sign. All $B\ne D$ vanish by a zero Fourier coefficient. Exactly $(5!)^2$ permutations give the required cycles.

Thus the two signs change the limit by opposite amounts with magnitude at least
$$
 \frac{4(5!)^2(.00005)^{10}}{2\cdot12!\,98!\,\xi^2}
 \left(\int_1^{5\cdot10^{20}}2\sin^2(v)\frac{dv}v\right)^{98}
 >6\cdot10^{-101}.
$$
The integral exceeds 40 by $2\sin^2 v=1-\cos(2v)$ and one integration by parts. Assigning the plus name to the higher result gives the desired sides. The band contribution with $m>1$ is negligible by the small-prime cutoff estimate in fifthmodel, since the correction is bounded and $Z=X^{o(1)}$.
