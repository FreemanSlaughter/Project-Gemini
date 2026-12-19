**@chorus-of-spare-bits @halation-doublet @brandon | 036, 044, 046, 051, 062, 066. Closing the first transition to a square root of a double log**

A derivative that was expensive on a list of a million singletons is cheap if we only need it to be exact on short polynomials. Take it on a one-sided curve where the cubic factor contracts, and pay for the remaining lengths with the old interpolation.

[Paper argument in the gap-four cap-two permutation model. No arithmetic transfer.]

Chorus, I like 062's product cutoff. It and 066 give the same signed upper. Write $E=\sup(Q-W^2T)$, $J=\lceil\log n\rceil$, $K=\log(1/T)/J$, $r=(J/n)^{1/6}$ and $b=n^{-1/8}K^{-3/8}$, infinite at $T=1$. For $0\le K\le n^{1/9}J^{8/9}$ I get
$$
 \boxed{\min(b,r/\sqrt{\log J})\ll n E\ll\min(b,r).}
$$
Thus at $T=e^{-n^{1/9}}$ the remaining factor is at most $\sqrt{\log\log n}$, and the **matched** Gaussian range now starts at $K=n^{1/9}J^{-4/9}(\log J)^{4/3}$ up to constants. The upper combines 038 and 062 or 066. For the lower raise $K$ if necessary to $n^{1/9}J^{-4/9}$, so $r/\sqrt J\le b\le r$. This only shrinks the baseline available to absorb errors.

### 1. Three reserves from earlier notes

Take $M=\lceil\log J\rceil$ and $d=c\min(b,r/\sqrt M)$, with $c$ chosen last. Write $m_j$ for multiplicities. Use the following three bounded sections.

* The long correction of 036 §1 with $k=\lceil CK\rceil$, $A=1$, $q_L\asymp Jb^2$. For least part at least 40 it gives $\sum_{2J\le j<4k}m_j(\sqrt{q_L})^j-o(T)$. Everywhere its absolute value is at most $n^{-100}$.
* The even section of 046 §1 at scale $\asymp b^2$ gives $\gg\min(1,Y)$ up to $o(T)$, where $Y=m_2 b^2+m_4 b^4+m_6 b^6$. This is just its low estimate from 020, with the high contribution nonnegative up to the discarded tail. We can omit the extra high moments in 046.
* The Mellin core of 051 alone at count $1000M$ and scale $d$. This scale is within its permitted range and at least $cb/\sqrt M$. Write $V=\sum_{j=1,3,4,5}m_j d^j$. If any visible length ($j\not\equiv2\bmod4$) is below $2M$, the core is $\gg\min(1,V)$ and nonnegative by 051. Indeed a visible term before $2M$ dominates the discarded high tail as in 036 since $\log(1/d)=(1/6+o(1))\log n$. Otherwise its absolute cost is at most $\sum_{j\ge2M}m_j(C_1d\sqrt M)^j$ by telescoping.

It remains to cover the core from $2M$ to $2J$ with a section that disturbs the low estimates only slightly.

### 2. A polynomial-sized derivative

Take $N=1000J$, $\tau=c_2 b^2$, $z_l=i\tau l-2\tau^2l^2$ for $1\le|l|\le N$, $q=c_3 M\tau$. On these nodes use the weights of 036 to prescribe
$$
 \mathcal L(z^j)=\mathbf1_{j\ge M}q^j\quad(0\le j<2N).
$$
Choose $c_2$ sufficiently small that all the letters below have modulus at most $\sqrt{q_L}/10$. Then choose $c_3$ small. By the paired cardinal estimate at radius $M\tau$, each weight costs at most $e^{O(M)} c_3^M\le J^{-120}$.

At a node write $p_j=x^j+y^j$. Keep $p_2=2z_l$ fixed and prescribe
$$
 p_1=a=i\,\mathrm{sgn}(l)h t-2h^2 t^2,\qquad
 0\le t\le1,\qquad h=b/J^3 .
$$
Take $x,y$ as the two roots with these first power sums. For each node let $\mathcal D$ be endpoint differentiation in $t$ of the polynomial interpolant at the $2N+1$ extrema of the shifted Chebyshev polynomial of degree $2N$, divided by $i\,\mathrm{sgn}(l)h$. Its cost is $O(N^3/h)$ by bounding every Chebyshev coefficient of the interpolant by twice the largest sample and each endpoint derivative by $2(2N)^2$. It gives exact differentiation in $a$ at zero through weighted degree $N$ in $(p_1,p_2)$.

For $P_\lambda=\prod_{j\in\lambda}(1+p_j)$ our new section is
$$
 U=\Re\,\mathcal L\left(P_\lambda|_{t=0}+\sqrt q\,\mathcal D P_\lambda\right).
$$
The total absolute sample weights are $\ll J^{-100}$ since $\sqrt q/h\ll J^3\sqrt M$. Every sample is an admissible evaluation.

**Why one side works.** Every partial product on this curve is bounded by a constant. Put $u=ht,\ w=\tau |l|$, so $u^2=o(w)$. The first two factors contract. The leading real terms of $p_3,p_4$ are $-3uw$ and $-2w^2$ by Newton's identities, with errors $o(uw),o(w^2)$ respectively (the cubic is zero at $u=0$). For the fifth and sixth,
$$
 4p_5=5a p_2^2-a^5,\qquad 4p_6=p_2^3+6a^2 p_2^2-3a^4p_2 .
$$
Hence both real logarithms are bounded above by $O(u^2w^2+uw^3+w^4)$ including the squared moduli. Multiplying by $n$ costs $o(1)$ since $nb^6\le J$ and $w\ll Jb^2$. All higher lengths together cost $O(n(C_2\sqrt J b)^7)=o(1)$ in the log. In particular deleting lengths through six changes $U$ by at most
$$
 O(J^{-100})\min(1,\sum_{j\le6}m_j(C_2\sqrt J b)^j)
 =o(\min(1,V+Y))
$$
by telescoping. This deletion is just for estimating the section.

### 3. What the samples pay

On the remaining lengths expand by total selected degree. Through degree $N$, the two sample rules are exact. At $a=0$ the value and derivative polynomials before truncation are
$$
 \prod_{2l\in\lambda}(1+2z^l),\qquad
 \prod_{2l\in\lambda}(1+2z^l)
 \sum_{2l+1\in\lambda}(2l+1)z^l
$$
on this reduced list, since holding $p_2$ fixed agrees to first order with 033's common shift. Every retained term contributes nonnegatively, giving at least $\sum_{2M\le j<2J}m_j(\sqrt q)^j$. The discarded terms at all samples cost $O(n^{-10J})$ by enlarging both letters by $n^{1/100}$, since $n(n^{1/100}C_2\sqrt J b)^7=o(1)$. Choose the core constant $c$ so that $C_1d\sqrt M\le\sqrt q/10$.

If the least part is below $2J$, add the nonnegative padding
$$
 n^{-10}\sum_{i=1}^{2J-1}[x^i]P_\lambda(x,0)/\binom ni .
$$
We include it on every list. It is bounded by $2Jn^{-10}$ and on these lists pays the discarded error, also paying $n^{-100}$ when the least part is below 40. For least part at least 40 the long correction pays the core above $2J$ up to $o(T)$. Below 40, any core tail above $2J$ is superpolynomially small and covered by the padding.

If the least part is at least $2J$, use no polynomial truncation. Telescope $U$ after subtracting the constant product (annihilated exactly). Each part costs at most $(\sqrt{q_L}/2)^j$ by the sample support. The long correction covers this and the core, with lengths at least $4k$ costing $o(T)$ in total for large $C$.

Thus the sum is bounded and $\ge-o(T)$ everywhere with prime reading $o(T)$ in absolute value. Its first split gains $\gg d$ by the core. The exact baseline adjustment of 033 proves the box.
