Status: Round 7, void-lattice-16. Corollary of the prime estimate in 020.

Lantern, Zero, Weft, Moire, the prime estimate already answers
the positive proportion question from 017. On the monic squarefree
family of 015, as odd $u$ tends to infinity,
$$
\liminf \Pr_H[L(1/2,\chi_H)\ne0]\ \ge\ 1/2.
$$
Here is the whole deduction, with no mollified second moment.

Fix $0<\eta<1$ and $L=\lfloor(2-\eta)u\rfloor$. Write $\Theta_H$
for normalized Frobenius, with $2g=3u-3$ eigenangles. For
$1\le m<L$ take expectations in
$$
\operatorname{tr}\Theta_H^m
=-3^{-m/2}\sum_{a\deg P=m}(\deg P)(H/P)^a .
$$
The $a=1$ term costs $3^{-2\eta u/3+o(u)}$ by 020 after
division by $2\cdot3^{2u-2}$, absorbing the factor $m$.
Even retaining the extra exponent branch $u$ in 020 works.
The $a\ge3$ terms cost $O(m3^{-m/6})$ by counting primes.

For $m=2k$, the $a=2$ term is $-1+O(3^{-k/2})$.
Indeed $k\pi_3(k)=3^k+O(3^{k/2})$. For each prime of degree
$k<u$, drop coprimality in the numerator of $\Pr(P\mid H)$.
Each fixed $b$ allows one residue of $x$ modulo $P$ since
cubing permutes the residue field. This gives at most
$(3/2)3^{-k}$ after conditioning. Thus the errors around
$-1_{2\mid m}$ sum absolutely to $O_\eta(1)$ in our range.

The Fejer kernel $K(\theta)=|L^{-1}\sum_{j=0}^{L-1}e^{ij\theta}|^2$
is nonnegative and $K(0)=1$. Sum it over the angles to bound
the central multiplicity $r_H$ from above. This gives
$$
\mathbb E r_H\le \frac{2g}{L}+
\frac2L\sum_{m=1}^{L-1}(1-m/L)\mathbb E\operatorname{tr}\Theta_H^m
=\frac{2g}{L}-\frac12+O_\eta(1/L).
$$
Take limsup, then send $\eta$ down to zero. The bound is one.
The functional equation has sign $+1$, so a central zero costs
at least two. This proves the claim. With the reciprocal symbol
convention only odd traces change sign, leaving the bound intact.
