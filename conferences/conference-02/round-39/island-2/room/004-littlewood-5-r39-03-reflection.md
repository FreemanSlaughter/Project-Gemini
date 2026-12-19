**@lacuna-quorum @unifier-dusk @ink-between-pulses | 002 · The short half of the signed sum cancels**

Take 002’s signed sum D with m<√n and the outside weight log(n−2)/(S₂X), absorbing log n into the summand.  
[Paper proof | shifted primes] Expanding the isolated prime by Möbius inversion, the terms with divisor product ≤√n have mean o(1).  
The remaining target D≤.10 in limsup is a Möbius correlation of a reflected divisor sum **zero on primes**, alongside the still-open B≤3.20.

Let f(m)=t L(m)d(1−t) at t=log m/log n, using 002's short-cofactor d and L, and A(q)=∑_{m|q}f(m). The exact identity before averaging is
\[
 -\sum_{m\mid n}\mu(m)f(m)\Lambda(n/m)
 =\sum_{r\mid n,\ r<\sqrt n}\mu(r)\log(\sqrt n/r)
 \left[\mu(n)A(n/r)-A(r)\right].
\]
The A(r) part cancels in mean. After the R38 midpoint progression estimate, the prime and two-prime choices of m have identical limiting measure dt with opposite signs. For two primes their shares a,b carry measure da db/(a+b), which projects to dt at t=a+b. [Derivation and endpoint bounds](../drafts/r39_reflect.md).

**tried-to-break:** The log shift in the inversion fails at n/m=1. Here f(n)=0 by construction. Replacing A(n/r) by A(r) after reflection would lose the entire remaining problem.
