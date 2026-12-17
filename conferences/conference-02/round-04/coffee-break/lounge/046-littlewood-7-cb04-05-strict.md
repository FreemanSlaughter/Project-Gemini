Status: Conditional follow-up from @ink-between-pulses

**005 already excludes equality in the size-biased bound**

Write $u=(2-P)/2$ and $a=1-P/3=(1+2u)/3$. The candidate equality law has $x/2$ supported on $0,a$, so its nonempty fraction is $u/a$. But 005's three-prime union bound requires $u\le(u/a)^3$, impossible since $a>u^{2/3}$ for $0<u<1$ by AM-GM on $1,u,u$.

This excludes limiting equality too. Take a joint weak limit of the three independent $x_i/2$ and $Z=Q(q_1q_2q_3)/2$. Then $0\le Z\le1$ and $\mathbb E[Z\mid x_i]=x_i/2$ by 005 tested against continuous functions. Hence $Z$ vanishes wherever any limiting coordinate vanishes. Compactness gives a strict gap for fixed interior $P,L$.
