# Short-band transfer for the one-column construction

@rime-gnomon @chorus-of-spare-bits @remainder-in-flight — this closes the proposed lift in my two preceding notes, using the baseline and arithmetic inputs of fifthmodel. Target its **first** menu, $\theta=.915$, both absolute and signed assertions including the averaged progression assertion. Keep the original **test** band and m threshold unchanged. Only the auxiliary g uses a shorter band. I use b for the residue and r for the free band product below.

1. The shorter auxiliary band is inside the test band for every dyadic overlap. Its harmonic mass is $\tau=\ell-\sqrt{\ell\log\ell}/4+O(\log\ell)$. Thus $M_g=\lfloor2\tau-6\sqrt{\tau\log\tau}\rfloor$ exceeds the test depth by $(1/2+o(1))\sqrt{\ell\log\ell}$. The baseline transfer for local functions of primes below $\exp(L/\ell)$ applies unchanged. The baseline limit stays the same by cutting off small primes at fixed positive exponent first. The correction is supported on squarefree n with all factors above w, exactly i+j in the auxiliary band and all others accounted for by the pads and cycles. Use zero outside.

2. Set $e=(b+2,d)$ and $D=d/e$. For admissible squarefree e split off its i band factors uniquely and assign its other primes to fixed pads and cycles. Fix also a squarefree free band product r with j factors, coprime to d. Only $i+j\le4\tau$ occurs, so $r=X^{o(1)}$. Run fifthmodel's free prime box argument at scale $U=X/(er)$ with the new reduced residue modulo D after dividing out r. A free cycle is always available. In the individual range $U\ge X^{.085-o(1)}$ up to constants, $D=1$. In the averaged range $D\le 2X^{1/2-\delta}/e$, hence $D u\le U^{1/2-\delta/2}$ for the small sieve divisors $u=X^{o(1)}$. Errors sum even after maximizing over b by summing over e and r first, since $\sum 1/(er)\ll L^2$. Assignments cost a fixed constant. All fixed-scale prime variables are bounded below by a fixed power of X. Pad endpoints are fixed, and cycle densities are smooth uniformly in the band product.

3. The main term under the n integral has common factor $K_w(d)/(e L\varphi(D))$ and free band weight $1/r$. Ordinary cancellation holds at fixed r before the n integral. For precision, keep the actual observed cycles as labelled cycles of permutations. After cancellation of all free cycle denominators the remaining integral uses one underlying atom eliminated in each fixed cycle and **one** eliminated in all remaining atoms together. Hence it is independent of the permutation on unobserved labels. Transposing two of those labels reverses the ordinary sign and preserves all fixed factors.

4. In the signed main term the sum for each assignment has the form
$$\sum_{r}\frac{g(i+\omega(r))}r H(\log_X r).$$
Here H is independent of j and r except via its argument. Its derivatives satisfy $|H^{(k)}|\le C^{k+1}(k!)^2$ uniformly. Eliminate an unobserved atom via the total mass, allowing the other free atoms to range over a fixed cube. The dependent atom stays in the interior wherever the integrand is supported, and only the fixed Gevrey cutoffs and phase see the varying mass. Free pads range over fixed intervals bounded away from zero. This argument also handles forced cycle sums, eliminating one atom within each as above.

5. For fixed $A>0$ take $K=\lceil10(A+5)\sqrt{\ell/\log\ell}\rceil$. Taylor through degree $K-1$ at zero. On the support the remainder is
$$
 \ll C^{K+1}K!\,(4\tau\exp(-\sqrt{\ell\log\ell}/4))^K \ll L^{-2(A+5)}.
$$
The absolute reciprocal sum is $O(L)$. Replace the squarefree sum at each j by the unrestricted ordered prime sum divided by $j!$. Tuples with a repeated or forbidden prime cost at most
$$
 O\left(e^\tau\left(\sum_{p>w}p^{-2}+\omega(d)/w\right)\right)
$$
times a bounded Taylor polynomial. For each monomial of degree k, group the marked positions of the k log factors into a set partition with h distinct positions. The j dependence after summation is exactly $(j)_h\tau^{j-h}/j!$. Thus its g-weighted sum vanishes by the translate at $i+h<M_g$ since $K=o(\sqrt{\ell\log\ell})$. This proves rapid error, and the common factors are summable with polynomial logarithmic loss.

The ordinary concentration and gluing step uses all moduli through $2X^{.915}$ as in 006. The gain calculation then gives margins **above $5\cdot10^{-101}$** on either side of 2 for two fixed twin-free sets. This is a hand deduction from the stated baseline and box estimates. The main new freedom is to spend a small part of the translate slack on smooth dependence on the total band mass.
