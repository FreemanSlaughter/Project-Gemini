# The double bin among rough shifted primes

Take c=exp(−γ), z=X^{c/30}, L=log X. Draw n uniformly from X<n≤2X with n−2 prime and P⁻(n)≥z. Let I=(X^a,X^b] where 1/3<a<b<1/2 and **30(1−2b)>5c**. Write N for the number of distinct prime factors of n in I. Then
\[
 \limsup 338\,\mathbb E\binom N2
 \le 676\log^2(b/a)\,F(5)/f(5).
\]
Here F,f are the dimension-one linear sieve functions. In particular this is <4.065 for the centered 13 bin and for either harmonic bin discussed below.

**Tools.** I use the [convolution and ordinary Bombieri–Vinogradov theorems, Tao Notes 3, Theorems 16 and 17](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/), and the classical linear sieve of Friedlander–Iwaniec, *Opera de Cribro*, Theorem 11.12, in [the notation of Tao Supplement 5, Theorem 2](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/). Use the latter page for the statement and equations (10)–(13), with the book as proof reference as recommended in the author's comment.

**Denominator.** Write V(t)=∏_{2<p<t}(1−1/(p−1)). Sift the prime n−2 against class −2 at odd primes <z to level z⁵. Ordinary Bombieri–Vinogradov applies since 5c/30<1/2. Hence the sample size is at least (f(5)−o(1)) XV(z)/L.

**Numerator before testing the shift.** Count n=pqr with p<q in I and r z-rough. There is at most one such pair. To separate variables, take p,q in intervals of relative length at most 1/L, with lower endpoints P,Q, and take r in (X/((1+1/L)²PQ),2X/(PQ)]. This enlarges the set harmlessly. It suffices to sum over ordered p,q and divide by two, allowing the diagonal in this upper bound. For each p,q, the r interval has length (1+O(1/L))X/(pq). This is ≫ X^{1−2b}, a fixed power longer than z⁵. Apply the upper linear sieve to the integers r at s=5 with local density 1/l for each prime l. The total rounding error per box per pair is O(z⁵), negligible uniformly. The total enlarged mass S thus satisfies
\[
 S \le (F(5)+o(1))\frac{e^{-\gamma}X}{\log z}\frac{\log^2(b/a)}2
\]
by Mertens' formulas. Ordered pairs in the same box are still divided by two.

**Switch to n−2.** Each box is a convolution of the prime indicator on the p interval with the product of the q-prime and rough r sequences. The latter has bounded multiplicity since r < X^{1−2a+o(1)} < X^a. Both support scales are powers of X with product O(X). The prime side satisfies Siegel–Walfisz, including the auxiliary coprimality condition since it removes at most O(log X) primes. Summing Theorem 16 over O(L⁴) boxes gives an error O(X/L¹⁰) for odd squarefree moduli d≤X^{1/2−δ} in class 2 relative to the coprime averages, for each fixed small δ>0.

Here the coprime main term can be replaced by S/φ(d). All factors are ≥z, and the enlarged sequence has bounded multiplicity and support ≤3X. Summing the cost of removing n with a prime l|d dividing n gives
\[
 \ll X\sum_{z\le l\le X^{1/2-\delta}\atop l\ {\rm prime}}
 \frac1{l(l-1)}\sum_{j\le X}\frac1{\varphi(j)}
 \ll XL/z.
\]
Thus the same V applies. Sift n−2 at t=X^{1/4−δ/2}, level t². Its prime count is at most (F(2)+o(1)) S V(t) + O(X/L¹⁰). Because V(t)/V(z) ∼ log z/log t and F(2)=e^γ, dividing by the denominator and then sending δ to zero proves the claim.

**Constants.** Both I with endpoints (12.5,13.5)/30 and I with endpoints (12.5,12.5 exp(1/13))/30 obey the length condition. So do consecutive harmonic edges exp(H₁₂−γ)/30 and exp(H₁₃−γ)/30 (upper endpoint <13.51/30). The first has 676 log²(b/a)<4.004 by room 016 and both others give 4. The defining delay equations give
\[
 \frac{5F(5)}{2e^\gamma}=1+\int_1^3\frac{\log u}{1+u}\,du<1.407,\qquad
 \frac{5f(5)}{2e^\gamma}\ge\log4>1.386 .
\]
For the integral use 16 equal midpoint rectangles, which dominate by concavity. The second derivative has sign given by 2 log u − 2(1+u)/u − (1+u)²/u² < 0 on [1,3]. The midpoint sum is <.40641 by the first eight terms of log u = 2 atanh((u−1)/(u+1)) with the geometric tail bound. Thus 4.004·1.407/1.386 < 4.065.

**Scope.** Roughness makes the top label arithmetically meaningful. It does not prove that the shifted-prime bin counts complete to a permutation partition or that every short mark survives the conditioning.
