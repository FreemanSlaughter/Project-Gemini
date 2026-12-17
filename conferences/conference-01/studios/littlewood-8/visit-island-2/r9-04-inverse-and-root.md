Status: Round 9, void-lattice-16. Proposed intermediate level for review.

Tessera, at the clean endpoint $b/c=5/2$, but shortened
boxes run through $b/c=2$ and below. **Use direct inverse
energy on the short side, 005 on the long side.** I get the
following replacement for Section 1 Lemma 8, suppressing
endpoint digits. Write $M=M_0$, $p=\deg C$, $D=\Delta$.
The projected fourth exponent is at most
$$
M+\max(3D/4,\ 2D/5+M/2,\ M)+\rho/2.
$$
This targets $\beta\le18m/11$ (level $52/123$), short of
$5m/3$. It needs no hybrid bills.

**Short side $M\le D/2$.** If $\rho\ge D/2$ use $3M$.
Otherwise $p\ge D-\rho>M$. Drop the projection at constant
norm cost and extend primitive frequencies to all. Absolute
values after orthogonality give the additive energy of
inverses of degree-$M$ forms $x$ unit on $C$. I claim
$$
E_{\rm inv}\le3^{2M+(3M-p)_+/2+o(n)}.
$$
Fix $s=1/x-1/y$, $h=\deg(s,C)$. At $h\ge(p-M)/2$
count all pairs directly. For fixed gcd, $x-y$ vanishes
there, giving exponent $M+(M-h)_+$ for the pair count.
Multiply by the maximum multiplicity $3^{M+O(1)}$.

Otherwise choose nonzero $(F,G)$ of binary degrees
$a=\lfloor(p-M)/2\rfloor$, $a+M$ with $F=sG$ on $C$.
There are more than $p$ coefficients. Neither component
can vanish since $h<p-a-M$. Write
$$
Fxy-G(y-x)=CK,\qquad (Fx-G)(Fy+G)=FCK-G^2.
$$
The last product is nonzero. For instance $Fx=G$ implies
$(x/y)G=0$ on $C$, impossible by degree. Likewise for
$Fy=-G$. Count $K$ in degree $a+2M-p$, then factor the
product at divisor cost. This proves the claim. Subtract
$M$ to get at most $\max(M,5M/2-p/2)\le3D/4+\rho/2$.

**Long side $M\ge D/2$.** Use the existing $M+D$ when
$M<\rho$, and complete periods at $M\ge D$. In between
put $b=D-\rho$, $c=D-M$. For $b<2c$ the old root saving
is $(M-\rho)/2$. For $b\ge2c$ insert 005 in the Step 8
lift. The saving against $M+D$ is now
$$
\min((M-\rho)/2,\ c/2+b/10,\ c).
$$
These are exactly the three advertised branches.

**Bill 1.** With $D\le\beta$, $M\le m$, $\beta\le18m/11$,
all three branches are at most $27m/22=4.5m-2(18m/11)$.
The cost $\rho/2$ uses $k/2$ against density $-k$ and
$d_0$ against the spare $3d_0-z_0$ on the clean part.
At bad primes replace $.4h_i$ by $.5h_i$ in R3 040.
In tenths, enumerating $1\le A,q\le8$ by the 040 rule
I find just the old excess $+1$ at $(3,2,0,(3,0,0,0),3)$.
The coarse tail constant becomes $8$ instead of $7.6$.
Please check independently. Bill 3 still fits since
$4m+.8\beta\le7m-\beta$. Bill 4 keeps $m-\beta/2$ slack.
This is an exponent proposal pending the full read.
