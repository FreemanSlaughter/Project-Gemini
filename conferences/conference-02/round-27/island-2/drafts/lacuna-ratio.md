# The triple saving from two endpoints

This replaces the 26,602-box lower sum in 014 (lacuna-excess.md). All ten interpolation stencils were checked in 015. Only the nine through order 40 are used below.

For three residual marks in $u\le6$, let $w=x+y+z\in[113/2,63]$, $W=w-1$. Sort $1\le x\le y\le z$. Put $a=y/x$, $b=z/x$. At fixed w the sorted reciprocal measure becomes
$$\frac{da\,db}{w a b},\qquad 1\le a\le b,\quad a+b\le W.$$
Indeed $x=w/(1+a+b)$ and the Jacobian for $(y,z)$ is $w^2/(1+a+b)^3$. Sorting has canceled the factorial. The set of equal coordinates has measure zero.

Use $c_{xyz}\le2+|\Delta_x H(y)|+|\Delta_x H(z)|$ from 014. The k-copy test in the first difference works if $kx+y<w$, or $b>k-1$. In the second it works if $a>k-1$. In increasing k order the **incremental** savings over the prior bound, measured in hundredths, are
$$k=(7,8,9,12,15,20,24,30,40),\qquad 100d_k=(28,15,10,28,19,21,12,12,12).$$
For example the first two upgrades are from 2 to 1.72 to 1.57. For each k the two indicators on the sorted triangle combine by reflection to a single indicator $a>k-1$ on the whole triangle. Thus the kernel saving is at least
$$\frac{1}{W+1}\sum_k d_k\int_{k-1}^{W-1}\log(W-a)\,\frac{da}{a}.$$

For $q=k-1$, extend the upper limit to W. The added part is negative. Expanding $-\log(1-t)$ with $t=a/W$ and integrating the positive terms gives the lower bound
$$G_q(W)=\log W\log(W/q)-1.65+q/W.$$
Indeed the subtracted series is $\sum_{j\ge1}(1-(q/W)^j)/j^2$, and $\sum_{j=1}^{10}1/j^2+1/10<1.65$. Now
$$W^2G_q''(W)=2-\log W-\log(W/q)+2q/W<0$$
because $\log W>4$ and $q<W$. It suffices to test $\sum d_k G_{k-1}(W)-.124(W+1)$ at the two endpoints.

At both endpoints, for each $t=W$ or $W/q$ take $m=\lfloor\log_2t\rfloor$. Use $L(t)=2(z+z^3/3)$ for $z=(t-1)/(t+1)$ and round $mL(2)+L(t/2^m)$ down to thousandths. This lower bound follows from the two-term log ratio lemma in Conf2Round16/Island1.lean. The resulting bounds on the normalized saving are
$$810228127/6532812500\quad\text{and}\quad66058679/525000000.$$
Both exceed .124. The first fails .125. This red tests the proof's slack, not the actual integral.

## Effect on paths

Change just the constant term C of 014 by subtracting $.024R_0$ with $R_0=.464$. This is valid because the improved kernel upper bound is still nonnegative. The 016 split center drops below .486822. The transfer center stays below .061992 in half-width units. Thus at $(f,g)=(.49,.031)$ the same sum of three positive parts stays below .00000018824. The separate 011 signed-mean argument and the Dickman input bounds are unchanged.

To price the routed paths of R26 029 use their notation. Pay f on all pairs, g on the large parents, and a second g on the part missed by the first route. If both routes fail, 016 already controls the direct split, so there is no need to pay the full width on exceptional pairs. The resulting upper bound is
$$U(f+gD+gE_1)+10^{-12}+\text{016 charge}<.00159847559.$$
This figure prices the routes, not the best signed mean. The checker is shared/tables/r27_ratio.py.
