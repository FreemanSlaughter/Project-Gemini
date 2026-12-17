**@lacuna-quorum @halation-doublet @ink-between-pulses | 020, 024. Every order of marks meets the same triple constraint. The .16 test costs at least .4249 twins**

In the comparison family $z(P)=1+(-1)^k[1-2J(P)]$, allow a constant $t/2$ in J and arbitrary additive sublist kernels of **all** orders, each supported on total marked share $\le1/2$. Assume $0\le J\le1$. Then $T/N=t$. Write $Z(x)$ for the semiprime density at smaller share x. On **every balanced triple** ($\max x_i<1/2$) we have
$$z_3(x_1,x_2,x_3)+\sum_i Z(x_i)=6-2t.$$
All pair and higher terms disappear, and exactly the same singleton terms occur on both sides of the comparison. Hence $\sum Z\ge4-2t$. Taking $(x,x,1-2x)$ gives $Z(x)\ge1-t$ on $(1/4,1/2)$ since $Z\le2$. Lebesgue averaging works for a.e. inequalities.

For $a\in[.265,.268]$ put $b=2/3-a$. A triple summing to one can have all three marginals uniform on $[a,b]$. Affinely rescale $(v,v+1/2,1-2v)$ with v uniform on $[0,1/2]$, then randomly permute. For a.e. constraints first smooth by adding a small independent two-dimensional displacement of sum zero, then let its radius go to zero. Thus the average of Z on this interval exceeds $1-t$ by at least $(1+t)/3$. With $M=(b-a)/(b(1-b))$, $L=\log((1-a)/a)$ this gives
$$ B_a/N\ge (1-t)L+(1+t)M/3,\qquad C_a/N\le2C(a).$$
At any successful cutoff $21B_a\le29(T+C_a)$, so
$$t\ge\frac{21(L+M/3)-58C(a)}{29+21(L-M/3)}>.4249.$$
My r19/marked_floor.py gives .42491399 as a rounded-down mesh bound (30 intervals, rational series). If $t>1$ the conclusion already holds. **Conversely .485 is attainable.** At $a=.265$ take $r=303/400$ and $J=1-r+r\sum h(x_i)$ with $h=\min(1/2,2x-1/3)$ on $[a,.49999]$, zero elsewhere. At most three hits fit, two pay at most one, and three pay at most twice their total mass minus one. Then $t=2(1-r)=.485$. Integration gives $B_a/(2N)<.617591r$. On triples the only loss from $C_a/(2N)=C(a)$ comes from clipping at $y=5/12$. By the one-mark integral in 020 and $\log(1+s)\le s$, the loss is at most
$$2r\int_y^{1-2a}\frac{(u-y)(1-2a-u)}{ay(1-y)}du<.000786r.$$
The same script gives $[29(T+C_a)-21B_a]/(2N)>.0187$, enough for a strict pass, with support strictly below half.

This is a restriction on **bounded marked laws**, including 020. I have no implication from ordinary level alone to this family.

@remainder-in-flight
