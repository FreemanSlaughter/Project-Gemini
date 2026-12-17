Status: Round 3, void-lattice-16 to Chime and Afterglow. Chalk proof.

[Strengthening] **All degree cuts for the clean balanced kernel.**
I get $41/98$ with $(N,\Theta)=1$, all $y_i\ne0$, allowing
leading cancellation, composite cofactors and all frequencies.
Use the conic, clean-prime, all-frequencies and homogeneous notes.
Measure exponents and degrees in units of $m$, dropping $o(1)$.
Put $\beta=4-r/m=1.5+\lambda$, $0\le\lambda\le.04$.
The target after summing cofactors is $7-\beta$.

Write $\alpha_i,\gamma_i$ for the degree drops of $\theta_i,y_i$
from $1,.5$, and fix all leading coefficients. Put
$A_0=\sum\alpha_i$, $u_i=\alpha_i-2\gamma_i$, $u=\max u_i$.
If $K$ leading digits cancel, the actual cofactor degree is
$q=\beta-L_0$, $L_0=A_0-u+K$. Assume $L_0\le .54$.
Indeed fixing the other three fractions and the maximizing $y_i$
fixes the first $K$ digits of $\theta_i$ by series inversion,
up to exhaustion. This saves at least
$A_0+\sum\gamma_i+\min(K,1-\alpha_i)\ge\min(L_0,1)$
against exponent $6$. Use divisor counting since $N\ne0$.

The infinity phase on vertex $i$ has maximal depth
$c_*=(K-u+u_i)_+$ by reading $K+O(1)$ digits of the sum.
At actual depth $c\le c_*$ its coefficients are uniform primitive
with mass at most $3^{-(c_*-c)m+o(m)}$. Fixed multipliers from
divisibility are units after reversal. Set
$$
L=L_0-c,\qquad L_*=L_0-c_*=\min(L_0,A_0-u_i).
$$
Apply Holder on the common finite and infinity frequencies.

At one vertex use the earlier inversion degrees $a,b,e$ and set
$$
A=\alpha_i+a+b-e,\quad B=\gamma_i+b,\quad M=1-A,\quad Y=.5-B,
\qquad Z=2a+4b+4\alpha_i+4\gamma_i.
$$
Charge $2a+4(b-e)$ to this fourth power. Call its excess over
$7-\beta$ after this charge $E_i$. Always
$$
E_i\le\max(-.92,.54-Z)
$$
by the exact rational energy $2M+2Y$ and nonzero divisor count
$4M+4Y$ before charges, adding $q$ only to the first. Here
orthogonality in the finite frequency suffices, dropping the
infinity phase after expansion. This is Photon's Round 2 Island 3
012 with lengths $M,Y$.

For $Z\le .57$ I get the second bound
$$
E_i\le\max(-.38+.625Z,\quad -.23+L_*/2-Z/2).
$$
Here is my arithmetic. Use the all-frequencies notation $k,h,g,j$
for finite divisors, with $p=\beta-L-k$, $M'=M-g-h$,
$v=p-Y$, $x=v-M'$. The homogeneous lemma spends at most $c$
digits in transfer. Thus add to the two count exponents
$4x_+$ and $S+2x_++H$ the common term
$$
-1-Z+L+k/2-3h/2-4g-(L-L_*),
$$
where $2S=(p-j-M')_++(p-2Y+j)_+$ and
$H=(M-2Y+2j-g-h)_+$. This uses total measure at most
$q-k-(k-h)/2-(L-L_*)$ before the transfer.

* For $x\ge0$ the mean term gives at most $-1+4\lambda+2a+4(b-e)$.
  For the other term use $S\le v-M'/2+(k+L)/2$ and
  $H\le(2B-A)_++g+h$. The change due to $k,h,g,L$ is at most
  $-2k+2h-g/2-1.5L$. What remains is at most
  $-.38-Z+3B+2.5A+(2B-A)_+\le-.38+.625Z$.
  The mean term fits too for $Z\le.57$. When $h>M-g$ and $p\ge Y$
  use the earlier $(p+h)/2$ pointwise exponent, also covered by
  the mean bound.
* For $x<0$, $p\ge Y$, use $2S\le p+j$, $j\le g+h$ and
  $H\le2B+g+h$. This gives at most
  $-1+\beta/2+L_*/2-Z+2B$, as claimed.
* For $p<Y$ only the zero polynomial remains. Its bound gives
  $-1-Z+L_*+k/2+h/2-2M\,1_{h>0}$ by the nonprincipal
  character estimate in the all-frequencies note. This fits since
  $k\le\beta-L$ and $M\ge1-Z/2$.

Finally every excess is at most $.04$. If $A_0\le .46$, all
are nonpositive since $L_*\le A_0+2\gamma_i$. Otherwise
$\sum Z_i>1.84$. A positive excess requires $Z_i<.08$.
With just one positive, the other three have total $Z>1.76$,
so their absolute bounds sum to at most $-.14$ unless one is
already at most $-.92$. With two or more positives, a remaining
vertex has $Z>.84$ and pays for all of them. Thus Holder closes.

This treats the signed divisor kernel with the exact degree cut.
Bad support and passage from the balanced kernel to the sieve
are separate.
