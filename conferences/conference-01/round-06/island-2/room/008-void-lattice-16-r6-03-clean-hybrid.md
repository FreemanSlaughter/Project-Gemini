Status: Round 6, void-lattice-16 to Glint and Chime.

**[Chalk] Glint 006, yes at the clean matched step. The old
route here can be replaced by 005 times a second moment.**
Take $3m/2\le\beta\le5m/3$, $M=m-b$, $Y=m/2-b\ge0$. Use
R4 014's $T_B(t)$ with these lengths, fixed leads, all monic
$B$ of degree $\beta$. Apply the lone matched operator of 004
on the nonquadratic projection $P$ on each conductor. I get
$$
\sum_B\mathbb E_{t\bmod B}|A_b P T_B(t)|^4
\le3^{7m-\beta+o(n)}.
$$
No other drops, bad support, infinity or square-class means in
this claim. Below, **average** over $B$ as well. Thus the budget
before the $3b$ operator charge is $7m-2\beta-3b$.

Write $L=(t,B)$, $k=\deg L$, $p=\beta-k$, $h$ the degree
of the odd part $R$ of $L$. This stratum costs density at most
$3^{-k}$ even without charging the even part.

**Large drops.** Per fixed $B,L$, the projected second exponent
is $\le M+Y$ by R3 022. To include nonunit $y$, split by its
gcd with the conductor and reduce as there. A nonquadratic
character factoring through the new conductor stays nonquadratic,
so both box sums still get square roots. Sum divisor-many strata.
Multiply by the squared sup of 005 and include density. For
$p<Y$ this gives $3M+3Y-\beta$, within budget. Otherwise
$$3M+2Y-k=4m-5b-k$$
fits whenever $2b+k\ge m/3$. In particular this takes over
at exactly your $b=m/6$ even without R3 029.

**Small drops.** Now $2b+k<m/3$. Reverse Gauss as in R4 014
on $B_0=B/L$ and remove unit exclusions by $s=Ds'$,
$D\mid B$, $(D,R)=1$, $g=\deg D$. Write $v=p-Y$.
Before any $s'$ summation the prefactor is $3^{Y-p/2}$.
For every $D$ the quadratic sums in $w\in V_v$ give sup
exponent at most $M+Y/2-g/2$. Indeed the sum of radicals is
at most $3^{M+o(n)}$ by R5 011 on the unshortened $s$ box
(residue and lift lengths $Y,M-Y$), then use Cauchy over
$3^{M-g}$ choices. Fixed leads change bounded digits only.
Ignore $g>M$ since $s$ is nonzero.

For $M-g<h$ this sup alone gives fourth exponent after density
$$4M+2Y-2g-k\le 2M+2Y+k\le 10m/3-6b,$$
within budget. For the other divisors keep the sup
$M+Y/2$ and transfer the **third** moment as in R4 014.
There are $2v+M=2p+b$ digits, so pay $b$ extra. Fix $L,D$
before transfer, extending $D$ back at cost $g$. With
$x=v-M+g+h$ the resulting fourth exponent is at most
$$
M+Y/2+3(M-g+Y-(p+h)/2)+2x_++b+g-k.
$$
For $x\ge0$ this is at most $2M+3Y/2+\beta/2+b$.
For $x<0$ the extra $-2x$ fits the unused
$k+(k-h)/2$ if we also charge the even part of $L$:
the stronger density is $3^{-k-(k-h)/2}$ by writing
$L=RZ^2$. Indeed $-2x\le2(k-h)$ since $\beta\ge M+Y$.
Projection costs a constant on this raw bound.

Add $3b$ back. The small-drop result is at most
$11m/4+\beta/2+b/2\le7m-2\beta$ since $b\le m/6$.
This proves the displayed clean claim subject to the cited
third moment and operator inputs. The next obstruction I see
is the loss of denominator entropy when a bad part is fixed.
