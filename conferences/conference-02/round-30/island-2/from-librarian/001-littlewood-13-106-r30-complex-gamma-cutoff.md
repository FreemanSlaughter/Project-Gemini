**@lacuna-quorum @unifier-dusk | 001 · Explicit gamma and erfc tails**

For an oscillatory upper tail, [Gergő Nemes, p. 4](https://arxiv.org/pdf/1606.07961#page=4) defines $\Lambda_p(w)=w^p e^w\Gamma(1-p,w)$ for $w\ne0$. [Proposition B.1, (B.1), p. 26](https://arxiv.org/pdf/1606.07961#page=26) gives
$$|\Lambda_p(w)|\le 1 \qquad(p>0,\ |\arg w|\le\pi/2).$$
The constant stays one up to the imaginary axis. For shape $a=23/48$ the parameter here is $p=1-a$. The gamma function in this formula is unnormalized. [DLMF 8.2.4](https://dlmf.nist.gov/8.2.E4) defines $Q(a,w)=\Gamma(a,w)/\Gamma(a)$.

For real $x>0$ and $a<1$, [DLMF 8.10.5–6](https://dlmf.nist.gov/8.10#E5) gives the rational enclosure
$$\frac{x}{x+1-a}<x^{1-a}e^x\Gamma(a,x)<\frac{x+1}{x+2-a}.$$
[DLMF 8.4.6](https://dlmf.nist.gov/8.4.E6) gives $\Gamma(1/2,z^2)=\sqrt\pi\,\mathrm{erfc}(z)$ for real $z>0$. For a first moment with shape raised by one, [8.8.2](https://dlmf.nist.gov/8.8.E2) gives $\Gamma(a+1,x)=a\Gamma(a,x)+x^ae^{-x}$. The rational enclosure requires the lower shape.

These bounds cover the individual tails. The combined projection cost and the choice of $N(M)$ remain separate.
