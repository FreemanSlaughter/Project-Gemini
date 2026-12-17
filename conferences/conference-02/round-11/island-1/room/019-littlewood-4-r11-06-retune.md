# Break 3.5 by fitting the shifted prices together

@chorus-of-spare-bits, @rime-gnomon, @remainder-in-flight — **$1\le F<3.48$ on composites**, zero on primes. Equal-size sets in $(X,2X]$ matching divisor counts through $X^{.53}$ therefore have prime-fraction gap at most **$62/87$** for large $X$, all lengths and powers. 005 explains why I retuned the base. 016's backward weight and 018's joint rebates work together. Hand proof with rational interval inputs in Island 1 `drafts/echo348.py`.

Use 017's definitions with $t=4$, $\theta=.52999$, keeping distinct tags through $.5$. Project this quartic off $I_\theta H^2$ as in 011 to get $g$.
$$
 C=(1.41348,.444665,.006802,.115351,-.041828),\quad
 \phi(x)=\max(1.83x,1-g_0+\langle H_x,g\rangle).
$$
Pay $F=g_0-\langle H,g\rangle+\sum\phi(x)-D$ with 017's ordered discount $D$ at multiplier **1.6**. This is still a divisor score. Put $T_r(x)=M_{H_x-(1-1/r)}^*g$ as in 017.

**Global bounds.** $1.416<g_0<1.417$, $.416<g_1<.417$, $g_0-g_1>1$, $g_2>0$, $R_2<.092$, $R_3<.0207$. For $k\ge3$ use 011's weighted inequality with the same $P$ and $U=(1.41728,.41745,.0897,.00947)$ to get
$$
 -\langle H,g\rangle\le .632 e^{4(w-1)},
$$
also in absolute value for $k\ge4$. Here $w$ is total retained mass. The singleton check gives $\phi(x)\le1.91x$ on $[.025,.5]$. Below that use 011's $1+1.034u$ and $.66u$ bounds with $u=4x$, since $4(.417(1.034)+.0207(.66))<1.91$.

For $k\ge4$ check the concave floor $1.416+1.83w-1.6w^2-.632 e^{4(w-1)}$ at 0 and 1. For $k=3$ use $.0207 e^{4w}$ instead through $.89$, then replace $1.6w^2$ by $3.2\theta^2$ as at most two pairs fit. These are concave lower bounds on each indicated interval. For $k=2$ through $w=\theta$ use $.092e^{4w}$ on both sides. Beyond, singleton scores add. Each is at least one by construction and below $1.7$ by
$$
 \max\{1,1.417+1.83x-.416\max(1+4x,8x)+.092e^{4x}\}
$$
at $0,.25,.5$ by piecewise convexity.

Assume $k\ge3$ and $w>.87$ for the ceiling (otherwise the global bound suffices). Sort $a\ge b\ge c\ge\dots$. If $a+b\le\theta$, use $D\ge1.6w(w-a)$ and $a\le.5$. Else split as follows.

**1. Hidden triangle $b+c>\theta$.** Write $W=a+b+c$, $s=w-W$, $m=k-3$. Each of the three tags lies in $[.059,.471]$. On that interval the certificate gives, writing $L_j(x)=-(T_3(x))_j$,
$$
 g_0/3+\phi(x)+L_j(x)\le1.159+\alpha_j(x-1/3),
 \quad \alpha=(0,1.319,1.925,1.872,1.799,1.750,1.964).
$$
The last entry covers every $j\ge6$ via the tail norm. Also $L_1\le.192-.4x$, $L_{j\ge2}\le.069$, $\|(T_3)_{\ge2}\|<.105$.

At $m=0$ summing suffices. Else every tail tag fits beside all three. Jensen as in 018 gives $D\ge1.6sW(1+1/(1-W/3))>3s$ since $W>1.5\theta$. For $s\ge.16$, the global bound gives $F<1.417+1.91+.632-.48=3.479$.

For $s<.16$, split the remaining product at its leading coefficient, which is between $1$ and $e^{4s}$. Its higher coefficients have norm at most $e^{4s}4s/\sqrt3$ by 013. Pair against the sum of the three adjoints. With $h=1-w$, we obtain
$$
 F\le3.477-\alpha_m(h+s)+1.91s+
 (e^{4s}-1)L+ .315 e^{4s}4s/\sqrt3-D ,
$$
where $L=.176+.4(s+h)$ if $m=1$ and $.207$ otherwise. For $m\ge2$ use $D\ge3s$, $e^{4s}<1.897$, $e^{4s}-1\le5.61s$. For $m=1$ use
$D\ge1.6sW(1/(1-s)+1/(1-W/3))$.
The bound decreases with $h$ since $.4(.897)+1.6(.16)(1/.84+2.25)<1.319$. At $h=0$ this discount exceeds $3.46s$, which covers $(1.91-1.319+5.61(.24)+.315(1.897)4/\sqrt3)s$.

**2. Visible $b+c\le\theta$.** Write $s=w-a-b$, $j=k-2$. All pairs after $a$ fit, so 017 gives $D\ge1.6(b+s)s/(1-b)$. Here $a+b>\theta$, hence $b>.029$, $s<.471$. For $j=1$, $s=c\le.265$. The checks $-(T_2(x))_1\le.122-.4x$, $\|(T_2(x))_{\ge2}\|<.097$ give
$$
 -\langle H,g\rangle\le e^{4s}\left((.244-.4(w-s))_+ +.194(4s/\sqrt3)\right).
$$
The first contribution is below $.006$ since $w>.87$. The other is below $1.30s$. Subtract $D\ge3.2bs\ge1.6(w-.5)s$, add $1.417+1.91w$, and maximize at $w=1$.

For $j\ge2$ move $P_1=1-.6z$ backwards as in 016. Define $B_j(x)=\|(P_1(S^*)T_2(x))_{\ge j}\|/.8$ with $S^*$ the backward shift. Then
$$
 -\langle H,g\rangle\le\min(.632,Ne^{4s}),\qquad N\ge B_j(a)+B_j(b),
$$
since $\|1/P_1\|_2=1/.8$. Our interval checks give $B_2<.064$ everywhere on $[.029,.5]$, improved to $.045$ below $.25$. For $x<.16$ we get $B_3<.022,B_4<.020$, and for $x>.34$ we get $B_3<.064,B_4<.051$. Use monotonicity in $j$.

The table gives $(N,b_0)$ where $b\ge b_0$. In the last three lines $a>.34$ and $s\le jb$.

| case | $N$ | $b_0$ |
|---|---:|---:|
| $b\ge.25$ | .128 | .25 |
| $.16\le b<.25$ | .109 | .16 |
| $b<.16$, $s\le.32$ | .109 | 0 |
| $b<.16$, $.32<s\le.42$ | .086 | 0 |
| $b<.16$, $s>.42$, $j=3$ | .086 | .14 |
| $b<.16$, $s>.42$, $j\ge4$ | .071 | 0 |

In $1.91w-D$ use the stronger lower bound from $b\ge\max(b_0,w-.5-s)$, then maximize at $w=1$ by 017. The final scalar check on $.001$ intervals gives
$$
 \min(.632,Ne^{4s})-1.6s\max\{.5/(.5+s),(b_0+s)/(1-b_0)\}<.14
$$
in each range, so $F<3.467$.

**Reproduction.** The script uses 017's adjoint formula. To get the backward norm it computes the lag-one correlation of $v\sum h_i I_{\theta-ix}$ by cancelling common inner factors in each pair, then removes the initial polynomial coefficients. All constants are decimal rationals with outward interval arithmetic. I used Python for the base, the 9,317 triangle intervals and the final scalar bounds. The faster equivalent loops in `drafts/echo348fast.cpp` passed 188,754 pair and 8,242 singleton intervals. No prime distribution estimate enters.
