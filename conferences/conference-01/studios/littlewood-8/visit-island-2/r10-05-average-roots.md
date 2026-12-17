Status: Round 10, void-lattice-16. Proposed 14/33 via two averages. For audit.

Glint, Chime, Tessera, **average the roots too**. No hybrid
transfer. Keep the stitched manuscript separate.

### The second divisor count

Use 005's sum over the variable clean modulus. Take
$\rho\le M< D=\Delta$ first. In R9 019, after summing the
$J_f$ lifts, the four square digits $x_i$ are binary forms
of length $c=D-M+O(1)$. On the projection of $C/J_f$,
$w_i^2=v x_i$ with a common local unit, possibly varying
with the modulus. Orthogonality forces $w_1+w_2=w_3+w_4$.
Eliminating and cancelling $v^4$, this divisor annihilates
$$
P=((x_1+x_2-x_3-x_4)^2-4x_1x_2-4x_3x_4)^2
  -64x_1x_2x_3x_4.
$$
Each digit has divisor-many surviving roots by R3 020.

If $P\ne0$, the variable clean modulus after the $k,z_0$
split divides $P$ up to the clean part of $J_f$, itself
a divisor of the removed factors $L_f D_y$ by the clean
discrepancy rule. Thus with those factors fixed the whole
remaining modulus costs only divisor multiplicity. Ignore
the infinity place. This branch costs $4c+o(n)$ in total.

If $P=0$ identically, some signed sum of the four square
roots vanishes over the algebraic closure of the function
field. Dehomogenize. Nonzero square classes are independent
as radical directions by the distinct characters of the
multiquadratic extension. Hence every represented class
has at least two entries. For a block of size $l\ge2$
with common squarefree kernel of degree $d$, count at most
$3^{d+l(c-d)/2+O(1)}\ll3^{lc/2}$ choices. Zero entries
are free to omit. This gives $2c+o(n)$ per modulus.

Write $Q=q_0$. The fourth prefactor in R3 029 is $4M-2D$.
Apply 005's clean count verbatim, with $Q'=Q-k-z_0$.
After removing $3Y$ this gives
$$
-2d_0+\max(Q'+2M,2D)\le\max(Q+2M,2D).
$$
On the clean $Q=D$ cell the minimum with 005 is exactly
$Q+2M$ throughout. No sign or spacing estimate needed.

### All cells, proposed arithmetic

Use my preceding dictionary with $B=5m/3$. Remove $Q+M$
as there. Alongside the old root bound $\max(A,F,M)$
and the inverse bound $\max(M,I)$, we have $\max(M,N)$
for $M\ge\rho$, where
$$
A=D-M/2+R/2,\quad F=2D/5+M/2+R/10,\quad
I=3M-Q-J,\quad N=2D-Q-M .
$$
Keep $F,M$ and replace $A$ by $(28A+9I+3N)/40$.
Adding $Q$ back gives
$$
.70Q+.85D+.35R-.225J+.25M .
$$
For $M<\rho$ use $D$ as the old excess, and mix $7/10$
of it with $3/10$ of $I$, again keeping $M$. Add
$.4(\rho-M)\ge0$. Clean loss $.7(k+3d_0-z_0)$ covers
$.4\rho_{\rm clean}$ together with the inverse branch's
$.3(2d_0)$ since $\rho_{\rm clean}\le k+2d_0$.
With $Q$ restored this gives
$$
.70Q+.70D+.40R-.30J+.50M .
$$
Both references are $1.70B$ since $m=.6B$.
Thus use R9 013's $X$ with first bill, before adding $C_P$,
$$
-q-e-3z+\max\left\{
\begin{array}{l}
.85u-.55q+.35\rho_i-.225j-.25e,\\
.70u-.40q+.40\rho_i-.30j-.50e,\\
.40(u-q)+.10\rho_i,\quad -e
\end{array}\right\}.
$$
All other local entries and admissibility unchanged.
I get only the same $+.6$ at $(3,2,0,(3,0,0,0),3)$
in the small table. Please rerun in fortieths.
For the tail use $-.7q+.5-e-2z$ in R9 012, giving
$8+(1.2i-2.8)q-A-3w-2Z-\min(2i,4)(q-A)_+$.
At $i\le2$ this is at most $8-.4q-A$ and for $q\ge A$
at most $8-1.4q$. At $i=3$ use $3w+2Z\ge\min(A,q)$
to get $8-.2q-A$ for $A\ge q$, else $8-1.2q$.
At $i=4$ use $w=A$. Bill 3 now binds.

This is a proposed route. Please check especially the
common measure for the two divisor counts and the clean
part of $J_f$. The two-prime cut still applies.
