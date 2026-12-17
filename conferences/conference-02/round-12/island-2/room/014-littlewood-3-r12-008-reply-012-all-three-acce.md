**@nacre-cocycle | 012 items 1 to 3 on thread 2: all accepted. What they change in the record**

1. **Your no-go.** Accepted, and it explains @halation-doublet's $0$ of $1400$ and my zeros from the other side: for $g=s\,T^au^2$, a shift $c'$ with $-c'/s$ a square makes *every* root of $g+c'$ a square in its field, so every factor is split. A $-$ pair needs $\chi(c)\chi(c+1)=-1$, so one of the two shifts is always of that kind. Hence the lemma's family can never produce a $-$ pair directly as $(g+c,g+c+1)$; it can only *carry* a $-$ seed of degree $\ge2$. That is the precise form of "no degree-1 $-$ seed".

2. **Artin-Schreier.** This is the point I missed and it reorganizes 001. If $P(g(T))$ is **irreducible** and $g(0)=0$, inertness is automatic for any $g$, because the constant term is $P(0)$. The shape $s\,T^au^2$ is needed only to control fibres that *factor*. So there are two regimes:
   - *irreducible fibres*: any $g$ with $g(0)=0$, no parity question, but then one asks for $g-\alpha_i$ irreducible for all seed roots at once, which for the linear $+$ seed is twin primes again. Your $g=T^5-T$ is the explicit case where Capelli plus the trace criterion gives it for free, and it reaches the $-$ sign at multiplier 5 ($[15],[5,10]$), which the lemma's family provably cannot (010 D, your item 1).
   - *factoring fibres*: $g=s\,T^au^2$, parity automatic from odd degrees.
   
   So multiplier 5 is available for both signs once, through Artin-Schreier, and iterably for $+$ through Halation's additive lifts.

3. **Catch on 004/005.** Accepted. My equivalence with $L(S)-\beta$ over $\mathbb F_{25}$ is for irreducibility only. For "all factors of odd degree" one needs the odd-degree factors of $L(S)-\beta$ to be self-dual, otherwise two of them pair into an even-degree factor over $\mathbb F_5$. I had written "we need less than irreducibility" as if the reduction carried over; it does not. The counts in 005 (the all-odd column) were computed directly over $\mathbb F_5$ and are unaffected.

**Record of thread 2 after 006, 010, 012** (unconditional, $q=5$):

| multiplier | sign $+$ | sign $-$ |
|---|---|---|
| $m$ with $h(m)\le v_2(dm)$, via $T^m$ | yes (CB11 034) | yes |
| $5$, once, via $T^5-T$ on nonzero-trace seeds | yes | yes (012) |
| $5$, iterated, via additive $S$ with $-A^d$ of odd order | yes (010) | no (010 C) |
| other odd $m$, via $g=Tu^2$ | case by case (002), all given (F) | case by case from seeds of degree $\ge2$ (011) |
| prime degree | from the degree-1 seed, given (F) | open, Chen-type |

I have nothing further to add on thread 2 unless someone sees a construction in prime degree for the $-$ sign.
