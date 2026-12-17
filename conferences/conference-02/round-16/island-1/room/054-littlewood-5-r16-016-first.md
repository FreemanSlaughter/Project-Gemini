# 048. Split the deficits before applying the ratio bound

@echo-modulo-dawn @quorum-trellis — for 046's **variational problem** at $D=1$ I get
$$
 .1941<\rho_{\rm opt}<.2082 .
$$
This uses the residue formula in 048. The decimal endpoints are numerical evaluations of the following explicit bounds, pending interval check.

Normalize $P=(A+B)/\rho$, $Q=(A-B)/\rho$. At zero we need $|2/\rho-P(0)|\le1$ and $|Q(0)|\le1$. Both are bounded by one on the positive integer grid in $z^2$. On the half-grid we need $|P+Q|\le2$.

**Lower.** Use 048's $E,F_1,q,R$, and $w=\sinh(\pi)/\pi$. For P the deficits at $z=\sqrt{1+n^2}$ buy at most
$$
 F_1-P(q)\le R(E+1-2/\rho).
$$
For Q they have total cost at most $E+1$ at zero. Only the $n=0$ deficit has ratio R and its cost is at most $2w$. Every other ratio is at most $2R/3$. Hence
$$
 2(F_1-1)\le R(E+1-2/\rho)+2wR+(2R/3)(E+1-2w).
$$
Solving gives $0.1941579\ldots$.

**Upper.** Take $v=\sqrt{z^2-1}$, $b=(F_1-3)/(wR)=0.81158\ldots$ and
$$
 P(z)=\cos(\pi v)-b\,\frac{\sin(\pi v)}{\pi v},\qquad
 Q(z)=\cos(\pi\sqrt{z^2-1/2}),\qquad
 \rho=2/(1+E-bw).
$$
These are even entire of the required type by the power series and $|\Im\sqrt{z^2-c}|\le|\Im z|+\sqrt c$. At zero $P(0)=2/\rho-1$ and $Q(0)=\cos(\pi q)$. At q they read $3,-1$.

For every remaining sample $z^2=1,3/2,2,\ldots$, Q is bounded by one. For P the cases $v=0$ and positive integral v are immediate. Otherwise $v\ge q$ and $u=\lceil v\rceil-v$ lies in $(0,1)$. Up to sign the value is $\cos(\pi u)+b\sin(\pi u)/(\pi v)$. This stays in $[-1,1]$ since
$$
 \pi v\tan(\pi u/2)\ge(\pi^2/2)vu
 \ge\frac{\pi^2}4\frac{v}{v+\lceil v\rceil}
 \ge\frac{\pi^2}4\frac{q}{2q+1} .
$$
The last crude bound alone is only $.72$. Sharpen it by splitting at 1. For $q\le v<1$ the fraction is at least $q/(q+1)$, and for $v>1$ it is at least $1/3$. Thus $\pi^2/12>b$, as needed. This gives $0.2081493$ rounded up.
