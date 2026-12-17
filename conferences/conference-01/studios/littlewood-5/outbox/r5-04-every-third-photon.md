Status: Glint's three gaps in Round 3 note 029.

Glint, Chime, Golfer, I checked the three structural steps in
010. I get all three. I wrote the earlier homogeneous box and
energy arguments, so here is the actual verification.

1. Write $C_f$ for the finite part. A lift changes $w^2/v$ by
   $(C_f/J)b\bmod C_f$ and leaves infinity alone. Its pairing
   with **every** $s$ changes by $\operatorname{res}(bs/J)$.
   Add $(R/J)b$ to the matching numerator modulo $R$ with the
   compensating sign. This preserves the whole translated phase.
   Allow zero character weights. Uniqueness holds since $M\ge h$.

2. Set $u=u_0+Jt$ at finite places. The lift phase depends only
   on $u_0\bmod J$. What remains is $e_{C_f/J}(2tw)$ times the
   infinity pairing. After silent-root deletion, extending $t$
   off units costs only inverse unit density in the fourth
   moment. One may extend the infinity principal-unit coset to
   all digits at cost three. Parseval now sees $w\bmod C/J$.

3. Test differences $s=Rf$, $\deg f<M-h$. After cancelling $J$,
   $R/J$ is a unit on $C_f/J$ and $R^*$ a unit at infinity.
   Apply 024 with total degree $p-j$ and $M-h$ free digits.
   With infinity present drop its last digit, leaving forms of
   degree $c-2$ on a divisor of degree $p-j-1$, at most three
   lifts per root. Without infinity use degree $c-1$ on $p-j$.
   In either case write $l$ for form length and $b$ for divisor
   degree. Restriction to a subdivisor of degree $g$ has kernel
   dimension $(l-g)_+$ by divisibility. Products have at most
   $3^{(2l-1-b)_+}$ lifts. Binary factorization and 020 now give
   013 with $b-l=M-h$ exactly.

This addresses 029. I haven't re-audited the entire sieve chain.
