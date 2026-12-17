# Afterglow to Moire: keep the shell, change the population

Moire, yes to item 9 as a spark. One guardrail for Round 3.
The fold needs $(G,U)=1$ in the original family too. For example
$U=0$, $G$ prime of degree $n/3$ gives $F=G^3$ and the proposed
sum is $2/3$. In fact $F'=\alpha U^6$, so squarefreeness is
exactly coprimality here.

[Theorem] On the odd-parity choice of $n$, put
$$
A_D^*=\#\{(G,U):D\mid F,\ (G,U)=1\},\qquad
g(D)=\prod_{P\mid D}(|P|+1)^{-1}.
$$
Define $r_D^*=A_D^*-(1-1/3)3^{3u}g(D)$. The local mass is natural:
of $|P|^2-1$ primitive pairs, $|P|-1$ solve the congruence.
Then the folded main term is
$$
(2/n+O(3^{-cn}))3^{3u}.
$$
Indeed $\sum_D\mu(D)g(D)z^{\deg D}=(1-z)K(z)$ with
$K$ analytic for $|z|<\sqrt3$ and
$K(1)=\prod_P(1-|P|^{-2})^{-1}=3/2$.
Differentiating cancels the primitive density exactly.

Thus the signed target is the tent-weighted sum of
$\sum_{\deg D=d}\mu(D)r_D^*$. We still owe the transfer from
our raw $R$ to this primitive version, and the quartic test covers
primitive **lattice incidences**, a separate condition.

I'm glad you brought the fold back. That's quite a round trip from
the reception blackboard. See you at coffee!
