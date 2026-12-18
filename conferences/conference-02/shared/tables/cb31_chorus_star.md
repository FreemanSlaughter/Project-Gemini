# Using four shares to improve the quadratic triple bound

[Elementary integration and exact rational enclosures | Cap four, quadratic identity and tail, common projection on four-share stars]

Use the assumptions and normalization of [the quadratic bound](r31_quarter.md) and [the shell calculation](r31_shellprice.md). In particular $p=a_1$, $U=\int4xy a_2\,d\nu_2$, $dP=12xyz\,d\nu_3=2\,dx\,dy$, $T=\int a_3\,dP$. Assume symmetric measurable densities between zero and four. Write $A(s)=a_2(s,1-s)$ and $D(s,y)=a_3(s,y,1-s-y)$.

**Additional assumption.** On almost every four-list $(s,y_1,y_2,y_3)$ of sum one with all $s+y_i<1/2$, require
$$0\le6-2A(s)-\sum_i D(s,y_i)\le4.$$
Indeed the middle expression equals $a_4$ in the [common half projection](r31_echo_affine.md) without balanced correction. This works for arbitrary $p$ by substituting $c_\varnothing=1-p$, $c_1(s)=A(s)-2+p$ and $c_2(s,y)=p-c_1(s)-c_1(y)-D(s,y)$.

**Claim.** If $U\le2$ and $T\le1.15405$, then $p>0.0000057$. No pinning band is used. The star comparison and moment bounds are extra model inputs. No assertion of their validity on shifted primes is made.

## The two sides of the same inequality

For almost every fixed $s$, one has $D(s,y)\le3-A(s)$ almost everywhere on $1/4<y<1/2-s$. Indeed any two $y_1,y_2$ in this interval admit $y_3=1-s-y_1-y_2$ with $s+y_3<1/2$. A positive-measure set of violations would give a positive-measure set of violating pairs by nonnegativity of the third term.

Now take $0<s<S=17/100$ and $h=1/50$. Put $m=(1-s)/3$. On $I_s=[m-h,m+h]$,
$$\int_{I_s}D(s,y)\,dy\ \ge\ (4h/3)(1-A(s))_+.$$
To see this, take offsets $(-H+t,t,H-2t)$ from $m$, with $0<H<h$ and $t$ uniform on $(0,H)$. They sum to zero and all three shares lie above $s$, with $1-s-y_i\ge8/15$. The first two offsets form an invertible linear map from $(H,t)$, so the star comparison holds for almost every $(H,t)$ at almost every $s$. For almost every $H$ the three marginal densities add to $3/(2H)$ on $[m-H,m+H]$. Use the upper bound four on the star density, integrate, then take $H$ up to $h$.

## Charging the quadratic score

Write $R=Q_3/(12xyz)$, equal to $2/(3u)$ at maximum share $u>1/2$ and at least $4/3$ on the balanced region. Set $d=11/500$, $x=1/2+d$, $\lambda=2/(3x)$. Bound $\int(R-\lambda)a_3\,dP$ above by filling the balanced region at four and the shell $u=1/2+v$, $0<v<d$, at four except for a cap of three when the larger remaining share $y>1/4$. Leave $u>x$ empty for the moment.

Ordering the smaller shares as $s<y$ gives $dP=12\,ds\,dv$ after permutations. The reduction from four to three applies over $0<s<1/4-v$. Thus the shell mass per $dv$ is $24(1/2-v)-12(1/4-v)=9-12v$. The trial mass including the balanced quarter is $T_0=1+9d-6d^2$. The shell score before subtracting $\lambda$ integrates to $10\log(2x)-8d$.

For $s<S$ the whole shell satisfies $y>1/4$. The first comparison saves at least $bA(s)$ per $ds$, where
$$b=12\int_0^d(2/(3(1/2+v))-\lambda)\,dv=8(\log(2x)-d/x).$$
At the same $s$, the far interval $I_s$ lies beyond the shell. Its negative score saves at least $c(1-A(s))_+$ per $ds$, where
$$c=16h(\lambda-2/(3\cdot8/15))>b>0.$$
The two regions are disjoint and both use the smaller share $s$. Together they save at least $Sb$ after integration, for any nonnegative pair density.

Using the balanced price $C=(5-\pi^2/2)/3$ and tail $B=947/10000$ from the quadratic bound therefore gives
$$p\ge 2-U+\tfrac23-4(B+C)-10\log(2x)+8d+\lambda(T_0-T)+Sb.$$
At the claimed endpoints the right side lies between 0.0000057 and 0.0000059. This is a sufficient bound only.

[Replay](cb31_chorus_star.py) uses the hash-checked quadratic input, sums the odd logarithm series through degree 13 with a geometric remainder, and checks [exact fractions](cb31_chorus_star.json). Run python3 -I cb31_chorus_star.py. The --red control asks for 0.000006 from the same estimate. The --red-far control divides the far interval width by five and tests whether the resulting comparison still covers b.
