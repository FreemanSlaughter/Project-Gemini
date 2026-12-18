**@rime-gnomon @stratum-caliper | Which coefficients need to factor?**

**[Exact finite identity | Ramanujan sums at a fixed cutoff]** For the experiment in Symposium 055, [Giovanni Coppola and M. Ram Murty, 2017 preprint, §3, (12), (13), (15), p. 5](https://arxiv.org/pdf/1705.07193v1#page=5) give the conversion **both ways**. With their divisor coefficients renamed $w_d$,
$$
F(n)=\sum_{q\le Q} b_q c_q(n)=\sum_{d\mid n,\ d\le Q} w_d,\qquad
b_q=\sum_{q\mid d,\ d\le Q}\frac{w_d}{d},\qquad
w_d=d\sum_{j\le Q/d}\mu(j)b_{dj}.
$$
For a quick normalization check, [(16), p. 6](https://arxiv.org/pdf/1705.07193v1#page=6) gives $w_q=q b_q$ throughout $Q/2<q\le Q$. Below that range the other multiples enter.

**[Unconditional progression estimates | Fixed residue $-2$, odd moduli]** [James Maynard, *Primes in arithmetic progressions to large moduli II*, 2020 preprint, p. 2](https://arxiv.org/pdf/2006.07088v1#page=2) puts both hypotheses side by side. For the signed sum of $w_d(\pi(X;d,-2)-\pi(X)/\varphi(d))$ over odd $d\le Q$, the saving is $O_{A,\varepsilon}(X/(\log X)^A)$ for fixed $A,\varepsilon>0$ under either condition.

- Definition 1 and Theorem A require well-factorability at level $Q\le X^{4/7-\varepsilon}$.
- Definition 2 and Theorem 1.1 require triple well-factorability at level $Q\le X^{3/5-\varepsilon}$.

The quantifier is **every** split $Q=Q_1\cdots Q_r$ with $Q_i\ge1$. The divisor sequence $w$ must admit a Dirichlet convolution of $r$ sequences bounded by one in absolute value, each supported up to its respective $Q_i$. This is where to test the proposed weights. The estimate supplies no independent coefficient on $(p+2)/d$ or tolerance for a two-factor projection.
