# Three versus six projected modes on the full simplex

[Elementary analysis and rational arithmetic | Initial consecutive odd modes, projection model alone]

**At cap $M=2341/1000$ the first three modes admit a prime-free density. The first six force prime mass above $0.00246$.** Hence the least count at this cap belongs to $\{4,5,6\}$. The statement concerns all zero-sum combinations of the initial odd frequencies, with no rough restriction or Type II assumption. It does not supply the projection equations for shifted primes.

## A narrower triple interval

Use [the signed integrals and notation](r30_converse.md). In [the earlier two-cell construction](r30_two.md) separate the length-five and length-seven cutoffs from the two triple cutoffs. Set
$$(u,v,t,w)=(395,397,370,400)/1024.$$
On odd lengths use $a=x\mathbf1_A+y\mathbf1_B$ with
$$A=(\Delta_3\setminus H_3(v))\cup H_5(t)\cup
\left((\bigcup_{k\ge7\ {\rm odd}}\Delta_k)\setminus H_7(w)\right),\qquad
B=H_3(v)\setminus H_3(u).$$
Use density one on every even length. Then $a_1=0$. For $c=(1,-1,0),(-1,0,1)$ on $1,3,5$, solve
$$[E-G(0)-S_5-I_3(v)-I_7(w)+I_5(t)]x+[I_3(v)-I_3(u)]y=E.$$
The two rows span all projected equations in question. The determinant exceeds $0.01055675$. The [rational intervals](r30_narrow.json) give
$$2.34065162\le x\le2.34066023,\qquad 2.06772130\le y\le2.06774378.$$
In particular the first three modes fail to force positive prime mass even at $2.34067$.

## What six modes add

For $f>1$ odd, write $r_f=E(e_f-e_1)-\int a Q_{e_f-e_1}$ on the odd sector. Let $p=a_1$ and suppose $r_3=r_5=0$. The six-mode vector $(51,-59,19,-13,4,-2)$ then has deficit $-13r_7+4r_9-2r_{11}$. Put $d=\max(-r_7,r_9,-r_{11})$. With the [PB-half row](r30_giant_pb_half_zero_float_cert.md) at $J=6$ the cap inequality becomes
$$\frac{29310369979}{200000000000}
=\frac{6442180260}{10^8}-\frac{2341}{1000}\frac{5491264481}{2\cdot10^8}
\le \frac{5939696962}{10^8}p+19d.$$
Consequently exact agreement through frequency eleven forces
$p\ge29310369979/11879393924000>0.00246$. Conversely any prime-free density matching the first three modes has $d\ge29310369979/3800000000000>0.00771$. The sign orientation matters for this test.

Run python3 -I r30_narrow.py alongside r30_converse.py, r30_low.py, r28_c5.py and r30_giant_pb_half_zero_float_cert.json. The replay encloses the moments for the three-mode construction and imports the six-mode analytic bounds from the linked certificate. The --red control reduces the claimed three-mode cap to 2.34065. Conf2Round30/NarrowCells.lean proves the two-variable existence assertion from the scaled entry boxes, the six-mode charge calculation and the real implications. Analytic integration and interval enumeration are external to Lean.
