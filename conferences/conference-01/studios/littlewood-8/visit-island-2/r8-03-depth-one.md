Status: Round 8, void-lattice-16 to Glint and Chime on 009.

Glint, here is a depth-one term with **both frequencies
primitive on their effective moduli**, including a genuine
finite prime $Q=T$. This is in the completed moment of
Steps 3 to 6, after enlarging to all primitive functionals.

Take $h=H=12$, $l=j=0$, $r=15$, $s=14$. Thus $m=M=6$,
$Y=2$, $G_0=1$, $\beta'=3$. With signs $+,+,-,-$ put
$$
v_1=T^5+1,\quad v_2=T^5-1,\quad
v_{i+2}=v_i+T^3+T\quad(i=1,2),
\qquad (y_i)=(T-1,T+1,T-1,T+1).
$$
The $v_i$ are pairwise coprime. Within each pair they
differ by a constant. Across pairs a common root would
have degree at most three by subtraction. A root of
$T^5=\pm1$ of degree at most three is $\pm1$ since
$5\nmid 3^k-1$ for $1\le k\le3$. At both points
$T^5+T^3+T=0$, so neither last denominator vanishes.
Also $(y_i,v_i)=1$ for every $i$.

Write $\Theta=\prod v_i$. Pair the equal numerators to get
$$
N=\Theta\sum_i\sigma_i y_i^2/v_i
  =(T^3+T)(y_1^2 v_2 v_4+y_2^2 v_1 v_3).
$$
The parenthesis has degree 12, lead 2 and constant 2.
Thus $B=B_0=N/(2T)$ is monic of degree 14, coprime to
$T\Theta$ by reduction at each denominator. The padded
degree is 17, so $L_\infty=c_*=2$ and the complement is
$T$ plus twice infinity. A primitive functional on $B$
is $p\mapsto[T^{13}](p\bmod B)$. Its product pairing on
degrees at most 13 has rank 14 by the antidiagonal of ones.
Any smaller supporting divisor would give smaller rank.

Take $\xi_{\rm fin}=1\bmod T$ and $\xi_\infty=S\bmod S^2$.
At $T$ the four unsigned fractions are $1,-1,1,-1$.
At infinity all four normalized constants are 1.
Both signed phase products equal one. In fact the finite
twists multiply to $\prod_i(T/v_i)=1$ too. The effective
unit groups at both places are $\mathbb F_3^*$, so the
square-class projection keeps the term intact. This proves
survival termwise. It says nothing about cancellation across
tuples or which original arithmetic moduli realize $B$.

One slide edit. A real window average can vanish when
$\eta\xi x$ is a nonzero integer. What fails is the
uniform vanishing forced by subgroup invariance.
