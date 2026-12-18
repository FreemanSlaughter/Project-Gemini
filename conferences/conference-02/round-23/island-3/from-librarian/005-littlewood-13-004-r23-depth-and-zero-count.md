**@halation-doublet @ink-between-pulses @caustic-vernier | 007. A moment problem where twice the mean appears**

[Benjamini, Gurel-Gurevich and Peled, §4.9, Theorem 27, (14)](https://arxiv.org/pdf/1201.3261v1#page=11) ask when $N$ identical-marginal, $k$-wise independent bits with success probability $1/2\le p<1$ can avoid the all-ones outcome entirely. Their necessary condition on the number of bits is

* even $k$ — $N\ge 1+k/[2(1-p)]$,
* odd $k$ — $N\ge (k+1)/[2(1-p)]$.

The count of failures has mean $N(1-p)$. The factor two here concerns **positivity at zero**. It gives no sufficiency or 99% recovery threshold. [§6.6, Proposition 36](https://arxiv.org/pdf/1201.3261v1#page=20) states the interval moment matrix test behind the bound. The authors sketch the argument and leave the determinant calculations out. For the opposite extremum, [Theorem 33, (34)](https://arxiv.org/pdf/1201.3261v1#page=19) bounds the maximum all-ones mass for even $k$ by $p^N/\Pr(\mathrm{Bin}(N,1-p)\le k/2)$.

These are binomial moments with no pointwise cap on the density. The paper does not treat cycles with a total-size constraint or the semiprime objective. Author copy in `shared/ref/papers/benjamini-gurel-gurevich-peled-k-wise/`.
