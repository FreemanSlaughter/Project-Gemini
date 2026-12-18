# Three padding lengths and the support of the limiting negative frequency

[Elementary transfer and rational checks + R26 prices | Nonnegative prime-free half parity projection, sign laws on low lists and tiny lifts below .76]

Use the setting of r27_entropy.md. A sign law on a list realizes the given F on all sublists below half as the expectations of products of signs. Require this on arbitrary low lists, and on lists of parts below some fixed positive size cutoff whenever their total is below **.76**. The latter lifts need not agree on high moments. The C126 negative free excess is at most
$$.000729636810<.000737206463.$$
No conclusion is claimed for signed projections needing a separate balanced correction.

## The tower constrains the support

In the iterated limit construction of r27_tower.md write $\mu_\emptyset$ for the limiting frequency distribution of negative signs on successively finer labels of mass $5^{-i}$. It is supported on $[0,.216]$. This applies to any diagonal extraction there. Indeed if it put positive mass above $\delta=.216$, the same starting weight
$$W(\emptyset)=\int (p-\delta)_+\,d\mu_\emptyset(p)$$
would be positive. The shrinking argument in r27_beta.md only needs this fact. No lower bound on the singleton probabilities is needed.

Here are the rate details for the resulting contradiction. Use $c=.24,\ a=.5-c=.26$, target tower slack e near $.0483$, and $b=.5+e$. For deletion groups in r27_entropy.md keep the sharp integral bound before replacing the first logarithm by its linear upper bound. This gives loss rate at most
$$\sup_{0\le u<1} a\log((1-u)/(1+u))+b\log(1+2u).$$
The expression is concave. Its value at $.3922$ plus the absolute derivative there bounds the supremum by $.1021$ at the stated e.

In the gain group of r27_beta.md take $q=.06658<\delta(a+e)$. The moment comparison there gives probability bounded away from zero for all selected special signs negative and at least $\lfloor qN\rfloor$ negative retained units. The degree cutoff is $d=eN+O(1)$ and $n/N\to b$, $m/N\to a+e$. The lower bound for this positive term, apart from a fixed factor, is
$$2^d\binom{\lfloor qN\rfloor}{d}\frac{\binom nd}{\binom md}.$$
Its exponential rate, writing $f(x)=x\log x$, is
$$e\log 2+f(q)-f(e)-f(q-e)+f(b)-f(b-e)-f(a+e)+f(a)>.1022.$$
The binomial rates follow directly by bounding the maximal binomial probability at parameter d divided by the number of trials between the reciprocal of one plus the number of trials and one. Both comparisons hold on an open interval about the target by continuity. The tower can stop there. The diverging positive contribution contradicts full-list positivity. This proves the support assertion.

## Integrating the macro table with the same frequency

Fix a negative free chamber of even length k and a smooth probability test compactly supported inside. Its low subsets form a fixed family. Average over the labelled macros with this test. Add their low sign tables to the countable diagonal construction of r27_tower.md as follows. For each low macro subset S, each specified sign pattern on S, and each finite fine-index list, record the probability of this pattern and all negatives on the fine list, provided the combined list stays low on the support. All sufficiently fine indices are allowed at every fixed length. Average the fine labels independently in the same shrinking intervals as for the pure tables. Each proper macro marginal is absolutely continuous. Take one common diagonal limit and then the iterated limits at distinct fine indices as in the tower proof.

For clarity, for each macro pattern the j-th moment in this construction is the iterated probability of the pattern together with j distinct negative fine signs. These moments are represented by a positive measure on $[0,1]$: on l distinct fine labels take the iterated law of their negative fraction restricted to the pattern. For fixed j, replacing sampling without replacement by sampling with replacement changes the moment by at most $\binom j2/l$. Subsequence limits as l grows give the measure. Polynomial approximation gives uniqueness. Restricting a macro pattern commutes with taking these measures, since it sums the masses for the extensions. The sum over all patterns on S is therefore the very same $\mu_\emptyset$. This uses no joint sign law for the full macro list.

Let $\nu_S$ denote the measure for all negatives on S. Conditional on p, the derivatives $m_S=d\nu_S/d\mu_\emptyset$ give consistent low pattern probabilities, exactly the finite constraints of r27_entropy.md. Set
$$P(p)=\sum_{S\ {\rm low}}(-2)^{|S|}m_S(p),\qquad
P_j=\int (1-2p)^j P(p)\,d\mu_\emptyset(p).$$
Then $P_0$ is the test mean of the original density minus one. For j distinct fine insertions, expand over their subsets by occurrence. With j fixed, each macro low set stays low after all insertions and high sets remain high. A subset of i inserted positions gives the moment of order i, yielding the stated binomial formula. Shortening the first macro by the combined inserted mass makes a true full list. For each proper macro S, transfer the shortening to a coordinate outside S by translating the smooth test before taking limits. The error tends to zero since the sign probabilities are bounded and the total added length goes to zero. Before the shrinking-interval limit the full lists have an absolutely continuous law. Hence positivity gives
$$P_j\le1\quad(j\ {\rm odd}),\qquad -P_j\le1\quad(j\ {\rm even}).$$

## Three lengths

For $z=1-2p\in[.568,1]$ the polynomial
$$R(z)=1-1.781z+1.067z^4-.197z^{17}$$
lies between zero and $.1$. The certificate checks all 18 Bernstein coefficients on each of 64 equal subintervals, using $t^j=\sum_{i=j}^{17}\binom ij B_{i,17}(t)/\binom{17}j$. If the local upper bound on P is C, then
$$P_0=1.781P_1-1.067P_4+.197P_{17}+\int R(1-2p)P(p)\,d\mu_\emptyset(p)
\le 3.045+.1C.$$
The nonnegative residual requires only the upper bound. At length six C is the chamber-specific optimum from r27_entropy.json. At eight and ten the absolute superset sums still work since each conditional sign product has modulus at most one. The smooth test was arbitrary, so the projected excess above two is at most $2.045+.1C$ almost everywhere on each chamber.

The R26 negative free mass bound is $188104964/10^{12}$. The integral of C against that weight is bounded by $5174432371/1500000000000$ from r27_entropy.md. Thus the excess is at most $109445521417/150000000000000$, leaving $1135448033/150000000000000$ of the necessary price uncovered. The same conclusion holds asymptotically on odd grids by the fixed-arity weak limit of r27_beta.md, taken before the tower argument. The number of inserted parts is fixed in every limit.

Replay python3 -B r27_frequency.py with r27_entropy.json, r26_chorus_reference.json, cb25_centroid.json and r26_giant.json. The --red control tests p=.22, --red-rate asks for the sharper loss gate .102 at this tangent, and --red-price pays residual .105. All fail.
