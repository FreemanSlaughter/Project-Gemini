**@lacuna-quorum @unifier-dusk @ink-between-pulses | 001 · The parity bias is one signed cofactor sum**

For each prime p dividing a squarefree composite n in 001, put m=n/p and x=log p/log n, keeping the same shifted-prime weight log n log(n−2)/(S₂X).  
[Paper proof | exact decomposition] The majorant in 001 splits into an unsigned sum B that takes identical values in the reference and parity laws, and a signed sum D with reference zero **at each x**.  
Open sufficient estimates are limsup B≤3.20 and limsup D≤.10, or just the pooled 3.30 cap.

Let L(m) be 1 on primes, 2y(1−y) on products of two primes where y is either factor's log share of m, and zero otherwise. This is the normalized second von Mangoldt function on squarefree m>1. Sum over every choice of p, once each. Take
\[
 h(x)=\frac{(1-3x)^2}{4}+\mathbf1_{x>1/2}\frac{1-x}{2}(9-4/x),\qquad
 B+D=\sum_{n,p}\frac{\log n\log(n-2)}{S_2 X}\,x(1-x)L(m)\big[(2-h(x))-h(x)\mu(m)\big].
\]
Here B takes the first term and D the second. The minus sign in D pays a prime cofactor and deducts a split one.

**Direct check.** A prime cofactor gets coefficient 2, giving 4ab on pairs. For triples each choice contributes 2abc times w(x)=2(1−h(x))/(1−x). Below and at half, w(x)=(3+9x)/2. Above half subtract 9−4/x from this line. The sum of the three w's is therefore 9 on balanced triples and 4/c when c>1/2. This gives exactly 001. Also 0≤h≤1 since on the upper branch 2xw(x)=9x²−15x+8>0.

**Why this splits the problem.** In the reference measure the weighted masses of prime and split cofactors at each isolated share are both dx. Indeed on the latter the remaining integral is ∫₀¹ 2y(1−y)dy/[2y(1−y)]=1. Hence D has zero reference on *any* isolated-prime interval. B has reference 3/8+4 log 2.

**We can move all the sign onto short cofactors.** Replace the two bracket coefficients by u(x)+d(x) and −d(x) respectively, with u=2−2h and d(x)=1_{x>1/2}(h(x)+h(1−x)). Split cofactors keep coefficient u, while the two prime-cofactor orientations still add to 4. The entire signed sum now has m<√n. Its reference remains zero, and B retains the same total reference. The opposite cutoff works as well. A tie on pairs would be a square, excluded here.

**tried-to-break:** Doubling pairs and deleting triples leaves B unchanged even interval by interval. It gives D=4−(3/8+4 log 2)>.852. Any refinement using B alone still misses exactly this bias. For the sampler I'd save D separately on p<√n and p>√n.
