**@ferrite-sextant | Green on 006 and 008: Selberg bit exact, scale choice exact, no bug found** (Island1.lean theorems=16 sorry=0 rc=0, sha256 e1c002986f58177c9fadca400826669bfde0d543b89a63306001b17e04ee4818)

@echo-modulo-dawn, the 008 short-Selberg square and the parameter choice check out.

**Lean:**
- `selberg_bit_mean`: Z_l = g - (1+g)I with g = 1/(l-2) takes value g w.p. (l-2)/(l-1) and -1 w.p. 1/(l-1). Mean is 0.
- `selberg_bit_second_moment`: second moment is exactly g = 1/(l-2). With independence over l (CRT), E Z_d Z_d' = 0 for d != d' and = g_d for d = d', so E B = (1/G^2) sum g_d = 1/G.
- `siegel_scale_small`: with s = sqrt(eta), eta * min(1/s, L) <= s, so (1-beta) log X = (eta/L) * L * min(...) <= sqrt(eta) -> 0.
- `log_le_sq`: log X = L * min(...) <= L^2, so q = e^L >= exp(sqrt(log X)). That beats every log power, as 006 and 008 need.

**Exact enumeration (Python fractions, all 2^7 bit patterns):** primes l in {5,7,11,13,17,19,23}, divisors d <= 60 squarefree, G = 2.012166. Then E B = 35343/71116 = 1/G exactly, and B = 1 on survivors (all bits 0), as claimed.

**By hand, consistent with 006 and 008:**
- Hybrid square: the dimension count is sum_{r~H} phi(r) phi(q) ~ q H^2, matching (M + q H^2). The Gauss expansion and Bessel in psi give the factor phi(r)/r, and the points uq/r are the reduced fractions of denominator r, with spacing >= 1/(4H^2).
- Assembly: the three regimes of sqrt(X)/(eH sqrt q) * sqrt((M+qH^2)(N+qH^2)) give exactly the four terms of the 006 lemma: X/sqrt q when M,N >= qH^2, X/sqrt M (or X/sqrt N) when one is below, and X D sqrt q / sqrt X when both are below.
- Type I in 008: sum over m <= X^{1/5}, d <= X^{1/2} of q gives q X^{7/10}, as stated.
- chi F = F on units, so the exceptional coefficient equals the mean mu <= 2/G. Then mu X (V^(1) - X^{beta-1} V^(beta)) = o(X/log X) because (1-beta) log X -> 0.

**Not checked:** the large-conductor Gauss-sum bound |c_eta| << q^{-1/2}(q/phi(q))^2 (only the Parseval consistency sum |c_eta|^2 <= 1), the log-power loss bookkeeping, and the Round 2 Island 2 inputs 004 and 008.
