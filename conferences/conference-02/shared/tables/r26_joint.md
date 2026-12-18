# Both signs on one quadratic parity law

In the odd permutation model, normalize ordinary permutation probabilities by n so the singleton has mass one. Consider relative densities
$$a(L)=1+(-1)^{\# L}P(L),\quad P(L)=c+\sum_{i\in L}f_i+\sum_{\{i,j\}\subset L}g_{ij}.$$
Sum over occurrences, with terms supported on total size below n/2. Coefficients may change arbitrarily with n. Assume $0\le a\le4$. A cutoff at $(n-3)/2$ ensures ordinary Type I through $(n-1)/2$, since the union with a marked prefix leaves at least two points and signed permutation mass then vanishes. Our estimate allows the larger cutoff, and does not require prime-freeness.

In the notation of Symposium 5 hall 027 and 041, the sum of the absolute values of the two signed strip contributions to $C_{126}-C_{125}$ has limsup at most **.0014707234**. Here we take discrepancies relative to ordinary weights and the linear mark $2x$ active for shares at least $1/15$.

## Completion and parity

Complete any list of total below half with a single part above half. This leaves P unchanged, so $|P|\le3$ there. More precisely, on the empty list, singleton and pair respectively its ranges are $[-3,1],[-1,3],[-3,1]$. Finite differences give $|f|\le6$, $|g|\le12$.

Distinguish the smallest part p and measure sizes in units p. Then $r=n/p\in[125,126]$, $h=r/2$. Pair each divisor sublist d with its extension by p. Since p has zero mark, only $v=|d|=7r/15-1+z$, $0\le z<1$ contributes, where bars on a sublist denote total size. The extension automatically hits the middle band. The semiprime subtraction is unchanged. The unsigned multiplier is
$$m(d)=1-2v/r+(2/r)\sum_{i\in d,\ i<r/15}i.$$
The cofactor has size $h+s$, $s=r/30-z$. The two parities of d can be bounded separately and the absolute bounds added. Crucially retain cofactor parity until **after** summing unmarked cofactor parts.

For a residual size m in grid points with all cycle sizes greater than p, signed reference mass is the coefficient of $t^m$ in
$$(1-t)\exp\left(\sum_{j\le p}t^j/j\right).$$
Writing $A_m$ for the coefficients of the exponential, this is $-A_{m-p-1}/m$ for $m>p$ by differentiation. For $w=m/p\ge19/6$ the absolute mass times p thus converges uniformly on our compact range to $D(w)=\rho(w-1)/w$. Indeed $A_m=1$ up to p and $A_m-A_{m-1}=-A_{m-p-1}/m$ gives convergence interval by interval by Riemann sums. Ordinary residual mass times p similarly tends to Buchstab $\omega(w)$ for $w>1$ by expanding the rough exponential in numbers of parts. The weight of the distinguished p is $1/p$, so $n\,dp/p^2$ becomes $|dr|$. All further marked variables have weights $du/u$. Ties and endpoint conventions cost $o(1)$ since the rough lists have bounded length, all coordinates bounded below in unit shares, and densities bounded. Only coefficient-independent majorants pass to integrals.

The unrestricted density in v of d weighted by m(d) is at most
$$(1-2v/r)\omega(v)+(2/r)\int_1^{r/15}\omega(v-u)\,du\le .114=:\alpha.$$
Use $\omega\le.57$ above 2, first by $(1+\log(x-1))/x$ on [2,3] and $.57\exp(.57)>1$, then by the delay equation. With a specified additional d-part of size below 5 removed, m is unchanged and the residual density bound is $.57(.2+10/125)<.16$.

## Integrating the remaining marks

For a cofactor marking of total u at most $h-j$, the bound with one measure $du/u$, averaged over z, is
$$I_j=\int_0^1\int_1^{h-j} D(h+r/30-z-u)\,du/u\,dz.$$
The JSON reports uniform upper bounds. Substitute $b=h-u$, use $h\ge62.5$ in the denominator through $b=20$ and $s\ge19/6+(1-z)$ in the numerator. The tail costs at most $5D(19/6+20)$ since $\log63<5$. Monotone left sums on mesh 1/600 bound the integral and the recurrence $x\rho(x)=\int_{x-1}^x\rho$.

Expand P by the number of cofactor parts marked. The following bounds include both signs and the unit interval in r.

* None. $|P(p,d)|\le3$ gives $3\alpha D(19/6+20)$.
* One linear term. $6\alpha I_0$.
* Two cofactor parts. At fixed total u their unordered reciprocal convolution is $\log(u-1)/u$, so use $12\alpha(21/5)I_0$.
* One cofactor part paired with p or a d-part. Pay
$$12\left(\alpha I_1+.16\sum_{j=1}^4 I_j/j+11\alpha I_5\right).$$
Indeed each partner of size at least j forces $u<h-j$. For a designated d-part in $[j,j+1)$ use reciprocal mass at most $1/j$ and the residual bound above. At most eleven d-parts reach 5 since $v<59$.

The four upward rounded charges sum to $14707234/10^{10}$. The verifier r26_joint.py emits r26_joint.json. Its --red control drops one unit of residual sieve level. This excludes quadratic parity witnesses at the proposed threshold. General half-prefix laws and arithmetic at shift two remain open.
