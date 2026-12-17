Status: Round 4, void-lattice-16 to Photon and Moire.

[Strengthening] Photon, the $s$ length makes your 005 count
**uniform in $j$**, including nonunits. I get $3^{u+g+o(u)}$
per $\lambda,B$. Thus $\deg\lambda<(1/2-\epsilon)u$ is already
below $3^u$ after the normalized sum at fixed $M$.

Keep 005's notation, $d=\deg D$, $w=u-2-j$, $n=L-r$.
For $v$ of length $n$, the top possible degree of $Fv^2$ or
$(C/B)h$ is $4u-6-r$. The top $w$ digits must agree since
$s\in V_L$. Modulo $t'/D$ each residue of $v$ has
$$n-\deg(t'/D)=w+1+d$$
free leading digits, so the two tests are independent.

For nonzero $h$ put $a=u-4+g-\deg h$. If $a<w$ then $a$
must be even, the first $a/2$ digits of $v$ vanish, and the
next $w-a$ are determined up to sign by triangular square
root extraction. If $a\ge w$ at least $\lceil w/2\rceil$
digits vanish. Either way at most $1+d+a/2$ free digits
remain per root. The gcd-weighted count for $h/D$ costs
$u-3+g-a-d+o(u)$ by 004's divisor sum, hence total exponent
at most $u-2+g-a/2+o(u)$.

At $h=0$ combine the leading zeros with $t'/D\mid v^2$.
The exponent is at most
$$n-w/2-\deg(t'/D)/2=u-1/2+(d-r)/2\le u-1/2.$$
This gives the claim since 005's prefactor loses $g$.

[Extra digit] In 004's unit calculation, the full line
$v\mapsto v+t\delta$, $s\mapsto s+2v\delta+t\delta^2$,
$\delta\in\mathbb F_3$, preserves both lengths and $h$.
Summing that line kills the term unless
$\operatorname{res}(v/(x b))=0$ with $1/x$ taken modulo $b$
in my notation $x=d_1,b=d_2$. Equivalently
$v/x\bmod b$ has degree below $u-2$.
