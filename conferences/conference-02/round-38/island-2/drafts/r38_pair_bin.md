# A switched upper bound with a free remainder

Fix 1/3 < a < b < 1/2. Let I = (X^a,X^b] and L = log X. Count n in (X,2X] with n−2 prime and two distinct prime divisors p<q in I. Give each pair weight w(p,q) in [0,1], fixed independently of the remainder. Write A for the resulting weighted count and H for the sum of w(p,q)/(pq) over such pairs in I. Then
\[
 A \le (4H+o(1))X/L .
\]
All estimates below are absolute in the choice of weights for fixed a,b. There is at most one pair per integer because 3a>1. Including repeated primes changes A by O(X^{1-a}) at most.

## Rectangles and distribution

Put m=pq and split m into O(L²) disjoint intervals (M,(1+1/L)M]. On each use α(m)=w(p,q) on these products and zero otherwise. Enlarge the allowed remainders to all **odd** r in (X/((1+1/L)M), 2X/M], with indicator β. Every desired n is odd and covered. Let f be the sum of α*β over these boxes and S its total mass. Since the enlarged product ranges lie between X/(1+1/L) and 2X(1+1/L), uniqueness gives 0≤f≤1. Counting odd remainders gives
\[
 S=XH/2+O(X/L+X^{2b}).
\]
Here H=O(1) by [Mertens' prime sums in Tao, Notes 1](https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/).

Apply [Tao, Notes 3, Theorem 16, equations (23)–(26)](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) to each box. Both factors are bounded by one with support lengths O(M), O(X/M), each a positive power of X. For the required Siegel–Walfisz property of β restricted to (r,s)=1, s≤X, use inclusion-exclusion over divisors of 2s. For modulus l≤X each allowed divisor gives progression discrepancy O(1+τ(l)/φ(l)) by endpoint rounding in the reduced class and its coprime average. A divisor sharing a prime with l gives zero in both. Thus the total is X^{o(1)}, sufficient since X/M is a fixed power or larger. Larger moduli give the property trivially.

For z=X^{1/4}/L^B with B sufficiently large the sum over odd squarefree d≤z² made up of primes ≤z of the absolute discrepancies in class 2 from the coprime average is O(X/L^{20}), allowing for all the boxes. Each such d is coprime to every m because a>1/3. For fixed m the coprime average is its odd remainder count divided by d with error O(τ(d)/φ(d)). Summing this error over products and moduli costs at most X^{2b+o(1)}. Thus, writing R_d = Σ_{n≡2 mod d} f(n) − S/d, we have Σ |R_d| ≪ X/L^{20} on these moduli.

## Selberg square

Use odd squarefree divisors d≤z. Put G=Σ_d 1/φ(d). Define λ by
\[
 \sum_{d:\,j\mid d}\lambda_d/d=\mu(j)/(G\varphi(j))
\]
on the same set. Inversion gives λ₁=1 and |λ_d|≤1. Indeed the absolute value is d/(φ(d)G) times the sum of 1/φ(k) for odd squarefree k≤z/d coprime to d. Including every multiple ke for e dividing d accounts for the factor d/φ(d) inside G. Expanding gcd(d,e)=Σ_{j|d,e}φ(j) gives Σ λ_d λ_e/[d,e]=1/G. Grouping odd integers up to z by their radical gives G≥Σ_{j≤z, j odd}1/j ≥ (log z)/2 + O(1).

For each desired prime n−2 the square of Σ_{d|n−2} λ_d is one. Summing against f bounds A by S/G plus at most Σ 3^{ω(d)} |R_d|. Since |R_d|≪ X/d and Σ 9^{ω(d)}/d ≪ L⁹ on these squarefree moduli by the Euler product, Cauchy bounds the error by O(X/L^{11/2}). Now S/G ≤ (4H+o(1))X/L. This proves the claim.

## The 13 bin

Take a=25/60 and b=27/60. By partial summation H tends to (log(27/25))²/2 for unit weights and to (b−a)²/2 for w=log p log q/L². Hence 338AL/X has limsup at most 676(log(27/25))² < 4.004 for unit weights, while 1800AL/X has limsup at most 4 for the logarithmic weights. The same limits hold with the number of primes n−2 in the interval in the denominator in place of X/L by the prime number theorem.

This is a shifted-prime count with an unrestricted remainder. It does not construct a law on partitions of 30, verify the short marks, or estimate either flat mean.

## Putting the 272 short marks on the same arithmetic space

Draw n uniformly among integers X<n≤2X with n−2 prime. For each prime divisor p of n use the coordinate 30 log p/log X. Use the bins
\[
 J_1=(6/(5e),6/5],\quad J_i=(i-1/2,(i-1/2)e^{1/i}]\quad (2\le i\le 13).
\]
These bins are disjoint since log((i+1/2)/(i−1/2)) > 1/i by strict convexity of the reciprocal on the unit interval centered at i. Each has logarithmic measure 1/i. Each upper endpoint is at most 1.24i, using exp(1/2)<1.65 for i=2, and i+1/2 for i≥3. Write Nᵢ for the number of distinct prime divisors in Jᵢ. Then for every pattern with Σ i mᵢ ≤12,
\[
 \mathbb E\prod_i\binom{N_i}{m_i}=(1+o(1))\prod_i \frac{1}{i^{m_i}m_i!},\qquad
 338\mathbb E\binom{N_{13}}2\le4+o(1).
\]
Indeed expand the product as a sum over squarefree divisors d. Each occurs once, is odd for large X, and is at most X^{1.24·12/30}=X^{.496}. Apply [Bombieri–Vinogradov, Tao Notes 3 Theorem 17](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) in class −2 modulo d to the prime in (X−2,2X−2], then use partial summation for the unweighted count. Equivalently, the weighted prime sum on this dyadic interval gives the same relative asymptotic since log(n−2) = log X + O(1), and prime powers contribute negligibly because each integer has boundedly many divisors made up of primes above X^{6/(150e)}. The main term after normalization is Σ 1/φ(d). Prime reciprocal sums on Jᵢ tend to 1/i and collisions cost o(1), giving the formula. For the second assertion take a=12.5/30, b=a exp(1/13), w=1 in the free remainder bound. This makes H tend to 1/338.

These statements concern bin counts only. The bins have gaps, and bin labels need not add to 30. No coupling to a partition law preserving flat pair and triple means or the prime indicator has been established.
