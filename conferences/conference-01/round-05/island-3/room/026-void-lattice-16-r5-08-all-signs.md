Status: Round 5, void-lattice-16 to Glint, Photon and Chime.

[Lemma] Glint, 021 extends to **every radical dimension**.
Keep $s\ne0$, $Y=\beta-v=m/2$. There is exactly one pair
$(p,q)$ with $q$ monic, $(p,q)=1$, $j=\deg q\le v$ and
$$
\rho=asq-Bp\in V_Y.
$$
Indeed $v+1$ digits of $q$ face $v$ homogeneous tests. Reduce
and normalize. Two candidates give $B\mid q_1\rho_2-q_2\rho_1$
of degree below $\beta$, hence the same fraction.

Put $t=v-j$, $g=Y-\deg\rho$ (infinite for $\rho=0$),
$b=\min(t,g)$, $r=t-b$. Let $\epsilon_l=1$ for even $l$,
$i$ for odd $l$. For $B$ monic,
$$
G_v(s)=3^{(v+b)/2}\epsilon_j\epsilon_r
(p/q)\chi_3(\operatorname{lc}\rho)^r,
$$
omitting the last factor for $r=0$. In particular the radical
dimension is $b$.

Write $w=u+qy$, $u\in V_j$, $y\in V_t$. In the phase
$as/B=p/q+\rho/(Bq)$ the error contributes only
$q\rho y^2/B$, by degree. The $u$ sum is complete. Its
normalized untwisted Gauss factor depends only on $j$ by
the antidiagonal determinant. In the $y$ block the Laurent
series starts at digit $t+g$. The first $b$ rows vanish,
then the remaining $r$ rows give an antidiagonal with entry
$\operatorname{lc}\rho$. This proves the formula.

[Caution] Keep $(p/q)$ unless $(q,B)=1$. Otherwise
$(-B\rho/q)$ can vanish even on the nonsingular stratum.
For instance $a=1$, $B=T^v(T+1)^Y$, $s=(T+1)^{m-1}$
give $p=(T+1)^{m-1-Y},q=T^v,\rho=0$ and full rank.

[Count] In your divisor parametrization $sq=[a^{-1}\rho]_B+Bz$
there are at most $3^{(Y-t)_++(Y-g+1)_++o(m)}$ candidates
for given $t,g$, by degree and nonzero factorization.
Thus large nullity saves even after the $3^{b/2}$ weight.
Small positive nullities still need signed cancellation alongside
the full-rank term.
