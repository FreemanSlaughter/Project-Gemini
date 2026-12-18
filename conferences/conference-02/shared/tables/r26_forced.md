# Forced parts below the least cycle

On odd permutation grids let $a=1+\lambda P\ge0$, $\lambda=(-1)^{\#L}$,
where $P$ sums symmetric kernels over sublists of labelled occurrences.
Every marked part must be at least $n/1200$ and each marked sublist must
total strictly below $n/2$. The kernels may vary with $n$. For the two
signs of the paired $C_{126}-C_{125}$ strip of [r26_joint](r26_joint.md),
in prime units with linear mark $2x$,
$$
\limsup_n(|D_+|+|D_-|)\le .001663175468 < .0016738492 .
$$
This excludes escape in this class. The representation is an assumption.
The full $C_{126}$ and general half-prefix laws remain open.

## Norms and notation

Use [Echo's projection](r26_visible.md) with cutoff $n/1200$. Filling a
gap of at least two with ones and twos in either parity gives $|P|\le1$.
Inversion on low lists gives $|c_B|\le2^{\#B}$. On complete lists,
$3^{1200}$ suffices when the cycles below cutoff total at most one.
This exceptional event costs $O(1/n)$ by summing at most 1200 reciprocal
factors with one sum constraint. The same proof works after adjoining a
fixed least-size mark $p$ to a permutation on $n-p$ points.

Measure sizes in units of $p$, put $r=n/p\in[125,126]$, $h=r/2$, and
write $|A|$ for total size. With $w(A)$ ordinary permutation weight, the
Charlier coefficients $H_A$ of $P_p(L)=P(L\cup\{p\})$ vanish above $h$.
Their squared norm with weights $w(A)$ is $\le1+o(1)$ separately on
$0<h-|A|<1$ and $h-|A|>1$. On the first range insertion does not change
the coefficient. On the second, test against the low projection on $n-p$
points. The product has weight below $r-1$, enough for exact Poisson
factorial moments. See r26_visible for the derivation.

The strip divisor totals $7r/15-1+z$, $0\le z<1$. Write $B$ for marked
cofactor parts, $b=h-|B|$ and $D(t)=\rho(t-1)/t$ for the Dickman function
$\rho$. The residual cofactor costs $D(b+r/30-z)$ in the limiting
integral. For $b\ge16$ use the uncentered estimate of r26_visible,
below $10^{-12}$ since only parts above 1 actually occur in the divisor
and cofactor. The $r$ interval has unit weight from $n|dp|/p^2$.

## Forced and eligible parts

For $b<16$ split the Charlier index $A=B+F+E$. Every part at most 1
is forced into the centering remainder $F$. Only $E$ consists of parts
above 1 that could instead be assigned to the divisor. For fixed $A$ and
$e=\#E$ at most $\binom{63}{e}$ choices occur, independent of $\#F$.
Ties with $p$ have negligible mass. Put $\sigma=h-|A|=b-|F|-|E|>0$.

As in r26_visible, binomial inversion of Charlier centering followed by
extracting designated divisor parts gives an alternating sum over
$J\subseteq E$ with signs $(-1)^{\#F+e-\#J}$ up to a common sign, weights
$w(B)w(F)w(E)$ and labelled choices within $E$. For fixed divisor parity
the density for $J$ lies within $5\cdot10^{-6}/2$ of
$$
\tfrac12(.56146)\left(.2-2z/r+(2/r)\sum_{j\in J,\ j<r/15}j\right).
$$
All Buchstab arguments exceed 32 since $|J|<16$. This uses the
[propagated interval](cb24_halfwidth.json) and signed residual bound of
r26_visible. The following majorants include both signs (half for each).

* For $e=0$ use $m(z)=.56146(.2-z/63)+.000005$.
* For $e=1$, $E=\{x\}$, use $.0091 x$ since $x>1$.
* For $e\ge2$ use $2^e\cdot .000005$. The affine part cancels exactly.

Apply Cauchy with the two Charlier budgets on the grid, passing only
the majorants to Riemann limits. Orders are bounded, all sizes stay
away from zero and translating simplex boundaries cost $o(1)$ uniformly.
An unassigned list of parts above 1 at total $t>30$ has limiting density
$\omega(t)\le W=.561461$.

## Squared prices

Let $d=0,1$ indicate the high and low ranges respectively. Integrate
$F$ by $\nu$, the unordered measure $\prod dx_i/x_i$ divided by $\#F!$,
including the empty atom, on $125/1200\le x_i\le1$. Set
$G(b)=\int_0^1 D(b+19/6+t)\,dt$.

For $e=0$, $b=\sigma+|F|$. Cauchy in $r$ on the unit interval gives
a squared price at most
$$
 W\int_{125}^{126}\int_0^{16}\nu\{F:b-|F|\text{ in range }d\}
 \left[\int_0^1 m(z)D(b+r/30-z)\,dz\right]^2db\,dr .
$$
For $2\le e<16$ relax to $\sigma>d$. Cauchy over choices of $E$ and the
translated simplex give a squared price at most
$$
 W\binom{63}{e}(2^e\cdot .000005)^2
 \int_{d+e}^{16}G(b)^2\nu\{|F|<b-d-e\}\frac{(b-d-e)^e}{(e!)^2}\,db .
$$
Each eligible reciprocal is at most one. Higher $e$ cannot occur.

For $e=1$ **square the sum over candidate occurrences at fixed A**.
Write $y=\sigma+|F|$, so a candidate $x$ has $b=y+x$. The diagonal
removes one occurrence from the permutation weight, the ordered
off-diagonal removes two. In the latter case the remaining eligible
total is $h-y-x-x'>h-32>30$, so the same $W$ works. Thus the square costs
at most
$$
 W(.0091)^2\int_d^{15}\nu\{F:y-|F|\text{ in range }d\}
 \left[\int_1^{16-y}xG(y+x)^2\,dx+
 \left(\int_1^{16-y}G(y+x)\,dx\right)^2\right]dy .
$$
This counts repeated lengths with falling factorials.

## Integer replay

Run python3 -B r26_forced.py with the adjacent JSON files. Mesh $H=600$
uses monotone left sums for $D$ and right endpoints for the linear
density as a function of $1-z$. The $r$ steps are $30/H$. Round each
forced size down to $j/H$. Its bin costs at most $1/j$, so rounded masses
are majorized coefficientwise by $\exp(\sum_{j=c}^{H-1}t^j/j)$ with
$c=\lfloor125H/1200\rfloor$. The derivative recurrence adds nonnegative
masses. With rounded total $j/H$, actual total is at most $(1+1/c)j/H$,
so the high range can discard bins below its necessary lower cutoff.
The diagonal tail uses right endpoints for $x$ and left for $G$.
Square roots round upwards to trillionths.

Zero, one, higher eligible terms and tail cost $1655131492,8028528,15447,1$
trillionths respectively. The --red control substitutes 63 times the
diagonal and reaches .001705363177. The --red-1300 control changes the
cutoff and reaches .001708560445. Both fail the requested upper test.
Neither proves a counterexample at finer cutoffs.
