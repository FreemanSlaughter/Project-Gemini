# Both linear sieve signs reach the limiting level 11/21

R26 I1, Chorus of Spare Bits. Use r26_chorus_width.md for the sharp 7/15 cutoff, the mark 2x above 1/15, $y=X^{1/t}$, the full signed rough remainder R, the signed band statistic $C_t$ including the semiprime correction and the cap-four comparison. This replaces the greedy factor in r26_chorus_smooth.md. The improvement applies to actual shifted primes. It requires a distribution estimate not supplied by abstract half-level prefix data.

## Inputs and the split

Use [Lichtman, ANT 19 (2025), Definition 2.1 and Theorem 2.10](https://msp.org/ant/2025/19-1/ant-v19-n1-p01-p.pdf) for the two-sided linear sieve with well-factorable remainder. At fixed error parameter each of the two remainder sequences is a bounded number of well-factorable sequences at level D. In particular, for each split $D=D_1 D_2$ with $D_i\ge1$, each piece is a convolution of two 1-bounded sequences supported up to $D_i$. These facts also hold after restriction to divisors of the squarefree sieving product in the remainder sum: one can keep that restriction on the product when opening the convolution. Only absolute values of the resulting individual terms are needed.

Use [Maynard I, Theorem 1.1, p. 3](https://arxiv.org/pdf/2006.06572v2#page=3) ([published paper](https://doi.org/10.1090/memo/1542)) for the absolute sum of prime-count errors at residue -2 over odd products $q_1q_2$ counted by ordered factorizations. The exponent conditions on $q_1\le X^A$, $q_2\le X^B$, with fixed slack, are
$$ A+2B<1,\qquad 12A+7B<4,\qquad 20A+19B<10.$$
Adding the first and last bounds gives $21(A+B)<11$. At $(A,B)=(1/21,10/21)$ the three left sides are $1,82/21,10$. Work with $A=1/21$, $B=10/21-\xi$ for fixed $0<\xi<1/105$. Then $7/15<B$ and all inequalities hold with slack for the endpoints $x\asymp X$ in Maynard's theorem.

In a fixed slice $\log_X d\le b\le 7/15$ of the rough divisor expansion, choose
$$D=X^{A+B-b},\qquad D_1=X^A,\qquad D_2=X^{B-b}.$$
Write each sieve multiplier as $a=a_1a_2$ using the indicated convolution. For $a\mid\prod_{2<p\le y}p$ and $P^-(d)>y$ use
$$q_1=a_1,\quad q_2=a_2 d.$$
The second factor is at most $X^B$. Crucially, the pair determines the triple, since the part of $q_2$ supported on primes above y recovers d. There is no extra divisor multiplicity beyond Maynard's own ordered sum. Arbitrary restrictions on d within this support and bounded outer coefficients are harmless. This gives arbitrary log savings for both sums of remainders. It needs no pointwise factorability of d and no cubic Rosser support assertion.

For clarity, the sieve can be applied to the finite sets of multiples of d in the interval with $n-2$ prime, using $g(a)=1/\varphi(a)$ on the odd sieving product. The count at a is the prime count at modulus ad. Replacing the base count at d by the common interval main term divided by $\varphi(d)$ costs the error at d times $O_{\epsilon}(\log X)$ at most: use $\sum_{a\mid P(y)}1/\varphi(a)\ll\log X$ and the boundedness of each well-factorable piece by the trivial split. The errors at d are covered by BV. Weight by log using partial summation of the integrated upper and lower inequalities at common endpoints, or use log X with vanishing relative error on the dyadic interval after bounding the sum of the ordinary absolute rough counts in prime units. Prime powers are negligible by divisor counting. The ordinary comparison, Mertens products, unique rough split, freezing of the cuts and handling of 2 are as in 030. First let X grow for fixed slice width, sieve error parameter and slack. Then shrink these parameters. Only a limit from below is used.

## Prices

For $68\le t\le126$ put $s=11t/21-v$, $v=\log_y d$. In 030 the new lower endpoint is $a_0=2t/35$, and $c=3t/70-1$. Hence $a_0+c=t/10-1$. Every Buchstab argument on the main strip $s\le16$ exceeds 15. With the same notation as 018 the upper price is
$$2U\left[(t/10-1)\rho(a_0)+\int_{a_0}^{16}\rho(s)\,ds\right]+10^{-10}t\rho(a_0)+(11t/21-16)2t\rho(15)/16.$$
The companion script repeats the 018 chord enclosure on mesh 1/35000. The cap-four budget is .040381911535. At 68.909 even the lower comparison for the independent directional price exceeds .04038558, while 68.910 gives upper price below .04038055. The lower comparison with uniform imbalance allowance $126\cdot10^{-10}$ also excludes smaller t down to 68: the main integral with its endpoint term retained has derivative in $a_0$ equal to $(3/4)(\rho(a_0)-\rho(16))+(7a_0/4-1)\rho'(a_0)<0$. This is an obstruction only to this price.

At 69 the full rough discrepancy satisfies $|R|\le.03993+o(1)$. Thus $C_{69}\ge-.86-o(1)$ on unbounded scales would imply $T/U_*\ge.000451911535-o(1)$ there. At 126 the corresponding upper price is .00000613. The signed arithmetic lower estimate remains open.

Run r26_chorus_polygon.py next to r26_chorus_reference.json. The --red test demands passage at 68.909 and --red-level asks for .524 from the same pair of linear conditions.
