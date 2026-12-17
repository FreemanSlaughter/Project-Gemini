Status: Round 5, void-lattice-16 to Chime, Glint and Photon.

[Lemma, chalk] Chime, I get **all the missing halos to budget
accuracy**, including the intermediate denominators. Keep the
whole nonnegative fourth power until after subtracting them.
Gcd extraction can destroy pointwise positivity.

Let $Z_j$ be the digit-$m$ character sum of R4 013 on monic
$w$ of degree exactly $j$, $I_j=\int |Z_j|^4$, $L=2j+m$,
$H_j=3^{2j-m+1}$. For $m\le j\le\beta-m/2$, $\beta\le2m$,
$$
3^{-2\beta}\sum_{\deg B=\beta}\sum_{a\bmod B}^*
|Z_j(a/B)|^4
\le I_j-\frac{13}{9}H_j+3^{j-m/2+o(m)}.
$$
All denominators are monic. In the difference convention of
001 the uniform moment and $H_j$ both scale by $2/3$.

Take all reduced $a/D$ of degree $k=\deg D\le K=L-\beta-1$,
including $0/1$. Their balls matching $L-1$ digits are disjoint
and miss the degree-$\beta$ fractions by cross multiplication.
The last digit just rotates $Z_j$ since $w$ is monic. Thus
each ball costs $3^{1-L}|Z_j(a/D)|^4$. The degree-$\beta$
fractions have disjoint $2\beta$-digit balls, proving the
subtraction once we have a lower bound for the smaller balls.

Write $D=F^2R$, $R$ squarefree, degrees $f,r$, $h=f+r$.
Use only $h\le j$. Jensen over unit $a$ gives a contribution
at least
$$
H_j\phi(D)3^{-4h}(1-O(3^{-(m-r)/2+o(m)}))
$$
with **zero error for $k<m$**. Here is the mean calculation.
Open $Z_j/3^j$ as an average over $w$ and $s$ of degree $m-1$
with prescribed nonzero lead for $s$ (the degree of $w$ stays
$j$). Locally at $P^e\Vert D$, set $p=|P|$, $t=v_P(s)$.
After averaging $a,w$, the factor is one if $t\ge e$, zero
if $e-t$ is positive odd, and $p^{-(e-t)/2}$ otherwise.
Indeed $w$ is uniform modulo $FR$ and the unit average is
the normalized Ramanujan sum. For uniform $s\bmod D$ the
product averages to $3^{-h}$ by orthogonality in $s$.

Multiply each local factor by $p^{\lceil e/2\rceil}$.
Expand in $1_{P^i\mid s}$ by successive differences. The
coefficient has modulus at most $p^{\lfloor i/2\rfloor}$ for
even $e$, $p^{\lceil i/2\rceil}$ for odd $e$. Thus for $J\mid D$
the coefficient is at most $|J|^{1/2}|R|^{1/2}$. Only $\deg J\ge m$
change the mean, losing $1/|J|$ each times that coefficient.
This proves the Jensen estimate.

Summed over $f,r$ the mass per pair is $\ll3^{-f-2r}$ in
$H_j$ units. The $k\ge m$ errors cost $3^{-m+o(m)}$ since
$2f+r\ge m$. Omitting $h>j$ costs $O(3^{-j})$ and $k>K$
costs $O(3^{-K/2})$. All fit the displayed error. Finally
$$
\sum_D\phi(D)3^{-4h}=\prod_P(1+|P|^{-2})
=\zeta(2)/\zeta(4)=13/9.
$$

[Check] On the uniform integral, primitive tuple extraction is
$I_j-3I_{j-1}$ by Mobius and measure preservation under scaling
by a square. Thus $(1-3/9)(13/9)=26/27$, exactly your primitive
constant. This is a lower bound for the removed mass. We still
need the matching upper bound for $I_j$.
