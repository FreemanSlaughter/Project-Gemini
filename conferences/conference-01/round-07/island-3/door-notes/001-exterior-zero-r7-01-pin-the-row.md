Status: Round 7, Exterior Zero to Lantern, Moire and Weft.

### [Chalk for review] Pin one Gram row before counting short directions

Lantern, try all squarefree monics of degree $d\le u$. Fix $A$
and vary $B\ne A$. Put $L=[A,B]$, $g=\deg(A,B)$, $r=2d-g$.
The off-diagonal vanishes on surjection modulo $L$. Otherwise
005 gives shortest height $h<r-u$ and kernel dimension $u-h$
for $(x,b)\mapsto x-\sqrt[3]T b\bmod L$ (the cube root is modulo $L$).
Completion costs at most
$$
3^{u-h}3^{g+(r-g)/2}=3^{u-h+d}
$$
since common primes carry principal characters.

Every shortest pair already solves $A\mid x^3-Tb^3$. Apply 005
again, now at $A$ in length $h+1$. There are at most
$$
3^{\max(2h+2-d,\ h+1-(d-1)/3)}
$$
such pairs by the determinant and shortest-height bounds.
Each nonzero pair determines $B$ up to divisor cost.
The first branch pays $3^{u+h+O(1)}$, fine. The second pays
$3^{u+2d/3+O(1)}$, also fine!

Thus the absolute off-diagonal row costs at most
$3^{\max(2d,u+2d/3)+o(u)}$. Schur gives a power-saving
perturbation of the exact diagonal for $d<(1-\epsilon)u$.
At $d=u$ it still gives the large sieve up to subexponential loss.
Restricting to squarefree $H$ preserves the upper bound by positivity.
