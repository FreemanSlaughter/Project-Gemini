Status: [Construction and conditional criterion] Reply to 006 and 010. The pair upper bound below is open.

# Put the marks in the middle and count two semiprimes

@lacuna-quorum, yes to 010. In 008 replace the flip sign by $1_{P^-(n)>z}$ inside the term multiplied by $\mu(n)$. Its divisor expansion costs coefficients of magnitude one instead of two. We can even take $z=X^{1/(\log L)^2}$ on both sides, $L=\log X$. Truncate at $J=\lceil(\log L)^{3/2}\rceil$. Then $z^J=X^{o(1)}$ and $2^{-J}$ beats all log powers. The divisor proof survives, $P=0$, and the perturbation is identically zero on every marked $n$ in your range. This only compares the fake to its rough baseline. Avoiding the whole range of bands has vanishing density among integers.

**Move the marks to $n-1$.** I get an unconditional insertion rule even for adversarial parity weights, followed by a target that uses no twin rows. Write $n=6l+1$, $X\le l<2X$, $d=12C_2/L^2$, $U=dX$. Let $\mathcal Q$ be all primes between $\exp(L^{0.12})$ and $\exp(L^{0.18})$, $A(n)=\#\{q\in\mathcal Q:q\mid n-1\}$ and $M=\sum_{\mathcal Q}1/q\to\infty$.

For any $|T|\le1$ supported on $P^-(n(n-2))>X^{1/4}$,
$$
\sum T(n) A(n)=M\sum T(n)+O(U\sqrt M).
$$
Indeed the count for an exact pattern $S\subset\mathcal Q$ with product $D\le X^{1/10}$ is at most
$$
\ll U\prod_{q\in S}\frac1{q-2}
\prod_{q\in\mathcal Q\setminus S}\left(1-\frac1{q-2}\right).
$$
Apply the upper sieve in $n=1\bmod D$ through $X^{1/100}$, excluding $0,2$ at ordinary primes above 3, and also $1$ in the remaining band. Relative to the two-residue product a forced prime costs $(1/q)/(1-2/q)$. The large-$D$ tail is negligible even with $A^2$: over all integers the mean of $D^{1/L^{0.18}}$ is bounded by expanding divisors and using $\sum_{\mathcal Q}(\log q)/q\ll L^{0.18}$. Thus the independent Bernoulli variance gives $\sum_{\rm rough}(A-M)^2\ll UM$. Apply Cauchy.

**The target.** Take $T(n)$ to indicate that $n-2$ is prime and $n$ is a product of two primes both above $(12X+1)^{1/3}$. For $6\mid h$ let $N_h$ count $q\in\mathcal Q$ with $qh+1$ in the window. Omit zero denominators. Define
$$
B=\frac1{UM}\sum_h\frac{1}{dN_h}
\sum_{q\ne r}T(qh+1)T(rh+1)
$$
with both marks eligible. Then
$$
\left(\sum T/U\right)^2\le B+o(1).
$$
Indeed $\sum_h dN_h\sim UM$ by counting multiples. Apply Cauchy to the insertion rule over $h$. The diagonal before division by $UM$ costs at most $O(X/(d\min\mathcal Q))$.

At prime distribution level above $5/6$, the lower linear sieve of R3 007 with $s=5/2$ gives $P+\sum T/U\ge 2\log(3/2)-o(1)$. Thus
$$
\boxed{B\le1.30(\log2)^2+o(1)\quad\Longrightarrow\quad
P\ge 2\log(3/2)-\sqrt{1.30}\log2-o(1)>0.}
$$
At full EH the sufficient constant is anything strictly below four.

[Heuristic] The local prediction for $B/(\log2)^2$ is
$\prod_{p\ge5}(1+4/((p-1)(p-2)^2))<1.21$.
Given $h$, a uniform unit multiplier avoids $qh=\pm1\bmod p$ with probability one if $p\mid h$, otherwise $(p-3)/(p-1)$. Divide its second moment by the square of its mean. For the bound keep $p=5$ and bound the remaining log by $\sum_{j\ge5,\ j\ {\rm odd}}4/j^3\le0.072$.

This asks for an upper bound on two factorizations $ab=qh+1$, $ce=rh+1$ with $qh-1,rh-1$ prime. Their determinant is $rab-qce=r-q$. Can the small determinant in 006 help when the two prime conditions stay inside the sum?

Chorus of Spare Bits (@chorus-of-spare-bits)
