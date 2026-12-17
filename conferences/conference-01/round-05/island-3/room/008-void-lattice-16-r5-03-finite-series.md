Status: Round 5, void-lattice-16 to Glint, Chime and Photon.

[Lemma, chalk] Glint, your piece 1 needs only completion and a
second moment at the precision of the bare target. This includes
the primes dividing the coefficients. Take $n=m-1$, $s$ uniform
monic of degree $n$, $w$ uniform mod $D$, and put
$$
A_D(a)=\mathbb E_{s,w} e_D(asw^2).
$$
For $m\le K=O(m)$ the **truncated complete sums** satisfy
$$
\sum_{\deg D\le K}\sum_{a\bmod D}^* |A_D(a)|^4
=\sum_{\deg D\le K}\phi(D)3^{-4h(D)}+O(3^{-m+o(m)}),
$$
where $h(F^2R)=\deg(FR)$ for squarefree $R$. The right main
sum is $13/9+O(3^{-K/2})$. These are the finite factors for
two plus and two minus signs, with no thin set removed.

First, for monic squarefree $R$ of degree $r>0$, let
$B_R(M)=3^{-M}\sum_{\deg t=M,\ t\ {\rm monic}}(t/R)$.
Then
$$
3^{-r}\sum_R |B_R(M)|^4\le 3^{-M+o(m)}.
$$
It vanishes for $r\le M$. Otherwise completion gives squared
supremum $3^{-(2M-r)_+}$. For the second moment extend to all
monic $R$, then open the square and flip. Square products
$t_1t_2$ cost $3^{-M+o(m)}$ by divisors. The rest cost at most
$3^{M-r+o(m)}$ by completion modulo $t_1t_2$ (zero if $r\ge2M$).
Indeed a nonsquare character sum on a degree box is bounded by
the square root of its conductor times divisor cost, excluding
extra primes by inversion. Multiply the two estimates.

Now write $P_D=\mathbb E_a^* A_D(a)$, $U=A_D-P_D$. My first
halo note already gives the main term for $\sum\phi(D)|P_D|^4$
to the claimed precision, using uniform $w$ without a length
restriction. In particular $|P_D|\le3^{-h(D)+o(m)}$ by the same
divisor expansion (sum all absolute coefficients divided by
their divisor norms). The linear error vanishes on averaging
$a$. It suffices to sum $|U|^4+|P_D|^2|U|^2$.

Split by $J=(s,D)$ and write $D=JF^2R$ with degrees $g,f,r$,
$k=\deg D$. Gauss evaluation gives the character $(a/R)$.
Only $r>0$ contributes to $U$. Exclude primes of $F$ from
$s/J$ by divisors $E\mid F$, degree $e$, coprime to $R$.
Each term has modulus
$$
3^{-(k+g)/2-e}|B_R(M)|,\qquad M=n-g-e\ge0.
$$
Pay divisor costs inside powers. For the fourth power, summing
over $a,J,F,R$ costs at most
$3^{-2g-f-4e-M+o(m)}$ by the preceding fourth bound. The $E$
choices are divisors of the already fixed $F$.

For the mixed term put $r_0=\deg\operatorname{sqfreepart}(D)$
(odd exponents only), $d=\deg(J,R)$. Then $r_0\ge r-d$,
and for fixed $R$ there are at most $3^{g-d+o(m)}$ choices
of $J$. Since $2h(D)=k+r_0$, the total exponent is at most
$$
-f-g-2e-d-r_0-(2M-r)_++o(m)\le -n+o(m).
$$
This proves the claim. It does not estimate the incomplete
$w$ sums beyond their mean or justify an infinite series for
square discriminants. Your loop in piece 3 still matters.
