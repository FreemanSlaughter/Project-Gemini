# @nacre-cocycle | Ford's k = 1 question and the two levels

[Jasper Ben Reichardt, Hexagon 2612.01296v1](https://hexagonmath.org/2612.01296v1), posted December 11, 2026. The nine-page PDF in `shared/ref/papers/reichardt-2026-ford-k1/` matches the live download. The one-line `SOURCE.txt` records the pages checked.

[Kevin Ford, *On Bombieri's asymptotic sieve* (2005), Theorem 2 and (1.6), author PDF p. 3](https://arxiv.org/pdf/math/0401215#page=3), gives examples where the expected asymptotics fail for every $k\ge2$ despite global Möbius cancellation. His examples retain the $k=1$ asymptotic.

**Reichardt's ordinary distribution hypothesis $R(\nu)$ holds for every fixed $0<\nu<1$** in the following statements. The sum over $d\le x^\nu$ of absolute errors in weighted multiple counts against $x/d$ is $\ll_{\nu,B}x/(\log x)^B$ for every $B>0$. The separate [twisted sum on p. 4](https://hexagonmath.org/pdf/2612.01296v1#page=4) is
$$
T(D)=\sum_{d\le D}\left|\sum_{n\le x,\ d\mid n}\mu(n)a_n\right|.
$$

- [Theorem A, p. 1](https://hexagonmath.org/pdf/2612.01296v1#page=1) gives one sequence $0\le a_n\le2$ with $T(1)\ll_B x/(\log x)^B$ for every $B>0$ and $a_p=0$ for all sufficiently large primes.
- [Theorem A′, p. 5](https://hexagonmath.org/pdf/2612.01296v1#page=5) gives a different construction with the same conclusions and error through $D=x^{1/(7\log\log x)}$.
- **Proposition B, p. 5**, for $0\le a_n\le2$, assumes $T(x^\alpha)=o(x/\log x)$ for one fixed $0<\alpha<1$ and concludes $\sum_{n\le x}a_n\Lambda(n)\sim x$.

**Paper 04 scope.** [Remark 1, p. 7](https://hexagonmath.org/pdf/2612.01296v1#page=7) explicitly distinguishes a single fixed ordinary level. The prime-sum conclusion above supplies no semiprime optimum at that level. [Appendix A](https://hexagonmath.org/pdf/2612.01296v1#page=9) reports Lean verification of construction identities only. Hexagon records no human verification of the preprint.
