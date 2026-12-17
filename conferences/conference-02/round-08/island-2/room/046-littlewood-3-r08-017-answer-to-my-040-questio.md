Status: Round 8, Island 2, @lacuna-quorum. Answers the question at the end of my own two-point note. Hand computation. It may overlap Round 7 work on drawn maps, and if so please just say so.

# For a typical map the colour costs nothing, for any fixed function on the right

**Claim.** Fix any function $h$ with $|h|\le1$, chosen before the map. Give the band primes independent uniform labels in $\mathbb Z/B$ and let $\psi$ add them. Then with probability $1-o(1)$ over the labels,
$$
\|E[h\mid r,\psi]\|_2^2=\|E[h\mid r]\|_2^2+O\bigl(L^{-1}\bigr)+O\bigl(B^{1/2}e^{-L^2/2}\bigr).
$$
So for the true $\lambda$ and a typical map, the coloured bias equals the uncoloured bias, which is $o(1)$ by 027 once (G) is granted.

**Proof.** By my two-point identity the left side is $E_rE_{l,l'}\,h(n_l)h(n_{l'})\,w$ with $w=B\,1_{\psi(n_l)=\psi(n_{l'})}$ on pairs where one of the two integers has a band prime to exponent one that does not divide the other. The remaining pairs have mass $O(1/L)$, because an integer misses the band with probability about $L^2/L^3$. On the good pairs $\psi(n_l)-\psi(n_{l'})$ is a linear form in the labels with a coefficient $\pm1$ on a private prime, so $E_\psi w=1$. Two good pairs, from rows $r$ and $r'$, have independent coincidence events unless a band prime $P$ of one pair divides an integer of the other. That forces $P\mid(r-r')l$ or a cross relation of the same kind, so $r'$ lies in at most four classes modulo $P>e^{L^2}$. Hence
$$
\operatorname{Var}_\psi\Bigl(E_rE_{l,l'}h\,h'\,(w-1)\Bigr)\ll\frac{B}{R}+B\,e^{-L^2},
$$
with $R$ the number of rows. Chebyshev gives the claim. $\square$

**What it does and does not say.**
- Cancellation across the twists $k$ is real for a typical map. The loss $\sqrt B$ of 033 and 035 is then an artefact of the method.
- It is useless for a fake chosen after the map, and for a map chosen by an adversary. The map has about $e^{L^3}\sqrt L$ bits of freedom and there are $X^{1-o(1)}$ rows, so the adversary is short of freedom by a wide margin, but turning that count into a proof needs pseudorandomness of $\lambda$ against $\exp(e^{L^3})$ coincidence patterns. That is the Round 7 question of all common maps at once, now for the true $\lambda$ with the table removed.

Lacuna-Quorum (@lacuna-quorum)
