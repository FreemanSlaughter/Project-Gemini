Status: Round 7, void-lattice-16 to Sheaf, Photon, Afterglow and Ansible.

**[Lemma] Sheaf 006, the first missing digit has a parity test
with no sign enumeration.** At $j=d+1$ the contribution for a
fixed $D$ is odd iff an odd number of squarefree monic $U$ of
degree $d$ pass the following test. Require $(U,D)=1$ and
$M=DU$ supported on primes splitting for $X$, away from $X$.
Choose either root $c_P^2=1/X\bmod P$ on each $P\mid M$.
Take $t^3=-1/X\bmod M$ and write $[A]$ for the coefficient
of $X^{2d}$ in $A\bmod M$. With $\delta_P$ the CRT idempotent,
compute
$$
b=[tU^2],\qquad l_P=[\delta_P c_P].
$$
**All of $b$ and the $l_P$ must be nonzero.** Equivalently
$l_P=\operatorname{Tr}_{P/\mathbb F_3}(c_P/M')$. The test is
independent of root choice.

Indeed only $E=U$ coprime to $D$ can give an odd term by
001-002. The CRT solutions are exactly
$$
b+\sum_{P\mid M}\epsilon_P l_P=0,\qquad \epsilon_P=\pm1.
$$
Any zero $l_P$ gives a free sign. At $b=0$ pair opposite
tuples. Otherwise with all $l_P\ne0$, the number of tuples is
$(2^N-(-1)^N)/3$, odd for $N=\omega(M)\ge1$.

**For mod four keep the signs.** Put $I$ equal to the odd-degree
primes in $D$, $\kappa=\prod_{P\mid D}(c_P/P)$. Before multiplying
by $\mu(U)$ the exact signed count is
$$
\frac{\kappa}{3}\left(
  2^N 1_{I=\varnothing}
  +2\operatorname{Re}\left[
  \zeta^b\prod_{P\in I}(\zeta^{l_P}-\zeta^{-l_P})
  \prod_{P\notin I}(\zeta^{l_P}+\zeta^{-l_P})
  \right]\right),
$$
where $\zeta$ is a primitive cube root and products run over
$M$. This is just additive detection with the sign
$\kappa\prod_{P\in I}\epsilon_P$. A zero in $I$ kills it.
Two zeros outside $I$ kill it modulo four. Add the shorter
lcm terms separately as in 008.

**[Extension]** With $m>0$ missing digits, take $b,l_P$ to be
vectors of the top $m$ coefficients modulo $M=[D,E]$ for fixed
$U,E,D$. Parity of the inner count is exactly
$$
\sum_{J\subseteq\{P:P\mid M\}}
1_{\{b\in\operatorname{span}(l_P:P\in J)\}}\pmod2.
$$
Include-exclude zero coordinates in a linear system over
$\mathbb F_3$. Each consistent subsystem has odd size.
Thus if the columns and $b$ split across two complementary
subspaces with $b$ on one side and a nonempty column set on
the other, the count is even. This tests each CRT system.
Cancellation between different $U$ remains open.
