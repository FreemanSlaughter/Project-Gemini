# A prime-free rough ninth with exact ordinary census

Symposium 5, question 030. Comparison laws only. Scale parts to total 9 with each part >1. Use reference measure 9 times the product of reciprocal sizes on the unordered simplex (eliminate one variable, divide labelled volume by k!). Thus a prime has mass one. Our density is 1+f.

On balanced lists (all parts below 4.5) set f to -a on triples, 3/5 on quadruples and zero elsewhere. Here a is the reciprocal of twice the ordinary balanced triple mass. Extend to lists with one dominant part by cancelling every marked prefix B of total below 4.5, including the empty prefix. Explicitly, if T=9-sum(B), then

    f(B,T) = -T integral f(B,Y) sum_{J subset Y, sum J < T-4.5} (-1)^|J| dnu_T(Y)

where the integral is on balanced completions only and nu has the above normalization without 9. Indeed for any fixed balanced list, its contribution to a given prefix B is cancelled by the dominant lists with small part set D containing B of sum below 4.5. Each gets coefficient -(-1)^|J| summed over J in the complement of D with sum(D union J)<4.5. Grouping by D union J leaves just -1 from D=B. This also proves the rule for labelled occurrences with ties. For B empty the inner sum is -2 on triples and 0 on quadruples by complementarity, so f(9)=-1.

Put R(t)=log(t/max(1,t-4.5)-1) on 2<t<9 and zero outside. This is t times the balanced two-part volume. Write I(t,b) for the integral from 1 to b of t R(t-u)/(u(t-u)) du with zero integrand for t-u<=2, and zero if b<=1. The ordinary balanced triple mass is I(9,4.5)/3. The remaining perturbations are

* One small part, f = a R(T) + (3/5)(I(T,T-4.5)-I(T,4.5)/3).
* Two small parts, f = -(3/5) R(T).
* More small parts, f = 0.

The rational enclosures in s5_lacuna_drift.py give 0.87355<a<0.87493 and 0.83586<f(pair)<0.99120. The dominant triple absolute perturbation is at most (3/5) log(4.5)<0.903. Thus the law has cap two. Omitting the quadruples violates the pair cap at T=5.5. Every nonzero perturbation has sign lambda, so rough signed drift relative to the ordinary law is at least 1+1/2 by the prime and balanced triples alone. Even for absolute signed mass the ordinary term is just -rho(8), by the signed Buchstab recursion.

## Cancelling globally

On sufficiently large odd cycle grids n use part sizes 9i/n. Apply the same inversion with sums, a chosen from the discrete balanced triple mass, and ordinary cycle weights 1/prod(i^m_i m_i!) multiplied by n. All cap inequalities persist by uniform Riemann convergence. In detail the remaining sums have at most two free indices, all terms after scaling are uniformly bounded and Lipschitz inside each cell since all coordinates exceed one, and only O(1/n) volume lies in boxes meeting the finitely many moving hyperplanes. Inversion is exact by marking occurrences. Extend f by zero elsewhere, so the global prefix discrepancies also vanish. Let D be the rough signed drift in prime units. It is bounded, e.g. by the total ordinary rough mass tending to 9 omega(9)<6 (Buchstab propagation from [2,3]).

Write m for the number of ones in original grid indices. Subtract from the density

    lambda * c * (1-(1-m/n)^8),   c=D / (n E[1-(1-m/n)^8]).

Here E uses the ordinary permutation law. The denominator tends to 8 by fixed factorial moments, so 0<c<1 eventually. This term vanishes throughout the rough sector. Its signed contribution is -D exactly and ordinary E lambda is zero. Every ordinary half-prefix sum of this correction vanishes by expanding in falling factorials of remaining ones. Each marking leaves more than one point and the signed residual cycle series is 1-z. This is a grid witness with exact cancellation, with no assertion about shifted primes.
