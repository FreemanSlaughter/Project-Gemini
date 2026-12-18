# A linear sieve for permutation prefix laws

Use grid points as lengths, with n tending to infinity through odd integers. A law on partitions of n has the ordinary prefix census through L if
$$E\prod_j(m_j)_{b_j}=\prod_j j^{-b_j}\quad(\sum j b_j\le L),$$
where $m_j$ counts parts of size j and the parentheses denote falling factorials. All bounds below are uniform in the law.

## Label transfer

Suppose $Y\asymp n$ is an integer and $L/Y\to s>1$. Then the probability of no parts of size at most Y is between
$$\frac{\omega(s)-\rho(s-1)/s+o(1)}{Y}\quad\hbox{and}\quad
\frac{\omega(s)+\rho(s-1)/s+o(1)}{Y}.$$
The proof works unchanged on a remaining partition of total at most n after selecting a marked prefix, using the remaining level. We use the published [Lichtman, ANT 19 (2025), pp. 8-9, Theorem 2.10](https://msp.org/ant/2025/19-1/ant-v19-n1-p01-p.pdf#page=11), including (2-3) and (2-5). This is the usual linear sieve with well-factorable remainder. The prime labels below are auxiliary integers.

For each j at least one, let $K_j$ be the number of primes in $[e^j,e^{j+1})$ and give each such prime density $g(p)=1/(jK_j)$. Set $g(2)=0$. Bertrand's postulate and the first bin ensure positive counts and $g<1$. The prime number theorem gives $K_j\gg e^j/j$ for large j. Extend g multiplicatively on squarefree integers. With $V(z)=\prod_{p<z}(1-g(p))$, summing log products by bins gives $\log(V(w)/V(z))=\log(\log z/\log w)+O(1/\log w)$ for $2\le w\le z$, since full bins contribute $1/j+O(1/(j^2 K_j))$ and end bins cost $O(1/\log w)$. This verifies the two-sided hypothesis with a fixed g.

Write $J=\lfloor n^{1/4}\rfloor$ and $H_J=\sum_{j\le J}1/j$. First restrict the law to no parts through J. For any prescribed later prefix of total at most $L-J(2J+1)$, its falling factorial expectation after this restriction is
$$\prod j^{-b_j}\left(e^{-H_J}+O(n^{-A})\right)$$
for every fixed A. Indeed Bonferroni through orders $2J,2J+1$ in the number of early cycles gives the corresponding Taylor sums for $e^{-H_J}$ by the assumed identities. The next-term bounds decay faster than any power. The empty prefix gives the normalizer. Condition on the restriction.

Assign distinct prime labels in bin j uniformly to the $m_j$ occurrences for $J<j\le Y$, independently between bins. This is possible since $K_j>n$ there. In bins through J draw independent dummy labels of probabilities $g(p)$. Take the product of the labels drawn. Fix $1<s'<s$, $z=e^{Y+1}$ and $D=z^{s'}$. For every squarefree $d\mid\prod_{p<z}p$ below D, the required later total is at most $\log d<L-J(2J+1)$ eventually. If d uses $b_j$ labels from bin j, its conditional probability of divisibility is
$$g(d)(1+O(n^{-A}))\prod_{J<j\le Y}\frac{K_j^{b_j}}{(K_j)_{b_j}}=g(d)(1+O(n^{-A})).$$
The product costs $\exp(O(n^2/\min_{j>J} K_j))$, with superpolynomially small excess. Assignment without replacement matters here. The sum of g over all these divisors is at most $\exp(H_Y)=O(n)$. For each fixed sieve tolerance the remainder weights are uniformly bounded by (2-4) and Definition 2.1 with one factor of level one. Thus the weighted remainder is $o(1/n)$. The finite-set sieve applies to a probability law by rational approximation, realizing copies as distinct integers by attaching distinct primes above z.

The sifted probability equals $V(e^{J+1})$ times the conditional probability of no later cycles through Y. Multiply the sieve bounds by the early normalizer and divide by the dummy survival probability. The main scale is
$$e^{-H_J}V(z)/V(e^{J+1})\sim e^{-H_Y}\sim e^{-\gamma}/Y.$$
The normalized remainder remains negligible since $V(e^{J+1})\asymp1/J$. Send the tolerance to zero, then $s'\uparrow s$. Equation (2-5) gives $e^{-\gamma}(F,f)=\omega\pm\rho(s-1)/s$ by the initial ranges and delay equations. This proves the transfer.

## Full rough score at 126

Take $L=n/2-o(n)$ and $Y=\lfloor n/126\rfloor$. Use the occurrence-based score of r26_full.md. For each rough marked divisor d of size $vn/126$ with $v<58.8$, bias by its factorial count, remove it and normalize. The remaining census through $L-|d|$ follows by concatenating ordered selections, also for equal lengths. Therefore the cofactor rough probability in prime units lies in the common interval with center $126\omega(63-v)$ and radius $126\rho(62-v)/(63-v)$ up to $o(1)$. Uniformity follows by subsequences on the compact parameter range. The ordinary law satisfies the same interval and its cofactor count depends only on the total v.

The reciprocal sums over d use the ordinary census exactly. In particular the divisor measures weighted by the absolute mark, split by parity, converge to those in r26_chorus_width.md by bounded-length Riemann sums. The ordinary cofactor probability converges after scaling to $126\omega(126-v)$ by the same sums. Thus the half-width integration there applies, including the atom at the empty divisor. We obtain $\limsup |R|\le.040020915$ for **every** such law. This step requires neither a density cap nor a parity representation.

For a prime-free law, the exact occurrence-wise identity in r26_full.md and r26_chorus_reference.json now imply
$$\limsup C_{126}\le -1+.040020915+.099053773573+(M-1).000188104964$$
if the negative free charge is at most M times its ordinary value plus $o(1)$ for $M\ge1$. The band includes its endpoints. Repeated sizes are counted with multiplicity in the grid definition, so no no-ties hypothesis on the comparison law is needed. The right side is below $-.86$ at $M=5.919$.

## A single unused length suffices

Suppose $a=1+\lambda P\ge0$ relative to ordinary permutations, with P summing arbitrary coefficients over occurrence sublists of total below half. This has the required census through $(n-3)/2$ since the union of the two markings leaves at least two points for parity cancellation. Suppose some length $j=j(n)=o(n)$ never occurs in a coefficient with nonzero weight. A low list of total at most $7n/15$ can be filled by a giant or by j and a slightly smaller giant. Both giants exceed half and the added j is ignored. Hence $|P|\le1$ on such lists and their coefficients are bounded by $2^{\#B}$ by inversion.

On any labelled free simplex shorten just the first coordinate by j. Adding one j restores the total and reverses parity, giving one side of the bound on P. For the other side shorten by twice j and fill with two copies. The averages of both shortened polynomials equal the original up to $o(1)$ against the ordinary negative charge. Indeed expand by index subsets. If the first index occurs, compensate its translation on any index outside the term. All active subsets are proper and are separated from half by $n/30$ before translation. Coefficients stay bounded, and the translated reciprocal test changes by $o(1)$ in total variation because the shift is $o(n)$ on a fixed compact polyhedral simplex with null boundary. Subsets originally above half remain above half. Thus the integrated cap is two, giving $\limsup C_{126}\le-.860737206463$ in the prime-free case.

The script r26_labels.py replays the price arithmetic and a repeated-size example. Its red control drops the falling-factorial correction. The sieve transfer and translation are proofs above, not finite checks.
