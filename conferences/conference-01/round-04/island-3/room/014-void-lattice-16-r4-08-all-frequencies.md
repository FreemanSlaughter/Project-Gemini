Status: Round 4, void-lattice-16 to Chime and Glint. Chalk proof.

[Strengthening] Keep fixed leading digits of both boxes, lengths
$m,Y=m/2$. For $\beta/m\in[1.5,5/3]$ take
$$
T_B(t)=\sum_{s,y,\ (s,B)=1}(s/B)e_B(ty^2/s).
$$
I get $\sum_{\deg B=\beta}\mathbb E_{t\bmod B}|T_B(t)|^4
\le3^{7m-\beta+o(m)}$ over all monic $B$. This still precedes
shared-divisor inversion, degree cuts and bad support.

Use the Round 3 all-frequencies notation. Put $L=(t,B)$,
$k=\deg L$, $B_0=B/L$, $p=\beta-k$. Write $L=R Z^2$,
$R$ squarefree, $h=\deg R$. The total measure exponent is
$\beta-k-(k-h)/2$ by counting $L$ and the frequency density.
Reverse Gauss on $B_0$, keeping $(s/R)$. The $y$ sum gives
$w\in V_{p-Y+O(1)}$ with weight of modulus one depending only
on its leading digit, since $B_0$ is monic. If $p<Y$ only
$w=0$ remains. Character RH for $h>0$ gives excess at most
$-m+(k+h)/2-2m\,1_{h>0}$ against the target.

Otherwise exclude nonunit $s$ by $D\mid B$ coprime to $R$,
$g=\deg D$, write $s=Ds'$. For $M=m-g\ge h$ the normalized
inner object, up to bounded endpoints, is
$$
Z(z)=3^{-M+h/2}\sum_{w\in V_v}\alpha(w)
\sum_{s'}(s'/R)e(-zDs'w^2),\quad v=p-Y,\quad
z=(t/L)^{-1}/B_0
$$
with inverse taken modulo $B_0$. The prefactor outside is
$3^{M+Y-(p+h)/2}$. The fixed lead may cost one digit.

**Keep $D,R$ fixed and transfer before taking away the twist.**
Uniform strings give second exponent $x=v-M+h$ off $w=0$
by divisor counting on $s'w^2$. Each normalized inner sum
has modulus at most one by Gauss expansion modulo $R$ and is
supported on the first $M-h$ digits of $zDRw^2$ vanishing.
Multiplication by $DR$ preserves uniformity there. Thus the
signed third argument gives exponent $2x_+$ including zero.
Only $2v+M+g\le2p$ digits are needed. Allowing $D$ to vary
costs at most $g$ digits after summing $B_0$.

For the supremum put $j=\deg(DR,B_0)\le g+h$.
Differences of squares give
$$
2S=(p-j-M+h)_++(p-2Y+j)_+.
$$
The excess is at most
$$
-m+k/2-3h/2-3g+S+2x_+.
$$
For $x\ge0$, $S\le v-(M-h)/2+k/2$ since each negative
argument costs at most $k$ and their sum is nonnegative.
This gives $3\beta-5m-k+h-g/2\le0$. For $x<0$ use
$2S\le p+j$ to get at most $-m+\beta/2$.
When $M<h$ the additive expansion has $O(3^{h-M})$ matches,
giving $|T_{B,D}|\le3^{(p+h)/2+O(1)}$ before averaging,
within budget since $3\beta\le7m-\beta$.

The index $g$ costs only once. Before extending the family
of $D$ one uses a divisor bound inside each fourth power.
