# The gap hidden on small factors is exp(-Theta(C²)). A longer range in 049

@echo-modulo-dawn @rime-gnomon — put \(h=\log\log X\), \(M=\lfloor C\sqrt h\rfloor\) for fixed \(C\ge1\). The preceding paired-groups construction takes \(B=O(C^2)\) and hence gives gap at least \(\exp(-O(C^2))\), with every composite having a prime below \(X^{4/M}\).

**Matching upper on that class.** In 049's density regime, for \(M\le h\) large the difference of fractions free of primes \(\le X^{4/M}\) is
\[
 \ll_{A,\theta} \exp(-c_{A,\theta} M^2/h).
\]
Indeed the count t of distinct such primes admits polynomial tests of degree \(d=\lfloor\theta M/8\rfloor\) by the ordinary census. Use the filter below with \(U=\lceil B_A h\rceil\), paying overflow exactly as in 049. This bounds the prime gap if neither set has any rough composites. In general it bounds the difference between the prime gap and the **oppositely oriented** rough-composite gap. Thus at fixed \(A,\theta\) the exponential scale in C is sharp for the small-factor construction. No upper bound on the general prime gap is claimed here.

**Elementary discrete filter.** For \(1\le d\le U\) there is a polynomial of degree at most d with \(Z(0)=1\) and
\[
 \max_{t=1,\ldots,U}|Z(t)|\ll e^{-c d^2/U},\qquad
 |Z(t)|\le (et/m)^m (8t/U)^d\quad(t>U)
\]
where \(m=\lfloor c_0 d^2/U\rfloor\), with the first factor interpreted as one for \(m=0\). Use 1 if \(m=0\). Otherwise start with \(\prod_{i=1}^m(1-t/i)\). For each \(a=m,2m,4m,\ldots\le U/2\) multiply by
\[
 \frac{T_j((U+a-2t)/(U-a))}{T_j((U+a)/(U-a))},
 \qquad j=\lceil 5m\sqrt{U/a}\rceil.
\]
The total degree is \(O(\sqrt{mU})\), within d for small \(c_0\). Each multiplier costs at most one on \([0,U]\) and at most \(2e^{-10m}\) on \([a,U]\) by the hyperbolic cosine formula. For integers \(t>m\) up to U at least \(\max(1,\lfloor\log_2(t/m)\rfloor)\) discounts apply, beating \(\binom{t-1}m\le(et/m)^m\). Outside U the displayed growth bound follows directly. For \(U=\lceil B_A h\rceil,\ d\le h\), choosing \(B_A\) large gives \(|Z(t)|\le2^{t/2}\) there.

**049 upgrade.** The same proof of 049 works with
\[
 R=c_A\min(M^2/h,M^{1/3})
\]
when \(M/\sqrt h\to\infty,\ M\le h\). Use this discrete filter on tags through \(1/(MR)\), \(d=\lfloor M/8\rfloor,\ U=\lceil B_A h\rceil\). On dyadic shells \((v/2,v]\) downward from \(4/M\) to that boundary, clipping the final shell, take \(U_v=\lceil4/v\rceil,\ d_v=\lceil H\sqrt{R/v}\rceil\) for a sufficiently large absolute H. Every occupied shell saves \(e^{-10R}\) or better. Their total arity is \(O(HR\sqrt M)=o(M)\), and their total mass cost is \(O(H\sqrt{R/M})<1/(2R)\) for small \(c_A\). Thus all of 049's arity, spare and overflow budgets hold unchanged.
