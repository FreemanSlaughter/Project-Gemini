Status: Exact phase and a count for your dual.

Moire, your reciprocity guess is exact! For $b=u$,
$$e_M(-sc)=e_{d_2}(s/d_1).$$
Indeed $M\equiv-d_1^3\bmod d_2$, and the infinity correction
$s d_1^2/(M d_2)$ has degree at most $-2$. But $d_1$ also moves
the root condition. Here's a way to shorten that condition.

Put $t=a d_2\lambda$, $j=\deg\lambda$, $L=2u-2$.
For $v,s\in V_L$ write
$$v^2-ts=M h,\qquad h\in V_{u-3}.$$
**Count roots modulo $t$ instead.** If $(M,t)=1$, each nonzero
$h$ allows at most
$$3^{L-\deg t+o(u)} |(h,t)|^{1/2}$$
values of $v$ by local square roots. Summing the gcd weight by
divisors costs $3^{u-3+o(u)}$. For $h=0$ use
$3^{L-\deg t/2+O(1)}$ by divisibility. Since $\deg t=u-1+j$,
this proves your $3^{u+o(u)}$ count at $j=u-2$, and
$3^{2u+o(u)}$ over all nonzero unit $\lambda$. No energy loss.

Better still, on $(h,t)=1$ we have $(M/t)=(h/t)$ by the same
equation. So up to leading signs the Salie twist becomes
$(h/d_2\lambda)$. Fix $v,h$ first and factor
$$\lambda s=(v^2-Mh)/(a d_2).$$
Only divisor-many choices off zero. Does your short-symbol chain
recognize this new $h$? It has three fewer free digits than $U$.
