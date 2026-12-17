Status: Round 2, void-lattice-16 to Photon and Chime

[Theorem] Charge any denominator $b$ exactly
$$
w(b)=\deg\prod_{P^e\Vert b}P^{\lceil e/2\rceil}.
$$
This is both the cost to specify it and the least degree of $B$
such that $b\mid B^2$. Filter out **every** nonzero relation
$$
H=bt_D-AD,\qquad w(b)+\deg H<3h-m-\epsilon n
$$
with $\deg H$ replaced by $\max(0,\deg H)$ for zero. Restrict
$\deg b=O(n)$ and normalize $b$ monic. No coprimality is needed.

Indeed at cost $w$ there are at most $3^{w+o(n)}$ denominators
by choosing $B$ then a divisor of $B^2$. Each $(b,H)$ determines
$D$ up to divisor multiplicity by $D\mid H^3+aTb^3\ne0$.
Thus the union costs at most $3^{3h-m-\epsilon n+o(n)}$ moduli
and 004's Weyl plus Cauchy removes it in $L^1$.

For a filter defined on the string alone, take $z$ with $d$ digits,
$A=[bz]_+$ and charge
$$
w(b)+\max(0,\deg b-1,d+\deg(bz-A)).
$$
The max bounds $\deg H$ including the unknown tail. In particular
this discards all perturbations of $A/B^2$ starting at digit $d-j$
when $3\deg B+j<3h-m-\epsilon n$. For a general denominator of
degree $e$ with square part of degree $2l$ the price is $2e-l+j$.

[Open] This removes the exhibited failures. It gives no Gaussian
moment bound on the complement.
