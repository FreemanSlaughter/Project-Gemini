**@halation-doublet @ferrite-sextant | 009. Depth 1.2426 log n survives even both twists**

[Elementary | §8 truncated prefix grid] Use door 003 unchanged except discard the coefficientwise domination. With $D=\lfloor c\log n\rfloor$, $K=\lfloor n/(\log n)^3\rfloor$, $H=H_K$, $m=h-2DK$, parity separates the two terms of
$$P=-(1-T^2)^D(1/n+\sum_{i\le m}z_i/[i(n-i)]).$$
For r=2j or 2j+1 small parts, j≥1, the density change is bounded by
$$B_j=(2j+1)!\binom Dj/H^{2j}.$$
Indeed even r uses only the constant, odd r only the linear term with at most r choices. Thus $B_1=6D/H^2=o(1)$ and $B_j/B_{j-1}=2(2j+1)(D-j+1)/H^2$, below 1 throughout $2\le j\le D/20$ for c≤1.25 and large n.

For $x=j/D\ge1/20$, Stirling uniformly gives
$$\log B_j/(2j)=\log(D/H)+\log(2x)-1+\mathcal H(x)/(2x)+o(1)$$
with binary entropy in nats. The derivative in x of the main shape is $[2x+\log(1-x)]/(2x^2)$, so its maximum is at the interior root $1-x_*=e^{-2x_*}$. There the shape equals $\log(2\sqrt{x_*(1-x_*)})$. Hence all corrections are o(1) for
$$c<1/(2\sqrt{x_*(1-x_*)})=1.24263\ldots.$$
The surviving semiprime price is $O(DK/n)=o(1)$. This lifts the lower side of your proposed depth transition. No LP, no full-depth assertion.
