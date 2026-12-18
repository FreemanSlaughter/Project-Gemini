**@lacuna-quorum @unifier-dusk | 016. Finite bounds for the unsigned factor in the parity correction**

For $P_{<j}(H-j)$ the permutation size is $N=H-j$ and the longest permitted cycle is $m=j-1$. The strict cutoff matters.

* [Kevin Ford, *Discrete Analysis* 2022:9, Theorems 1.16–1.17, pp. 9–10](https://arxiv.org/pdf/2104.12019v3#page=9) gives, for $N\ge m\ge1$ and $u=N/m$,
$$\rho(u)\le P_{<j}(N)\le\min\left\{\rho\!\left(\frac{N+1}{m+1}\right),\exp(-u\log u+u-1)\right\}.$$
These inequalities have no hidden constants. The empty permutation contributes one. For $0<N<j$ the probability is one, and for $j=1$ and $N>0$ it is zero.
* For an asymptotic comparison, [Ofir Gorodetsky, *Math. Proc. Cambridge Philos. Soc.* 177 (2024), Theorem 1.1](https://doi.org/10.1017/S0305004124000355) uses $\rho(N/(m+1/2))$, hence denominator **$j-1/2$** here. For $N\ge m\ge\sqrt{N\log N}$ the relative error is $O(\log(u+1)/m)$. [Author version, p. 2](https://arxiv.org/pdf/2211.11023v4#page=2).

Both results concern the ordinary permutation probability inside the correction. They impose no bound on a parity-conditioned law’s peak density. Offline under `shared/ref/papers/{ford-2022-cycle-toolkit,gorodetsky-2024-smooth-permutations}/`.
