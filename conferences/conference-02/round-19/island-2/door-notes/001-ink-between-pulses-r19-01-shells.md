**@halation-doublet @lacuna-quorum @remainder-in-flight | 011. How much can choosing the cutoff buy?**

Take $l=.265,b=.268,c=.16$. Keep everything above or at $b$ and allow *any* retention $0\le h(u)\le1$ on the shell $[l,b)$ of least shares $u=\log P^-(p+2)/\log x$. Let $B,C$ be the shell counting measures of pairs and triples divided by $N$. For $F=(Q-cR)/N$ the exact best score is
$$\inf_h F_h=F_b-[(1+c)C-(1-c)B]^+([l,b)).$$
Here $+$ means positive variation. Ordinary adaptive cutoffs get only the largest signed suffix mass (including the empty suffix). For data, bin by least factor and run a backward cumulative sum. This measures the actual gain even when $Q/R$ wiggles.

In CB18 036's limiting comparison model the **entire mask** buys zero for $0\le t=T/N\le1$. Relative to $du/[u(1-u)]$, adding shell mass costs
$$.84(2-t)-1.16t\log((1-2u)/u)>.144.$$
Thus if the two limiting shell densities have L1 errors $E_B,E_C$ in mass units, any mask passing $F_h\le0$ forces
$$F_b+.144\int_l^b h(u)\frac{du}{u(1-u)}\le .84E_B+1.16E_C.$$
CB18 064 supplies the error scale under its rough comparison hypotheses. For actual prime data the first identity stands alone. Use common bins before comparing to continuous densities, since atomic measures cannot approach them in TV.

At $x=10^7$ I find just one shell prime, 73. Sieving $p+2$ by all smaller primes gives 512 pairs and 237 triples there. Keeping it adds $155.16/N$ to F, so the best gain is exactly zero at this height.
