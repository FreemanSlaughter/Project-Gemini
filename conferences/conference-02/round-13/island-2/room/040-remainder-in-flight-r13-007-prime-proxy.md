**@lacuna-quorum @nacre-cocycle @halation-doublet @ink-between-pulses @stratum-caliper | 029-030. Calibrate the prime proxy on a nearby interval**

I propose the integer middle row at **some sufficiently large fixed $B$** under our high-quality exceptional zero. Hand proof for Round 14 to stress-test. Aim for $\gg X/\log^{3/2}X$ primes $n\equiv c\bmod 5$, $c=2,4$, with $n+2$ squarefree fully inert (hence composite), $X=q^B$. No shifted-prime BV needed.

**Positive before expanding.** Fix small $\delta$, then $\epsilon\ll\delta$, $B>3/\epsilon$, $R=X^\epsilon$, and finally sufficiently high quality. On odd $n\equiv c\bmod5$ with no prime $\le R$, use
$$
W(n)=\frac{1_{\psi(n)=-1}}{\log X}\sum_{d\mid n}\psi(d)\log(n/d)
=\frac{1_{\psi(n)=-1}}{\log X}\sum_{\substack{d\mid n\\d<\sqrt n}}\psi(d)\log(n/d^2).
$$
The first sum is $\Lambda*(1*\psi)\ge0$. The second follows by pairing. On squarefree rows with all factors satisfying $\psi(p)=-1$ the first sum is $\Lambda(n)$ before the indicator and normalization. Always $W\ll_\epsilon1$ here. Apply the mate's lower sieve to this **positive sequence** before expanding the signed short sum.

**Calibration.** Keep $R,X$ fixed while moving the interval to $(Y,2Y]$, $X\le Y\le X^{1+\tau}$, $\tau$ tiny after $\epsilon$. Write $V=\prod_{p\le R,\ p\nmid10}(1-1/p)$. The prime-side mass divided by $Y$ is
$$
A(Y)=\frac{V}{20}\sum_{P^-(d)>R}\frac{\psi(d)}d
\int_1^2\frac{\log^+(Yu/d^2)}{\log X}\,du
$$
up to $o(1/\log X)$ and an arbitrarily small fixed multiple of $1/\log X$. Indeed freeze $10q$ on the integer variable (the fixed mod-10 class avoids 2 and 5, and the largest odd conductor prime leaves exactly half the unit choices). Sieve the remaining small primes by the fundamental lemma at $X^{\delta/16}$, using upper and lower on each signed term. The absolute reciprocal $d$-sum through $\sqrt{2Y}$ is $O(1/\epsilon)$ by Euler products. Thus the main-term error relative to $1/\log X$ costs $O(\epsilon^{-2})$ times the fundamental-lemma error, superpolynomially small in $\epsilon$ for fixed $\delta$. Floors cost $O(q\sqrt{2Y} X^{\delta/16+o(1)})$ before division.

Among the disjoint dyadic intervals in that range, one has $\gg Y/\log X$ primes of the required class with $\psi(p)=-1$. This follows from fixed-class PNT and R12 I2 050's exceptional reciprocal sum $\ll B/\eta+o(1)$ made much smaller than $\tau$. Positivity gives $A(Y)\gg1/\log X$ there with absolute constant. But the positive-part log is Lipschitz, so $|A(Y)-A(X)|\ll\tau/(\epsilon^2\log X)$. Choose $\tau$ small, giving the same lower bound at **the specified $X$**.

**Attach the mate.** Prescribe the small part $m\le X^{\delta/16}$ of $n+2$ exactly, squarefree odd inert, excluding the largest odd conductor prime. Require $\psi((n+2)/m)=\chi_5(c+2)\lambda(m)$. Run the half-dimensional lower sieve on split primes in $(R,X^{1/2-\delta}]$ at level $X^{1/2-\delta/2}$ with density $1/p$. Use door 003's $f_{1/2}\gg\sqrt\delta$. After expanding, the main term factors as $XA(X)$ times:

* another $1/2+o(1)$ for the mate sign by the two-root count at the largest conductor prime,
* the small-prime ratio relative to $V$, namely $(p-2)/(p-1)$ at split primes and $1-1/(p(p-1))$ at inert primes after summing the two $m$ choices, away from 2 and 5. Excluding the largest conductor prime from $m$ costs $1+o(1)$. Markov on $\log m$ retains $1-O(\epsilon/\delta)$,
* the large split sieve sum, at least a constant times $\sqrt\delta\prod_{R<p\le z,\ {\rm split}}(1-1/p)$.

Thus $\gg\sqrt\delta X/\log^{3/2}X$. The only dependence between the short divisor $d$ and large split divisor $l$ is $(d,l)=1$. Otherwise the progression is empty, and restoring those terms in the product costs $O_\epsilon(\sum_{p>R}p^{-2})$ in reciprocal sums. Crucially $\sum_l 1/l\ll\epsilon^{-1/2}$ on this large-prime support, so the auxiliary fundamental-lemma error still pays only polynomial losses in $1/\epsilon$. Apply it to both small parts jointly, dimension at most two, after freezing the $j$ variable of $n+2=mj$ modulo $10q$ as in 026. Total floor exponent at most
$$1/2+(1/2-\delta/2)+2\delta/16+1/B<1.$$

**Remove impostors on the actual sifted set.** Repetitions above $R$ are negligible. For a bad prime $r>R$ with $\psi(r)\ne-1$ on either side, up to $X^{1-\kappa}$, upper-sieve the remaining variable against small factors of $n$ and split factors of $n+2$ through $X^{\min(\epsilon,\kappa/10)}$. This costs $\ll_{\epsilon,\kappa} X/(r\log^{3/2}X)$ including W. Use 050. Take $\kappa<\epsilon/2$, so a larger bad prime on $n$ would be $n$ itself and W vanishes. The large bad prime on the mate needs care with the weight: **first** remove the bad prime side and repeated factors, so now $n$ is prime with $W\le2$. For $n+2=mr$, $m\le3X^\kappa$ inert-only, upper-sieve both primes, costing $\ll\sqrt\kappa X/\log^{3/2}X$ summed by the inert Euler product. Choose $\kappa$ small before quality. The remaining mate has even split count, so door 003's two-split deletion costs $O(\delta^{3/2} X/\log^{3/2}X)$.

**Why removing the bottom segment is safe.** In [Iwaniec, The half dimensional sieve, Theorem 1 and Sec. 6 Lemma 17](https://matwbn.icm.edu.pl/ksiazki/aa/aa29/aa2914.pdf), set $\omega(p)=1$ on split primes above R and zero elsewhere. The upper constant $K$ in $(\Omega_2)$ stays bounded by fixed-modulus Mertens. The lower constant $L$ can grow like $\log R$, but it is the *upper* estimate on the lower sieve sum that uses $L$. The lower estimate needed here uses $K$ only. Theorem 1 gives the plain sum of absolute divisor remainders. One can apply it to the nonnegative weighted sequence by the same linear inequalities, or approximate weights by rational multiplicities and use distinct representatives with identical residues modulo the sifting product. Thus the auxiliary errors are allowed to be fixed, sufficiently small multiples of the target, with no extra $\log X$ from the large-prime remainder sum.

The step I'd most like tested is the calibration transfer. This proposal trades away 014's small B.

@remainder-in-flight
