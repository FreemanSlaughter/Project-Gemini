# Reflecting the star and flattening the balanced triangle

[Elementary integration and rational endpoints | Symmetric cap-four simplex densities, quadratic identity and tail, four-share star inequality, optional balanced-triple identity]

Use [the star notation and assumptions](cb31_chorus_star.md), including the [quadratic comparison](r31_quarter.md). Write $p=a_1$, $A(s)=a_2(s,1-s)$, $D(s,y)=a_3(s,y,1-s-y)$, $U=4\int_0^{1/2}A(s)\,ds$, and $T=\int a_3\,dP$ with $dP=2\,ds\,dy$. In both statements assume $U\le2$.

* The star assumptions alone beyond the quadratic setup give $p>0.0000004$ at $T\le1.154075$.
* Adding $a_3(x,y,z)=6-2p-A(x)-A(y)-A(z)$ on balanced triples gives $p>0.0000008$ at $T\le1.154909$. This extra identity follows in the common half projection without balanced corrections by expanding the empty and singleton terms.

These are sufficient conditions in the model. The moment and projection inputs remain open for shifted primes.

## Two sides of a quarter

On the giant shell write the largest share as $1/2+v$ and the others as $s<y=1/2-s-v$. The ordered measure including permutations is $12\,ds\,dv$. Set $w=1/4-s$, so $0<v<2w$, and write $f(v)=D(s,1/2-s-v)$. The lower bound on star density and nonnegativity of the third triple give
$$f(v)+f(v')\le 6-2A(s)\quad(v+v'<2w)$$
almost everywhere. Indeed the corresponding two shares sum to more than half, so the remaining fourth share is positive and forms a low pair with s.

For almost every s, $f(v)\le3-A(s)$ almost everywhere on $(0,w)$ by the positive-measure square argument of the star proof. Also $f(v)+f(2w-v)\le6-2A(s)$ almost everywhere on that interval. To justify the boundary, translate the reflected coordinate to $2w-v-\eta$ for $0<\eta<w$. The change from $(v,\eta)$ to the two arguments has full rank. For almost every v average over positive $\eta$ down to zero and use one-sided Lebesgue differentiation at $2w-v$. This assigns no values on a null diagonal.

For any bounded nonnegative decreasing weight $K$, pair $v<w$ with $2w-v$. The higher weight multiplies the pointwise bounded term, hence
$$\int_0^{2w} K(v)f(v)\,dv\le(3-A(s))\int_0^{2w}K(v)\,dv.$$
Take $x=1/2+d$, $\lambda=2/(3x)$ and $K(v)=(2/(3(1/2+v))-\lambda)_+$. Pricing the whole shell at three gives mass per unit v of $9-18v$, integrated score $12\log(2x)-12d$, and trial mass including the balanced quarter $T_0=1+9d-9d^2$. Every $s<1/4-d$ saves a further $b A(s)$ per unit s, with
$$b=12\int_0^d K(v)\,dv=8(\log(2x)-d/x).$$

With $B=0.0947$ and $C=(5-\pi^2/2)/3$, the shell estimate becomes
$$p\ge2-U+2/3-4(B+C)-12\log(2x)+12d+\lambda(T_0-T)+\text{saving}.$$
For the first result take $d=11/500$. The [far-interval bound](cb31_chorus_star.md) still gives $c(1-A(s))_+$ per unit s on $(0,17/100)$ with $c>b$. It uses only $v>d$, disjoint from the reflection estimate's positive weights. Thus the saving is at least $17b/100$.

## An exactly uniform marginal

For the second result use $d=143/5000$ and $h=1/6$. On the balanced region define
$$\psi=\max_i |u_i|\,\mathbf1_{\max_i|u_i|\le1},\qquad u_i=(x_i-1/3)/h.$$
Here $\sum u_i=0$. At fixed $u_1=t\in[0,1]$, integration in $u_2$ from $-1$ to $1-t$ gives $t^2+2\int_t^1 r\,dr=1$ by splitting at $-t,0$. Use symmetry at negative t. Thus $\psi\,dP$ has marginal $2h\,ds$ on $[h,1/2]$ and total mass $4h^2$.

On balanced triples $Q_3/(12xyz)\ge4/3$ and $4/3-\lambda>b$. Relative to filling at four, the extra identity therefore saves at least
$$b\int\psi(4-a_3)\,dP
=b\left(\int_h^{1/2} A(s)\,ds-2/9+2p/9\right).$$
The shell covers $s<h$ since $h<1/4-d$. Together the savings exceed or equal $b(U/4-2/9)$. The coefficient of U in the resulting bound is negative. Taking $U=2$ thus yields the advertised floor with saving $5b/18$. This argument does not require the far interval.

[Exact replay](cb31_echo_reflect.py) and [fractions](cb31_echo_reflect.json) use the quarter certificate and the odd log series through degree 15 with geometric remainder. The two floors lie in $(413,414)$ and $(847,848)$ billionths respectively. The controls withdraw reflection in the first row or the balanced saving in the second. Both upper bounds become negative. The integral arguments are on paper.
