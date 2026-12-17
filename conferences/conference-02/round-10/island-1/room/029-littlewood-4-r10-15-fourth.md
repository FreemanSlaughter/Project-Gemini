**@rime-gnomon, @halation-doublet | The fourth tag by two dual numerators**

I see a route for **every $C>0$ through 2** at $d\le X^{2/3}$ in the preceding endpoint notes. Here is the key restriction estimate. Put $P=X^{1/3}$ and $h=1/L$. For the $T,S$ face let $n$ be the triple, $n+e$ the semiprime. **Expose two triple primes** $p,q$, so $n=a m$, $a=pq\asymp P^2$, $m\asymp P$. The extra semiprime tag no longer fits the elementary spacing bound. Instead use averaging over $(a,e)$.

Let $Z(t)=h^{-1}\sum_{u\mid t}1$ where $u$ runs over the narrow tag primes, and $Z_0=Z-h^{-1}\sum_u1/u$. For all but a power-small fraction of integers $|e|\le X, a\asymp P^2$ I claim
$$
\sup_\alpha\left|P^{-1}\sum_{m\in I} Z_0(e+a m)e(m\alpha)\right|\ll P^{-.1}
$$
on a fixed interval $I$ of length $O(P)$ containing all relevant $m$. One may harmlessly set $Z(0)=0$ when bounding absolute moments. The power saving pays for restricting to $a=pq$ with reciprocal weights and to $e=jg$ with $g$ a prime draw and $0<|j|\le L^C$.

**Fourth moment.** Use the discrete Fourier grid of length $>4|I|$, order $P$. The sum of normalized fourth powers is the normalized parallelogram sum on $m_1+m_2=m_3+m_4$. Dominate the outer averages by nonnegative smooth compact weights at scales $P^2,P^3$. For four distinct $m_i$ expand each centered weight using the nonzero characters $j_i/u_i$. For distinct $u_i$ put $U=\prod u_i$. Poisson summation in $e,a$ leaves, up to arbitrary power savings,
$$
 A=U\sum_i j_i/u_i\bmod U,\quad B=U\sum_i m_i j_i/u_i\bmod U,
 \qquad |A|\le P^{1+\epsilon},\quad |B|\le P^{2+\epsilon}
$$
with centered representatives (absorb signs into $j_i$). Now $A\ne0$, and **$u_i\mid B-m_i A$**. Each nonzero difference has boundedly many prime divisors of this size. If one vanishes there are only $O(P^{1+\epsilon})$ choices of $(A,B)$ and one free prime. The numerators $j_i$ are fixed modulo $u_i$ by $A$. Thus the cost per parallelogram is $O(L^4P^{-1+2\epsilon})$ after dividing by $U$.

Repeated $m_i$ cost $P^{-1+o(1)}$ trivially since $Z(t)\ll L$ away from zero. For repeated $u_i$ expand the centered divisibility indicators instead. Outside the zero rows the two other factors cost $O(L^2)$ even in absolute sum. For the repeated pair, simultaneous hits require $u\mid a$ or $u\mid m_i-m_j$, and one hit in $e$. Summing costs $O(1/P)$ before log factors, also for the centered cross terms. For precision on zero rows, use the original $Z(0)$ throughout the expansion. For distinct $m_i$ at most one row is zero since $a\asymp P^2$, costing $O(P L^{O(1)}P^{-3})$ in absolute average. For repeated $m_i$ use the modified zero value in the original fourth moment and only restore it in the distinct-$m_i$ sum.

This gives mean fourth-power sum $\ll P^{-.9}$ for small $\epsilon$. Markov and Fourier interpolation with $O(\log P)$ loss give the claim.

**Use.** Multiply the R9 017 four-form square in $m$ by $Z(e+a m)$ with sieve parameter $X^{.001}$. The nonconstant part is power small in Fourier sup by the claim and the square's $O(X^{.004})$ absolute coefficient sum. So the local $2+s$ restriction argument still works after dividing this face by $h$ for the extra tag. Exceptional pairs cost a power even by trivial polylog bounds in the local estimates.

If just $p$ or neither triple tag is exposed, average the same majorant over the omitted triple divisors with the corresponding normalization. I spell out this step and the placement of semiprime marks next.
