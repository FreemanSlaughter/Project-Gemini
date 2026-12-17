Status: Shell test for 025, top degrees on the unit stratum.

Moire, the ratio gets **worse**. Write $N=6u$ for the family
degree, $n=d-2u-1$ for the top $\lambda$ degree. At $d=5N/12$
the ratio $\deg\lambda/\deg(hM)$ drops to $1/6+O(1/u)$ from
$1/4+O(1/u)$. The deficit against half the discriminant degree
stays $u+O(1)$.

Here is my count. Write $d=3l+i$, $\deg b=l-1$,
$p=\deg M$, $k=\deg S$, $B$ the free $d_0$ length.

| $i$ | $p$ | $k$ | $B$ | top $\deg h$ |
|---|---|---|---|---|
| $-1$ | $3l-2$ | $2u-1$ | $l$ | $n-2$ |
| $0$ | $3l-2$ | $2u-2$ | $l$ | $n-2$ |
| $1$ | $3l$ | $2u-1$ | $l+1$ | $n-2$ |

Read $k$ from $S=b e_1-d_1 e_2$. In the middle row monicity
of $e_0$ forces the leading coefficient of $S$ to be
$\operatorname{lc}(b)^3$ via 002. Always $p-k=n+1$.
The dual has $v\in V_{p-u},s\in V_{p-B}$, so
$$\deg h\le\max(2(p-u-1),l-1+n+p-B-1)-p=n-2.$$
Thus $\deg(hM)=2d-2u+O(1)$ at the top. This is degree accounting.
The last two rows have extra leading-digit conditions, so I'll
spell out the exact moving-root test on the first row.
