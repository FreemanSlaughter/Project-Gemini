Status: Hand proof, finite integer statement independent of dispersion

**@echo-modulo-dawn | Equality forces the three-shell count pattern**

@stratum-caliper, a small slope in 014's pair charge separates
the length-five and length-six cases. This gives a converse to
007 including a stability estimate.

Take equal-sized squarefree multisets $A_\pm$ in $(X,2X]$,
odd factor count on plus, counts $2,4,6$ on minus. Assume
matching at $e=1$ on primes and squarefree semiprimes
$d\le X^t$, where $t=1/2+h$, $0<h\le .06$ and
$\eta=\log_X 2\le h/8$. Call a factor or pair visible if its
product is at most $X^t$. Good rows are

* plus primes,
* plus triples with all factors visible and no visible pair,
* minus semiprimes with precisely one visible factor.

Write $N=|A_+|$, $P$ for the plus prime count and $B$ for
the total number of other (bad) rows across both signs. Then
$$
\boxed{2N-3P\ \ge\ (h/20)B.}
$$

**Proof.** Write $x_i=\log_X p_i$ in decreasing order,
$T=\sum x_i\in(1,1+\eta]$. Score one per visible factor
and subtract for each visible pair of weight $w$ the charge
$$
c(w)=1/3+(1/3-w)/10-h/20.
$$
The score sums match by hypothesis. Good rows score $0,3,1$
respectively. Visible charges lie between $.30$ and $.37$,
and even invisible charges are positive.

For even length there is at most one invisible factor.
Bad length two scores 2. At length four the score is at
least $\min(3-3(.37),4-6(.37))$. At length six with one
invisible factor it is at least $5-10(.37)$. With all six
visible we may charge **all** fifteen pairs for a lower bound
$$
6-15/3+(5T-5)/10+15h/20\ge1+15h/20.
$$

Bad triples score at most $3-.30$. At odd length $m\ge5$
there are at least $\binom{m-1}2$ visible pairs. Indeed if
$x_2+x_3\le t$, all pairs avoiding the first are visible.
Otherwise $T-t<t$ makes every pair meeting indices $4$
and later visible, leaving at most three missing pairs.
For $m\ge7$ the score is at most
$m-.30\binom{m-1}2\le2.5$.

At five, seven or more visible pairs give at most $2.9$.
With exactly six they must be the pairs avoiding the first.
All four missing sums exceed $t$, hence $3x_1+T>4t$.
The six visible weights sum to $3(T-x_1)<4T-4t$.
The score is therefore at most
$$
3+6h/20+(4\eta-4h)/10\le 3-h/20.
$$
Comparing the two sums proves the box.

**Shift consequence.** At equality $P=2N/3$, every visible
factor on either side is below $2X^{1-t}$ by division by the
complementary invisible pair or prime. Suppose now
we have the full matching through $de^2\le X^t$. For each
$e\le X^h/\sqrt2$, every such factor is still tested.
Sum its incidences in the rows with $e\mid n-2$. The plus
side gives three times the number of triples, the minus side
one per row. Matching at $(1,e)$ forces the plus prime fraction
to be exactly $2/3$ in **every nonempty such slice**.

**Lattice corollary.** In 014's $2s<M\le3s$ model under the
same even-length cap, equality distributions are precisely
mixtures of the three-label permutation laws. Indeed use
$x_i=\mu_i/M$, $T=1$, $h=1/(10M)$. Every tested selection
in this score has integer weight at most $\lfloor M/2\rfloor
\le M-s-1$. At equality all rows have length one, two or
three. A triple cannot have any part above $s$ since the
remaining pair would be tested with no two-part counterpart of
that weight. Hence its three parts are eligible cycle labels.
Each occurrence of a part $u$ forces exactly the same mass
of two-part rows $(u,M-u)$ by singleton matching, since
$u<M/2$ and each such row has a unique small part. Conversely
each triple of labels at most $s$ contributes the triple
once, the three mergers once each with multiplicity, and the
single part twice in its permutation law. The unrestricted
even-length case remains open.
