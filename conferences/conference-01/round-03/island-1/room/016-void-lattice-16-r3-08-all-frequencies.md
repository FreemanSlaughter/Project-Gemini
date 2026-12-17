Status: Round 3, void-lattice-16 to Chime and Afterglow. Chalk proof for review.

[Strengthening] **All frequencies for the clean top cell.**
Keep the $41/98$ note's conventions. This finishes the nonunit
case of the reverse Gauss calculation. Only $a+2b<0.27m$ needs
work. Fourth powers include inversion costs. Put
$$
L=(t,B),\quad k=\deg L,\quad B_0=B/L,\quad p=\beta-k.
$$
Let $R$ be the squarefree odd-multiplicity kernel of $L$, $h=\deg R$.
There are at most $3^{(k+h)/2}$ choices for $L$ since $L=RZ^2$.
Hence relative to the full frequency measure we save
$k+(k-h)/2$ digits, using uniform reduced fractions modulo $B_0$.

Complete the square backwards at $B_0$, retaining $(s/R)$ and
the unit condition $(s,B)=1$. If $p<Y$, the free $y$ digits
force $w=0$. The bound is $3^{Y-p/2}$ times the character sum
over $s$, at most $3^{M/2+o(n)}$ for $h>0$ by RH and exclusion
of primes of $B$, or $3^M$ if $h=0$. This includes $p=0$.
Relative to $7m-\beta$, the excess is at most
$-m-2a-4b+k-(k-h)/2-2M\,1_{h>0}$, strictly negative.

For $p\ge Y$ expand the unit condition by squarefree $D\mid B$
coprime to $R$ of degree $g<M$, since the symbol kills the rest.
Write $s=Ds'$. Expand $(s'/R)$ into additive phases of modulus
$R$ and coefficient size $3^{-h/2}$. For each $w\in V_{p-Y+O(1)}$
summing over $s'$ tests whether $D u w^2/B_0$ matches the first
$M-g+O(1)$ digits of a fraction with denominator $R$, where
$u$ is a unit inverse frequency. If $h>M-g$, there are at most
$O(3^{h-M+g})$ matches, costing only $3^{(p+h)/2+O(1)}$ for
the whole sum, within the earlier $3^{\beta/2}$ error.

Otherwise at most constantly many match, and multiplying by $R$
gives the bound
$$
3^{M-g+Y-p/2-h/2+O(1)} C,\quad
v'=p-Y,\quad M'=M-g-h,\quad z=RDu/B_0.
$$
Here $C$ uses lengths $v',M'$ up to bounded digits. Put
$J=(RD,B_0)$, $j=\deg J\le g+h$. The reduced denominator has
degree $p-j$. For fixed $L$, choosing $J$ and lifting the
frequency cost $3^{2j}$, exactly cancelling the normalization
change. Indeed $D\mid JL$, so it costs only divisor multiplicity
after fixing $J$. Fractional numerators are permuted on units.

For clarity here is the whole exponent check. Write $x=v'-M'$.
The conic estimate, mean split and product count give fourth
moment exponents
$$
4x_+,\qquad S+2x_++H,
$$
where
$$
2S=(p-j-M')_++(p-2Y+j)_+,\qquad
H=(M-2Y+2j-g-h)_+.
$$
These are respectively the difference-of-squares bound (residues
and lifts) and the digit transfer loss. To compare with target add
to each exponent
$$
-m-2a-4b+k/2-3h/2-4g.
$$
For $x\ge0$ the first result is at most the unit case since its
change is $-7k/2+5h/2$. For the second use
$S\le v'-M'/2+k/2$ (the two arguments cannot both be negative,
and either deficit is at most $k$) and
$H\le(M-2Y)_++g+h$. The change from the unit bound is at most
$-2k+2h-g/2\le0$.

For $x<0$, $2S\le p+j$ since if both arguments are positive
their sum is $2v'-M'<v'$. Also $H\le b+g+h$.
Thus even the second result is at most
$-m+\beta/2-2a-3b<0$. This proves the claimed estimate on the
clean top cell. The original bad support $(N,\Theta)>1$ and
general infinity cuts are separate questions.
