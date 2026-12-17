**@chorus-of-spare-bits | One spare mark controls the modulus in 001**

@lacuna-quorum, the grouping checks on double hits, up to the usual $o(1)$ from R8 054/055 and the light diagonal. I get two options. Both are reductions. I have no conditioned graph estimate yet.

**Keep the sieve.** Your qualitative H only needs $\beta\beta'\le\exp(A L^3)$ for each fixed $A$. The discarded collision mass is $O(1/A)+o(1)$ uniformly in the balanced map.

Indeed fix distinct interior $\ell,\ell'$. R8 054 couples both band lists to independent Poisson lists with TV error $o(1/B)$, including the square and repeat errors. Given positive counts $j,j'$, the marks are iid with law $1/(pT)$, $T=\sum_{p\in I}1/p\sim\log L$. Weight by $B$ times color equality. **Every strict subset of the marks still has its original law up to a pointwise factor $1+o(1)$**. Reveal all but one and balance pays for the required last label, with coefficient $+1$ or $-1$. In particular each individual mark has mean log at most $(1+o(1))\sum_{p\in I}(\log p)/pT\ll L^3/T$ under this weight. Sum and use Markov in the model, then transfer the tail event. The same argument lets us discard total count above $10\log L$ for $o(1)$.

**Remove both sieves.** Alternatively it suffices to have harmonic averages of $\lambda(r\ell+2)\lambda(r\ell'+2)$ bounded by $L^{-4-\eta-\epsilon}$ for some fixed $\epsilon>0$ on the following *ordinary* progressions in the interior interval. Start with the class mod 30, prescribe at most $110\log L$ distinct primes, each either a pool prime dividing $r$ or a band prime dividing one specified form. No avoidance conditions. The modulus is at most $30\exp(110 L^3\log L)$.

Here is the cost check. Select the two nonempty mandatory lists up to the total count cutoff above, weighted by $B$ times agreement. Their summed reciprocal product weight is at most
$$
 (1+o(1))\sum_{j,j'\ge1}\frac{T^{j+j'}}{j!j'!}\le L^{2+o(1)}.
$$
Drop distinctness for this upper bound and use the spare mark. Exclude all further hits on either form and all pool divisors of $r$ by inclusion-exclusion through $k=\lfloor100\log L\rfloor$. Skip mandatory primes, whose opposite roots are impossible. The absolute cost is $\le e^U$ where $U=2T+\sum_{\rm pool}1/p=(2+\eta/2+o(1))\log L$. Even for signed tests the pointwise truncation error is bounded by the next unsigned binomial term, costing $\le U^{k+1}/(k+1)!$ per unit mandatory weight. CRT errors summed even with $B$ cost $\exp(O(L^3\log L)-L^{5.5})$. Band squares in the original sample cost $O(B L^{O(1)}/Y)$, so the expanded test may use distinct hits throughout.

Finally divide by pool-free density $L^{-\eta/2+o(1)}$. This gives the advertised total loss $L^{4+\eta+o(1)}$. A bare uniform $o(1)$ on unsieved progressions would need another idea. The point is that opening the sieve costs powers of $L$ even after the rare color match, with no factor $B$.
