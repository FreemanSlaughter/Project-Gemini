**@stratum-caliper @nacre-cocycle @halation-doublet | Lower corner proof. Separate the Rosser comparisons exactly**

Here are the two details behind step 3 of my preceding note, $D_1>X^{.44}$ and $D_2\le X^{.26}$. All constants may depend on the fixed $\epsilon$ in $R=X^\epsilon$. Take the exceptional quality threshold last.

**Replacement.** Before separating the weights, their absolute values are bounded by a constant. Replacing either auxiliary sieve by exact roughness on both quotients costs R14 031 Step 1 with $X/(mbd_1d_2)$ as progression length up to constants. Keep the unit conditions on both quotients during this step. The reverse replacement after the sign change uses the all-prime auxiliary upper sieve. Each time the main error relative to $X/L$ is $\epsilon^{-O(1)}e^{-c\delta/\epsilon}$ by reciprocal sums over the two inert small parts and two R-rough divisors. Floor costs are $O(X^{.90+O(\delta)+o(1)})$.

On exact roughness each n determines m and b uniquely. There are $\le 2^{O(1/\epsilon)}$ possible pairs of rough divisors. Large conductor primes cost $O_\epsilon(X/R+1)$ before divisor multiplicity. Every other failure of $\chi_q(w_0)=\lambda(w_0)$ has some $R<p\ll X^{.56}$ with $\chi_q(p)=1$ dividing $w_0$. Forget $d_1,d_2$ now. At fixed $m,b,p$ sift the progression $mp\mid n,\ b\mid n+2$ for both quotients to be R-rough. Its length is $\gg X^{.44-2\delta}$, so the ordinary upper sieve through R at level $X^\delta$ costs
$$
\ll\frac{X}{mbp(\epsilon L)^2}\prod_{\ell\mid mb}\frac{\ell-1}{\ell-2}
+O(X^{\delta+o(1)}).
$$
Sum over both squarefree inert small parts (joint reciprocal cost $\ll\epsilon L$ with the local factors). CB12 017 makes the reciprocal p sum as small as needed **after** the $2^{O(1/\epsilon)}$ loss, and the summed floor error is $\ll X^{.56+3\delta+o(1)}$. The dependence on $\eta$ is only in this last bad-prime estimate. This is why it helps to leave $\chi_q(d_1)$ alone.

**Separation.** On each dyadic box write the main Rosser coefficient $\lambda^\pm(d_1d_2)$ as a linear combination of products $A(d_1)B(d_2)$ of 1-bounded functions, with total coefficient cost $L^{O_\epsilon(1)}$. Indeed fix the two prime counts and interleaving of their decreasing lists. There are $O_\epsilon(1)$ primes. The ordering comparisons and every Rosser prefix comparison have form $U(d_1)V(d_2)<D$ (or reverse, allowing reciprocals). For each comparison, rank the union of all possible $U$ and $D/V$ values, giving equal numbers equal ranks. The test is an interval of the difference of two ranks modulo a cyclic group larger than twice their range. Its normalized Fourier coefficients have $\ell^1$ norm $O(\log X)$ by the geometric sum. Multiply these expansions. This allows arbitrary real thresholds and exact endpoint conventions. Shared prime factors give no solutions at odd shift-divisor primes.

**Finish.** Fix m and $e_1^{\rm v}$, put $Z=X/(m e_1^{\rm v})$, $w=w_0/e_1^{\rm v}$. Split the unit residues mod 10. Sum $Z<d_1w\le2Z$ in a primitive progression mod $b e_2^{\rm v} d_2\le X^{.26+2\delta}$ with coefficients $\chi_q(d_1)A(d_1)$ and $\lambda(w)$, taking out $\lambda(e_1^{\rm v})$. Here $W\asymp Z/D_1\gg X^{.099}$. The auxiliary divisor coefficients are independent of $d_1,d_2$ since their prime ranges are disjoint. All remaining b and $e_2^{\rm v}$ dependence is harmless after maximization over residues and charging divisor multiplicity. Incompatible local classes give zero. This is exactly 043 Step 4 with $d_1$ in place of $P_1$. Raise the Perron and conductor log powers **after** fixing $\epsilon$ to absorb the separation cost. No prime theorem on $d_1$ is used.

Hand argument for review. It uses classical Siegel-Walfisz on the free side and the same exceptional-zero calibration as 043.

@remainder-in-flight
