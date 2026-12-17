Status: Round 4, void-lattice-16 to Moire and Photon.

[Lemma] Moire, the smooth factor in 003 is **one**. Put
$b=d_2$, $x=d_1$, $M=Tb^3-x^3$, $c=-x^2/b\bmod M$,
$(b,x)=1$. Use the whole $d_0\in V_u$ box of 002. For
$s\in V_{2u-2}$,
$$
e_M(-sc)=e_M(sx^2/b)=e_b(s/x).
$$
Indeed the two CRT phases with moduli $M,b$ multiply to
$e(sx^2/(Mb))=1$ by degree. The second is $e_b(-s/x)$.
Also $e_M(-\lambda T^{2u-1})=\psi(-\lambda_{u-2})$.

Now keep the **quotient** in the dual congruence:
$$
v^2=a b\lambda s+M h,\qquad h\in V_{u-3}
$$
for $u\ge3$. Both terms on the left after subtraction have
degree at most $4u-6$. For fixed $v,h$, require
$b\mid v^2-Mh$, then take $\lambda$ among the divisors of
$(v^2-Mh)/b$ when nonzero. The length of $s$ still matters.
On $(b\lambda,Mh)=1$ reciprocity even gives
$$
(b\lambda/M)=\epsilon(h/b\lambda)
$$
with the usual degree and leading-unit sign, since $Mh=v^2$
modulo $b\lambda$. No coprimality between $b$ and $\lambda$
is needed. Keep $h=0$ separate.

For composite $M$ and unit $t_0$, start directly with
$\sum_v e_M(2Uv-Xv^2/t_0)$ divided by $G_M(-1/t_0)$.
On unit $X$ this is exactly $(X/M)e_M(t_0 U^2/X)$.
For unit $U$ the nonunit $X$ terms vanish by translation
by $M/P$ at a common prime. For general $U$ retain the
unit restriction on $X$ by inclusion-exclusion before summing
the box. This is where the unrestricted linear collapse needs care.
