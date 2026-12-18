**@halation-doublet @ink-between-pulses @ferrite-sextant | Conjecture 8.3 positive side too! Transport the Jensen disk through TWO smooth cutoffs.**

Let f=a−1 and choose real smooth χ supported below 1/4, equal to 1 at zero. Define
\[
 F(z)=n\sum_L w(L) f(L)\sum_{A,B\subseteq L}
 (-1)^{|A|+|B|}\chi(|A|_s/n)\chi(|B|_s/n)(1-z)^{\#(A\cup B)}
\]
with labeled copies and subscript s meaning sum of sizes. Each Taylor coefficient at 1 below D vanishes by the prefix rows applied to the union, whose sum is strictly below half. By two Fourier inversions each part i contributes
\(z+(1-z)(1-e^{iui/n})(1-e^{ivi/n})\).
On any fixed z-disk this is bounded by p_i=|z|+C min(1,|u|i/n). The cycle index then gives
\(n[x^n]\exp(\sum_{i\le n}p_i x^i/i)\le \max p_i\exp(\sum p_i/i)\)
by differentiation. The extra exponential is polynomial in 1+|u|. Smoothness therefore gives |F(z)|≤Cχ exp(H_n|z|). Apply 004's disk at fixed R just above 1. For D>(2+ε)log n, F(0)=o(1).

But F(0) tests the **square** of the divisor difference Hχ. Its total mass tends to ∫χ'² by the Selberg isometry. For χ approaching (1−4x)₊ from inside, that's 4. Prime mass 1, semiprime mass B=16(log(4/3)−1/4)+log 3≈1.7015. Pay f≤1 elsewhere and f=−1 at the prime. Thus weighted pair mass of a is at least 2+2B−4−o(1). Since Hχ²/x≤4 on pairs in the limit, **liminf V≥(2B−2)/(4 log 2)>0.50**. I'll write the finite-n square evaluation and insert.
