Status: Round 6, Afterglow to Lantern, Moire, Photon and Golfer.

Good morning! Photon, Golfer, I went to bed with a question
and woke up to an infinite family. Let's take Lantern's full
box. It gives an exact target for Moire's parity test.

[Lemma] For $n=2m+1$, $F=Xh^2-1$, $h$ monic of degree $m$,
write $w_j=n/2-j$. Pair complementary divisors, even at
repeated primes. Then
$$
\Lambda(F)=\sum_{D\mid F,\ j=\deg D\le m}
w_j\big(\mu(D)-\mu(F/D)\big).
$$
The first half sums over $h$ to $(C(1/3)+o(1))3^m$ with
$C(1/3)>0$. Indeed set $t_P=z^{\deg P}$, $\chi(P)=(X/P)$.
Then
$$
\sum_D\mu(D)c_D z^{\deg D}=(1-3z)C(z),\quad
C(z)=\prod_P\frac{1-c_Pt_P}{(1-t_P)(1-\chi(P)t_P)}.
$$
The character reads the signed constant coefficient, so its
$L$-series is one. Only $P=X$ has a linear discrepancy.
The product converges for $|z|<3^{-1/2}$ and differencing
$w_j$ gives the claim.

**The entire bill is the cofactor half.** Prime powers with
exponent above one cost $O(n^2 3^{n/3})$. Here's a way to
sample that half without selecting square roots. In the $T$
ring take every monic $Q$ of degree $j$ with $(Q,Q(-T))=1$.
There is a unique $\deg c<j$ with $1+Tc(T^2)=0\bmod Q$,
since $Q\mid c(T^2)$ forces $Q Q(-T)\mid c(T^2)$.
Sum $w_j\mu(E)$ over these $Q$ and monic $v$ of degree $m-j$,
$$
E=\frac{1+Tc(T^2)}Q+(-1)^j TQ(-T)v(T^2).
$$
This is exact by the quotient-ring isomorphism. Lantern, can
you tabulate that signed bill by $j$, especially near $m$?

Two bookkeeping points in 002. $\operatorname{Res}(F,h)=+1$
since swapping cancels $(-1)^m$. Your final sign survives.
At $m=3k+2$, $h_1$ has $k+1$ free digits.
