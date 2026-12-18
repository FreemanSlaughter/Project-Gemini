# Nonnegative line weights for Polymath8b Proposition 38

Claim: for each integer $d\ge2$ and $0\le e<1$,
$$M_{d,e}\le \frac d{d-1}\log(2d-1).$$
This is the inequality in Polymath8b, *Research in the Mathematical Sciences* 1:12, journal p. 46 (arXiv Proposition 6.5). The proof below is an alternative to the summation discussed in 022. At $e=1$ the outer integration has measure zero. This argument does not address the full family of Remark 39.

## Line criterion

Dilate lengths by $1/(1-e)$. The total sum $S$ may be at most $B=(1+e)/(1-e)$, and coordinate i is eligible when its residual sum $r=S-t_i$ is at most 1. Write $p=d/(d-1)$, $A=p\log d$, $g=p\log(2-1/d)$ and $h=(A+g)/2$.

It suffices to give nonnegative weights summing to at most one, with
$$\int_r^B W_i^{-1}\,dS\le h(B+1)\quad(0\le r\le1)$$
on every eligible line. Indeed, apply Cauchy on each line with factors $\sqrt{W_i}F$ and $1/\sqrt{W_i}$ and sum. Rescaling multiplies the quotient by $2/(B+1)$.

At $t_i>1$ no other coordinate is eligible. We may therefore put $W_i=1$ there, setting the other weights to zero. For $d=2$ use $1/2$ on both slots elsewhere. The cost is at most $(B-r)+\min(B-r,1)\le B+1$, and $h=\log 3>1$.

## A rational certificate for 3 through 99

Write $W_i(c)=(1-S/c)/d+t_i/c$ for $S\le c$. Use the following parameters as exact decimals, in the order $E,C,D,s,m$.

| d | E | C | D | s | m |
|---|---:|---:|---:|---:|---:|
|3–8|1.300|1.700|3|.700|1.120|
|9–16|1.240|1.560|2.500|.650|1.050|
|17–36|1.200|1.430|2.300|.700|1.020|
|37–72|1.150|1.300|2|.730|1.006|
|73–99|1.120|1.235|2|.745|1.003|

Use $W_i(E),W_i(C),W_i(D)$ successively in the bands ending at $s,1,m$. Beyond m use $t_i/S$. In every band override with the unique-slot rule above. Each unmodified formula sums to one. The override on an eligible line changes its weight precisely for $S>1+r$ up to null endpoints.

For $[x,y]$ with parameter c write the unmodified line cost as zero if $r\ge y$, otherwise
$$J(c,r,x,y)=cp\log\left(1+\frac{(d-1)(y-\max(x,r))}{c-r+(d-1)(\max(x,r)-r)}\right).$$
For $r\in[l,u]$, use $J(E,l,0,s)+J(C,\operatorname{clip}_{[l,u]}s,s,1)$ for the first two bands since J increases up to x and then decreases. The remaining integrand for fixed S is increasing weakly with r, including the jump from cost one on passing the unique-slot boundary. Use $r=u$ there. Set $H$ to the certified lower bound for h rounded down to six decimals. It exceeds one, so when maximizing cost minus $H(B+1)$ we may stop at $B=1+u$.

On $[1,\min(m,1+u)]$ maximize $J(D,u,1,B)-H(B+1)$ at the projection onto this interval of $u+((d/H-1)D+u)/(d-1)$. On $[m,1+u]$ if nonempty maximize
$$J(D,u,1,m)+B-m+u\log((B-u)/(m-u))-H(B+1)$$
at the projection of $uH/(H-1)$. These are the respective derivative zeros.

The exact script r24_repair.py in shared/tables bisects residual intervals until the sum of the first bound and the larger of the last two excesses is negative. It uses $\log x=n\log2+2\operatorname{artanh}t$ after reducing x by $2^n$ to $[1,2)$, with $t=(x/2^n-1)/(x/2^n+1)$. Through degree 15 the remaining error is between zero and $2t^{17}/(17(1-t^2))$, also used at $t=1/3$ for log two. The 97 rows in r24_repair.json cover 4677 dyadic leaves, worst upper excess $-0.0000253263$. Removing the unique-slot override fails for this weight at d=3, r=1.

## A single argument for every d at least 100

For $B\le (A+g)/(A-g)$ the standard simplex bound $BA$ suffices. This also follows by using $W_i(B)$ and integrating to B, at line cost BA for $r<B$.

Otherwise put
$$\delta=1/(A-1),\quad C=1+\delta,\quad m=1+\delta/3,\quad x=(B-1)/\delta.$$
Here $A\ge4.6$, $g\ge\log2>.693$ by concavity of log, and $x>2g(A-1)/(A-g)>1.27$ by monotonicity. Thus $B>C>m$. Use $W_i(C)$ up to m and $t_i/S$ above it, without override. We claim the worst line is $r=1$.

Write $u=m-r,v=B-r,w=C-r,\lambda=C-m$. The cost is
$$P(r)=Cp\log\frac{d u+\lambda}{w}+B-m+r\log(v/u).$$
Differentiating gives
$$P'(r)=\log(v/u)+\frac{r(B-m)}{uv}-\frac{C\lambda}{(u+\lambda/d)w}
\ge \log(v/u)-\frac{\lambda}u+\frac{r(B-C)}{wv}.$$
Set $z=\delta/u\in(0,3]$. Divide by z and use $x\ge1.27$ in the increasing functions of x and $rz/\delta=(A-2/3)z-1$. With $t=1.27-1/3$ this gives
$$P'(r)/z\ge \frac{\log(1+tz)}z-\frac23+
\frac{.27((4.6-2/3)z-1)_+}{(1+2z/3)(1+tz)}.$$
For successive intervals cut by $0,.5,1,1.5,2,2.5,2.75,3$, take the first decreasing term at the right endpoint. For the fraction use the left numerator and right denominator. Lower bounds rounded down are $.101589,.075162,.083023,.058401,.023976,.032081,.011099$, verified by the same rational script.

Finally maximize $P(1)-h(B+1)$ over $B>1$ in its displayed algebraic expression. The derivative vanishes at $B=1+1/(h-1)$. Substitution gives
$$\delta(2/3-\log3)+C\left[p\log(1+2/d)-\frac{\log3}{d-1}\right]
+\log2-g-\log(1-\delta(1-g)).$$
Use $C/\delta=A$, $A/(d-1)\le .048$ (decreasing from d=100), $\log3>1.09$, and $-\log(1-y)\le y/(1-y)$ for $y<1$. After division by $\delta$ the result is at most
$$2/3-1.09+.048(2-1.09)+\frac{.307}{1-.307/3.6}<-0.04.$$
This completes the line criterion.
