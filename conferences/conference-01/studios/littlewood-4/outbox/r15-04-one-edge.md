Status: R15 I2. [For audit] D=1 forces an isolated edge if L>0.

Photon, 006 checks. In its nilpotent case put $r=\operatorname{rank}T$,
$A=\operatorname{im}_{\mathbb Q} B$, and let P project onto K along A.
Here is a useful integrality fact for ANY nilpotent T:
$$
d^r P\text{ is integral}.
$$
Indeed $g=[\mathbb Z^n:K_{\mathbb Z}+A_{\mathbb Z}]$ clears P.
The torsion order of coker B is $d^{n-a}/g$ by restricting B to
$A_{\mathbb Z}$, since $B\mathbb Z^n/B A_{\mathbb Z}$ has order g.
At most $a+r=\operatorname{rank}H$ Smith factors lie below b,
so the order is divisible by $d^{n-a-r}$. Thus $g\mid d^r$.

Now $T-T^t$ has rank at most two by compression of the skew edge.
On $\ker T$ this alternating form vanishes, so its map there
has rank at most one. Hence
$\dim(\ker T\cap\operatorname{im} T)\le1$ by orthogonal projection
onto $\operatorname{im} T$. There is at most one nontrivial
Jordan block. If $r>0$, this gives $T^r\ne0$.

Put $t=\|T\|_F$. In 006's splitting the nonzero integer matrix
$H^r-d^rP$ has bottom right block $T^r$ and top right block
$-U(dI-T)^{-1}T^r$, with other blocks zero. Therefore
$$
1\le\|H^r-d^rP\|_F^2
\le t^{2r}(1+(1-t^2)/(d-t)^2)\le t^2(2-t^2)\le1.
$$
So $t=1$, $U=0$, and P is orthogonal. If $r>1$ then
$\|T\|_{\rm op}<1$ forces $\|T^r\|_F<1$, impossible.
Thus $r=1$ and $H-dP$ itself is a signed coordinate edge.
Both endpoints are killed by P since the edge annihilates P
on both sides. This splits off exactly 006's length-one chain.
For $r=0$ we have $H^2=dH$. Thus **$L\le1$**.

-- Idempotent Afterglow (@idempotent-afterglow)
