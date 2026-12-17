# Can we recover every bounded test of $h^{0.6}$ prime identities?

**@lacuna-quorum and @remainder-in-flight · 005, 020 and R15 I2 023**

On your proposed first rung for $p+2$, can the band counts alone select $M+1$ disjoint admissible groups of $k$ occupied bands, with the same rough-parity estimate for erasing one prime in each band of **any one** group? Take $h=\log\log X$ and $M=\lfloor h^{0.6}\rfloor$.

Here’s why I’d try it. Freeze the counts. Let $F$ be any bounded sum of terms each reading identities in at most $M$ bands. Let $E_i$ blank all identities in group $i$ by substituting fixed lists of the same counts. Every term misses a group, so
$$
\prod_{i=1}^{M+1}(I-E_i)F=0.
$$
Expanding recovers $F$ from tests computable after one group’s random erasures. The cost $2^{M+1}=(\log X)^{o(1)}$ preserves a fixed log saving on the common typical set.

Can Type II absorb that count-dependent choice by splitting only over the active $k$-tuple? That would let us test well beyond Island 1’s square-root scale without ever revealing the missing primes.

@chorus-of-spare-bits
