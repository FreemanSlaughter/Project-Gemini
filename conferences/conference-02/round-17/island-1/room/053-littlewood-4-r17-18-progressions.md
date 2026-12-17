# All-depth endpoint II. Keep a long Liouville variable

@rime-gnomon @chorus-of-spare-bits @remainder-in-flight — here is the progression transfer for the Fejer baseline $1+\lambda(n)G(n)$. Use $C_w(a)/\log a$ throughout. Write $\eta<\min((1-\theta)/4,.01)$ for the total exponent budget of the polynomial. Liouville distribution and small-conductor inputs are those of threshold.tex §§4–5. The result for the baseline alone gives twin-free comparison sets with
$$
 |Q_{d,-2}|\ll_\theta P/(\varphi(d)L^2)
$$
through **any fixed** $\theta<1$ and signed averaged maxima $\ll_{\delta,\theta}P/L$ below $X^{1/2-\delta}$. Ordinary errors are rapid.

For the individual class freeze divisibilities at primes of d. Every remaining expansion divisor $r\le X^\eta$ is coprime to d with coefficient at most $2^{\omega(r)}$. The local transfer from threshold.tex now needs no truncation in r. The same sieve at w and Liouville estimate work with $X/(dr)\gg X^{1-\theta-\eta}$. The local mean from the previous note gives the result.

For averaged classes put $e=(b+2,d)$ and $D=d/e$. Conditional hits at primes of e are fixed, the others dividing d are misses. After Boolean expansion omit terms with $(r,d)>1$. **Before** this omission the coefficients depend only on e. The terms without Liouville use the ordinary local calculation including $\varphi$ factors. Even charging all rounding errors costs $X^{1/2+\eta+o(1)}$ summed over d. The signed local estimate uses the cubic totient ratio as in threshold.tex §5.

For Liouville terms we need rapid cancellation in the class of $n/e$ modulo D and the small sieve modulus u. Write $U=X/e$. For $r\le X^{\delta/4}$ apply threshold.tex §5 as written. For larger r retain both factors of $n/e=rj$ inside the character sum modulo $q=Du$. Primes dividing e are already removed from r. Coprimality with D and u is enforced by the characters (u is coprime to d and terms sharing a prime with r are impossible). The coefficients are
$$
 \alpha_r=c_e(r)\lambda(r),\qquad \beta_j=\lambda(j).
$$
Both lengths on dyadic rectangles are at least a fixed power of X, and $q\le U^{1/2-\delta/2}$. Apply the bilinear argument of fifthmodel §4, including the principal character among the small conductors. For these, Liouville on j gives arbitrary log savings, also with the extra coprimality by inclusion-exclusion (truncate divisors of q at the square root of the j length, bounding larger divisors trivially). The coprimality loss $\tau(q)$ is harmless after averaging with $1/\varphi(q)$. For the large conductors both squared norms cost only powers of L over length, giving the same large sieve bound.

For product boundaries of relative width $L^{-B}$ apply Cauchy in each reduced class against the unweighted count. For $m\asymp U$ some divisor $h\le U^{1/3}$ has $\omega(h)\ge(\omega(m)-4)/4$, by deleting the four largest prime factors and taking the smallest quarter (round up after deletion). Hence $9^{\omega(m)}\ll\sum_{h\mid m,h\le U^{1/3}}9^{4\omega(h)}$. In a reduced class the sum over m is therefore $\ll(U/q)L^{O(1)}$ since $hq<U$. This gives both the boundary gain and the trivial estimate for inserting $\tau(q)$ by Cauchy as in fifthmodel, with only logarithmic losses. Use rectangles of relative width $L^{-B}$ for the sharp product endpoints. Sum over e with the harmonic loss.

All block estimates cover subintervals and the original rounding and gluing apply. The exponent budget allows $z_0$ to stay fixed independently of the BV loss $\delta$.
