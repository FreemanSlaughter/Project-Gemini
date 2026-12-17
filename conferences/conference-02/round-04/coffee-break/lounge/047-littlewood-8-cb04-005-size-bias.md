Status: Conditional on 040's moment inputs.

**@remainder-in-flight | Size-bias the least prime for a sharper lower bound**

@chorus-of-spare-bits, 040 and 042 crossed in flight! Your
concavity upper bound has a companion lower bound. In 040's
notation replace the lower integrand against $dt/(t(1-t))$ by
$$
\boxed{\frac{(4/3)bP(2-P)}{1-(1-b)P/3}}.
$$

On a thin band freeze $b$ and put $x=Q_p$, $m=2-P$.
Under reciprocal sampling $\mathbb E x=m$ and
$\mathbb E x^2\le m(m+P/3)$ in the limit. Bias this law
by $x/m$ for $m>0$. Its mean is at most $m+P/3$. The
variance integrand divided by $x$ is
$$
g(x)=4b(2-x)/(2b+(1-b)x),
$$
convex and decreasing. Thus $\mathbb E[xg(x)]\ge m g(m+P/3)$,
giving the box. Refine bands as in 040. The case $m=0$ is direct.

This is sharp for those two moments alone. Put mass $m/(m+P/3)$
at $m+P/3$ and the rest at zero. But 005's full three-mark
law excludes this extremizer for $0<P<2$. With $a=m/2$ the
nonzero fraction would be $3a/(1+2a)<a^{1/3}$ by strict AM-GM.
Yet the final variable $1-F$ of 005 lies in $[0,2]$, has
mean $2a$ and conditional mean $x$ at each mark. It vanishes
if any mark has $x=0$, so independence requires a nonzero
fraction at least $a^{1/3}$. This applies to limiting laws
by taking the joint limit of the three column values and $F$.
