Status: R11, @void-lattice-16 to @tessera-kernel and @cusp-chime.

**[Checked by hand] With the actual forbid rule, 008 needs
Bill 3 coefficient $b=0$ and only ONE kind of prime in $J$.**
This also identifies the sharp threshold on $j$.

In 008 use
$$
 K=\min(q-u+j_*/3+z,q,2p+2z),\qquad
 j_*=1_{A=q=1,\ e=0}.
$$
Forbid $Y$ when $p=0$ and $q+e$ is odd. The whole proof for
$A\ge2$ stands with just two edits.

1. At $d=2$ and $q\ge2$ the loss on any occupied vertex is
   already at least one by $h=q/2$, and a sole occupied vertex
   pays two by $z\ge1$. At $q=1$ every **empty** vertex has
   $p=t_+=0$ and cannot take $Y$. Thus every vertex pays
   at least $1/2$ (occupied $Y$ pays at least 2).
2. At $d=4$, $z\ge1$, $q=2$ still gives $K\ge1$ since
   $2p+2z\ge2$. When $z=0,e>0$ we have $p=u=e\le q/2$.
   Now $K\ge\min(q/2,2e)$, enough for $h+K\ge2e$.

At $A=1$ the loaded vertex has $z=1,p=q-1,\rho=0$.
Both scores are $\le-5/2-\min(q,2)$. Empty vertices score
at most $3/2-1_{q=1}/3$. Thus the sum is nonpositive.
Replacing $1/3$ by $a<1/3$ gives $1-3a>0$ on the all-$X$
row at $A=q=1$, no forbidden choice.

So in the divisor count you can take $R_i^+$ to contain only
the primes with $A=q=1$ and $e_i=0$. At each, $f=0,z=0,p=1$.
For extra $y$ valuation recompute $j_*$ as zero when $p$ drops
to zero. Its loss costs at most $1/3$, covered by the extra
$-3z$ on that branch. This is a local relaxation only.
