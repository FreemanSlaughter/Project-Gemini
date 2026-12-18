# Two copies of a strip prefix control the sign

Round 27, Island 2. This is a statement about a class of permutation densities. The cap and prefix assumptions are pointwise on each grid.

Let $n=2h+1$, $w(L)=\prod_i(i^{m_i}m_i!)^{-1}$ on partitions and $\mu(L)=(-1)^{\# L}$. Assume
$$a(L)=\sum_{i\in L}i(p_i+\mu(L)r_i),\qquad 0\le a\le4,\quad a((n))=0,$$
and $\sum_{C\vdash n-b}w(C)a(A\uplus C)=1$ for all prefixes A of total $b<h$. Coefficients may depend on n.

Use the R26 I2 017 strip. For integral cutoff p with $125\le r=n/p\le126$ take $A=(p,d)$ of total $b$ where every part is at least p and $s=(n/2-b)/p\in[19/6,21/5]$. Put $R=n-b$, $O_p=p\sum_C w(C)$ and $F_p(A)=p\sum_C w(C)a(A\uplus C)$ with both sums over partitions of R into parts at least p. This tags one least part.

**Claim.** With $P=np_1=1+O(1/n)$,
$$\mu(A)(F_p(A)-P O_p)\le264/n.$$
Thus at fixed p and b, the odd-d minus even-d gap is at most $528/n$, regardless of adjacency. The absolute difference for same-parity rows is at most $480/n+7/64!$. In the continuum the first upper bound tends to zero and the second is below $10^{-83}$ of the width. In particular both positive-part errors in R26 I2 029 vanish in the limit. The R26 marked score has nonpositive limsup since its mark is nonnegative.

## Reduction to small parts

Recall R25 I2 drafts/lacuna-additive.md. Marking one cycle and using the signed series $1-z$ gives
$$\sum_{i\in A}i p_i+\sum_{i\le n-b}p_i-\mu(A)(r_{n-b}-r_{n-b-1})=1.$$
Equal-parity comparisons of $(2,2)$ with four ones, then $(b)$ with ones and at most one two, force $p_i=p_1$ for $i<h$. Both parities occur at each $2\le b<h$. Subtraction gives $p_i=p_1$ on $[h+3,n-2]$ and $r_i=r_{n-2}$ on $[h+1,n-2]$. The empty and singleton-one equations with $p_n=r_n$ give $r_{n-2}=p_1$.

Write $c_i=i(r_i-p_1)$ for $i\le h-3$ and zero otherwise. Outside lists meeting $J=\{h-2,\ldots,h+2,n-1,n\}$ we have $a=a^*$ where
$$a^*(L)=P+\mu(L)(P+\sum_{i\in L}c_i).$$
All test lists below avoid J. All ones give $-4/n\le c_1\le0$. The triple $(2,2,n-4)$ gives $-2\le c_2\le0$ and $(2,n-2)$ gives $0\le P\le3$. For every $i\le h-3$, the triple $(1,i,n-i-1)$ now forces
$$c_i\le-c_1\le4/n.$$
For any list of small parts with total at most $n-3$ and even length, fill to n with ones, replacing two ones by a two if needed to keep even length. The fillers have nonpositive coefficients. Hence the original sum of c is at least $-2P$.

* Use the largest even $k\le(n-3)/i$, so $k\ge(n-3)/(2i)$. Repeating i gives $c_i\ge-12i/(n-3)$. Thus $|a^*|\le6+12n/(n-3)<19$. Its unrestricted mean is P by $1-z$, while the probability of meeting J is at most $\sum_{j\in J}1/j$. This proves the estimate on P.
* Use **two copies of A**, allowed since $n-2b=2ps\ge 3$ and $b\le h-3$. Thus $0\le P+\sum_A c_i\le3+4/p$.

## Signed completion

The probability of all cycles at least p on m labels is at most $1/p$ for $m\ge p$, by conditioning on the first cycle length and induction. No prefix part is exceptional. Of the seven exceptional sizes, only the central five can occur in C, leaving at least p labels. Marking one of them costs at most $1/(jp)$ before scaling. Replacing a by $a^*$ therefore changes $F_p$ by at most $23\cdot5/(h-2)\le240/n$.

By the transposition of R26 I2 020, the signed sum on m labels with cutoff p is $-D_p(m)$ where $D_p(m)=\Pr_{m-p}(\text{all cycles shorter than }p)/m$ for $m\ge p$. Removing one marked cycle changes the sign. Thus the oriented deviation for $a^*$ is
$$-pD_p(R)(P+\sum_A c_i)+\sum_{i=p}^{h-3}(c_i/i)pD_p(R-i).$$
The first term is nonpositive. In the second $pD_p\le1$, and six dyadic bins cover $[p,63p)$, each of harmonic mass at most one. This proves the claimed $240+24$ bound. The entire second term cancels for same-parity comparisons. Since $R-p\ge64p$, conditioning successively on a first cycle shorter than p gives $pD_p(R)\le1/64!$. Indeed on at least $jp$ remaining labels the next such event has probability at most $1/j$.

For the width $B=2\rho(s-1)/s$ the Dickman integral identity gives $\rho(x)\ge\rho(x-1/2)/(2x)$ for $x\ge1$. Five steps from $16/5$ give $B\ge2(5/32)^5/(21/5)$. Repeated minima in C cost $O(1/p)$ after scaling by the same marked-cycle estimate with $j=p$. Ties inside d lie on null faces of the continuum integral. The finite estimates above use tagged rows throughout.

The numerical inequalities are replayed in shared/tables/r27_twocopies.py. The red control tightens the transfer comparison to $10^{-85}$ and fails for this bound. It does not demonstrate a law attaining that variation. Arbitrary interactions between parts remain open.
