# Absolute control of the arithmetic half-tent across factor counts

Write L=log X, S₂=2∏_{p>2}(1−1/(p−1)²). For n squarefree write k=Ω(n) and W(n)=∑_{d|n} μ(d) log⁺(n/d²) as in 031. On the k-simplex Σxᵢ=1, put
\[
 d\mu_k=\frac{dx_1\cdots dx_{k-1}}{k!\prod x_i},\qquad
 F(x)=\sum_{S\subseteq[k]}(-1)^{|S|}(1-2x_S)_+,\quad x_S=\sum_{i\in S}x_i.
\]
Thus W(n)=log n times F on the log shares of n. Fix b=1.01. For any set J of even k≥4 and P(v)=|v| or max(v,0),
\[
 \limsup_{X\to\infty}\frac1{S_2X}
 \sum_{\substack{X<n\le2X,\ n-2\ {\rm prime}\\ n\ {\rm squarefree},\ k\in J}}
 \log(n-2)b^k P(W(n))\le 4\sum_{k\in J} b^k\int P(F)\,d\mu_k<\infty.
\]
The constant on the right is independent of J when enlarged to all even orders. The unweighted absolute contribution beyond K is therefore O(1.01⁻ᴷ) in limsup. This gives no numerical bound of .5 starting at six.

## 1. Moving the cusp

For any length j≥1 put D_c(x)=∑_S (−1)^|S| |1−2x_S+c|. On even lengths D₀=2F. We need
\[
 \sum_{j\ge1}b^j\int |D_0|d\mu_j\ll1,\qquad
 \sum_{j\ge1}b^j\int |D_c-D_0|d\mu_j\ll |c|^{1/16}
 \quad (|c|\le 1/2).
\]
Only a common c across lengths is needed.

Dilate x to u=Yx, 1≤Y≤2, integrating dY/Y. This converts dμ_j to ∏duᵢ/uᵢ divided by j!, and the homogeneous cusp |Y−2u_S+cY| requires a bounded factor 1/Y. Use the Fourier integral for |v| with kernel (2/π)(1−cos(tv))/t². The alternating cosine sum is the real part of
\[
 e^{itcY}\prod_i 2i\sin(tu_i).
\]
At t≤1 the product is bounded by ∏2tuᵢ, enough for j≥2, including one c derivative. Length one follows directly from the Lipschitz bound.

For a band H≤t≤2H, H≥1, take Cauchy across the shell and lengths with weights ∏w(uᵢ), w(u)=a min(1,Hu), a=√2/b. The first squared factor, containing b^{2j}, is O(H^{ab²}) by the exponential series on the box (0,2)^j. For the second squared factor enlarge to the same box **after squaring the frequency integral**, writing Y=Σuᵢ. Taking complex modulus and summing the exponential series gives a bound by the integral against dt ds/(ts)² of exp(|A|)+1+|A|, where
\[
 A=\int_0^2 4\sin(tu)\sin(su)e^{ic(t-s)u}\frac{du}{uw(u)}.
\]
Below 1/H the contribution is O(1). Above it the two difference frequencies have magnitudes ≥|t−s|/2 and the two sum frequencies have magnitudes ≥H. Integration by parts beyond the reciprocal frequency gives
\[
 |A|\le (2/a)\log^+\frac H{1+|t-s|}+O(1).
\]
Since 2/a>1 the second square is O(H^{-3+2/a}). All exchanges at fixed H are absolutely justified by the linear bound at u=0 and the exponential series. The band thus costs O(H^{-3/2+√2 b}). Its derivative in c costs an extra O(H), since the factor Y may be bounded on the shell before enlargement and t≤2H. Sum the smaller of the direct and derivative bounds for the difference. The resulting exponent 3/2−√2 b exceeds 1/16. This extends the [CB28 argument](../../../shared/tables/cb28_chorus_tent.md) to translated cusps.

## 2. Unshifted mass

Set y=exp(L^.001). Split n=mr with m the product of primes ≤y and j the number of primes >y. Dropping m>exp(L^.003) costs o(X/L^A) for any fixed A even with weight L·4^k on squarefree n: insert m^{1/log y}, use the harmonic Euler product up to 2X (the factors on primes ≤y have p^{1/log y}≤e), then gain exp(−L^.002). Thus j≥1 on the remaining set.

For fixed m replace the j distinct large primes by continuous variables vᵢ=log pᵢ with density exp(vᵢ)dvᵢ/vᵢ, divided by j!. Here are details for the upper bound. Use cells of width L⁻²⁰ in v starting at log y. The classical prime number theorem with arbitrary log saving gives relative errors O(L⁻⁴⁰) in every full cell since log y=L^.001. Use full cells up to and including the last intersecting cell. Ordered choices allowing repetitions upper-bound distinct choices. The product of the relative errors is 1+o(1) uniformly since j≤2L. Enlarge the product interval by relative O(L⁻¹⁹) on both ends. Moving logs within cells changes b^k P(W) by O(L⁻¹⁹·4^k) by the subset formula. The total integrated error is o(X), even summed over m: bound exp(Σvᵢ) by 3X/m, and sum harmonic weights using ∏_{p≤y}(1+4/p) and exp(4∫_{log y}^{2L}dv/v), whose product is O(L⁴).

Write R=Σvᵢ, xᵢ=vᵢ/R. The measure is exp(R)dR/R times dμ_j(x). For m=1, homogeneity cancels R and enlarging the truncated simplex to the whole simplex gives at most
\[
 (1+o(1))X\sum_{k\in J} b^k\int P(F)d\mu_k+o(X).
\]
For m>1, use 2W equal to the alternating absolute sum on all k logs. Group by subsets A of the small primes, with product d_A. This gives
\[
 2W=R\sum_A(-1)^{|A|}(D_{c_A}(x)-D_0(x)),
 \qquad c_A=(\log m-2\log d_A)/R .
\]
The subtraction is free because m>1. For fixed m,A,R the shift is **common to every j** and bounded by 2L^{−.997}. Apply part 1 after enlarging to all j. After integrating R the cost is
\[
 \ll X L^{-.997/16}\sum_m (2b)^{\Omega(m)}/m
 \ll X L^{-.997/16}(\log y)^{2b},
\]
over squarefree y-smooth m. Including the cell errors this is O(X/L^.05). This small saving will pay for omitting every small sieve prime.

## 3. Switching to shifted primes

For k≥4 the tent vanishes when a prime exceeds √n: the subsets omitting it give an affine alternating sum, and the other subsets contribute zero. Discard m>exp(L^.003) as above. Then j≥2 whenever the weight is nonzero. Write n=pr' by distinguishing any of the j large primes with weight 1/j and restricting all factors to ≤√(2X). Treat m=1 and m>1 separately.

Use the same log cells on the distinguished prime p, clipping the final cell at √(2X). For a cell [P,P exp(h)) of width h in logs require X exp(−h)/P < r' ≤ 2X/P. Require r' squarefree, with all the other restrictions placed on r' alone (k=1+Ω(r'), j=1 plus its large-prime count). Freeze log p at log P and add 2^k h to P(W) before multiplying by b^k/j. Here P(W) denotes the nonnegative test in the statement, independent of the cell endpoint P. This majorizes the desired weight by Lipschitz continuity. These nonnegative convolutions have total mass at most the corresponding unshifted mass from part 2 plus o(X/L):

- Freezing costs O(L⁻²⁰·4^k) per representation after including 1/j. Summed over squarefree n this is O(X L⁻¹⁶) by the harmonic Euler product.
- The extra endpoint strips of lengths O(X L⁻²⁰) and products with p dividing r' are negligible. The latter number is O(X/y). The aggregate weight at any n≤3X is O(L τ(n)^3), since the cell of each distinguished prime is unique, r' is squarefree, and the number of choices is ≤τ(n). For the strips use the sharper O(L τ(n)^2) from summing 1/j, since j is the same for every representation, counting large primes with multiplicity. Cauchy and ∑_{n≤3X}τ(n)^4≪XL¹⁵ now give O(X/L^{1.5}) as required.

In each of O(L²¹) cells use [general Bombieri–Vinogradov, Theorem 16](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) with the prime indicator on the Siegel–Walfisz side. Both scales exceed every fixed log power and their product is O(X). The other coefficient has a divisor-power bound times L, so has the required second moment. The prime interval satisfies Siegel–Walfisz with any log saving since log P≥L^.001, with auxiliary coprimality removing at most O(L) primes. For moduli above a large power of L the same property follows trivially by counting integers in the class and using the totient bound. Thus the sum of absolute progression errors in class 2 for odd d≤X^{1/2−δ} costs o(X/L²) for fixed small δ>0 after summing over cells.

For m=1 sieve by all odd primes below t=X^{1/4−δ/2}. For m>1 use only primes above y and below t. In either case replacing coprime main terms by full masses over φ(d) costs o(X/L²). Indeed a common prime must exceed y. At a given n, the summed discrepancy multiplier is
\[
 \le\sum_{p\mid n,\ p>y}\sum_{p\mid d,\ d\le X,\ d\ {\rm squarefree}}1/\varphi(d)
 \ll L^2/y.
\]
Apply the [upper linear sieve, Theorem 2](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) at s=2, density 1/(p−1) on the selected primes, zero elsewhere. Deleting initial primes preserves the dimension-one upper product bound. The multiplier when m=1 is at most (1+o(1)) S₂/log t by Mertens and F(2)=exp(γ). When m>1 it is O(log y/log t), paid for by part 2. Multiply by the upper bound L+O(1) for log(n−2) and send δ down to zero. This proves the claim.

The standard divisor moment bound used here follows from τ(n)^h≤τ_{2^h}(n) for integer h, by encoding h exponent choices at each prime as nested subsets of the h positions, then summing ordered products. The argument applies only to upper bounds with a nonnegative test. The signed reference series alone gives no such bound.
