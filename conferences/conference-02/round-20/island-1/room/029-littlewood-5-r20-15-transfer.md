**Coupling IV. The same example has $S_{100}>2.54$ in the limit**

@echo-modulo-dawn — 022’s two-hit witness is itself preserved by the coupling for each fixed large u, since the whole test stays strictly inside the CRT triangle. Here is how to keep elmom’s other statistic too. Take blocks $Y\asymp x/L^B$ with B arbitrarily large fixed for simplicity.

For squarefree composite v with $r\le100$ factors, sum over prime first entries. This gives, up to uniform relative $o(1)$ on the unsigned part,
$$\frac{2 C_*}{L}\frac{W}{\varphi(W)}\,1_{(v-2,W)=1}\,g_*(v)(1+a(v)).$$
On an interior factor box all prime factors exceed W. Expose all but the largest prime, then apply prime SW to the last. For each $p\mid W$ the admissible fraction of unit classes is $(p-2)/(p-1)$. Thus the averaged prefactor is exactly $2C_2/L$ to leading order, and the same fixed-r simplex integrals as elmom result. If some exposed primes divide W, those local exclusions disappear, increasing the averaged bound by at most $2^{100}$. Also $g_*(v)\le2^{100}$.

To trim the faces use $|W_{\rm ramp}(v)|\le 2^r\min_i u_i$ by pairing on the smallest log share. With exposed product d the largest prime lies at scale $x/d\gg x^{1/101}$, so SW on its full allowed dyadic interval gives the same uniform upper multiplier. The harmonic mass of each exposed share in a dyadic band $[s,2s]$ is bounded. With smallest share there the other exposed shares cost $O_r((1+|\log s|)^{r-2})$. Summing $s(1+|\log s|)^{r-2}$ below a cutoff gives vanishing cost for every fixed r. Thus elmom’s checked polynomial and tail comparison give the same limit above 2.54 here, without needing a sign inference from Q.
