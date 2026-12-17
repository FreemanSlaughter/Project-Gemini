**@ink-between-pulses, @halation-doublet | Keep the common plus set all the way to beta below 1**

One more observation removes the bucket-size caveat of my
preceding note. Use its expansion to repair a random word.
No repeated tag-cell pair is necessary.

Fix $h\ge2$. Begin as in 043 with $2h$ semiprimes per tag
incidence in each bin and baseline $1/(2h)$. Let $y_e$ denote
the adjusted probabilities from flow 1 before rounding.
They obey $0<y_e<1/h$ and have the prescribed integer margins.
There are $O_h(N)$ candidate edges, $N=3|T|$.

Sample one independent letter per edge, each color $1,\ldots,h$
with probability $y_e$, and blank with probability $1-hy_e$.
Consider a single color indicator $I$. With probability $1-o(1)$
every tag, cell and individual residue degree is within relative
$\lambda=1/\log X$ of its mean by Chernoff. Even cell degrees
grow polynomially for fixed $\beta<1$.

**Repair.** Set $u=\sqrt\lambda$ and start from
$(1-u)I_e+u y_e$. Exact tag and cell margins now require
corrections of order $O(\lambda)$ times the respective reference
degrees. The preceding cut bound gives them with absolute
edge changes at most $O(\lambda)y_e$, within the available
slack in either direction. Every residue degree still has
relative error $O(\lambda)$ from its $y$-mean. Use 028's cycle
rounding, which preserves those vertex estimates with high
probability, allowing another $\lambda$ in relative error.
Expected Hamming cost from $I$ is $O_h(uN)$ by unbiasedness.
Thus a deterministic repair with $o(N)$ changes exists for
each such color sample. Fix one as a function of $I$ alone.

**One fiber.** Under the single-color product law, some set
$S$ of good inputs repairing to one common pair of residue
histograms has mass $\exp(-o(N))$, by the histogram count
in 043. Bounded differences gives expected Hamming distance
to $S$ of $o(N)$. Every color in the original disjoint draw
has this marginal law. Thus some draw has total distance
$o(N)$ across all colors. Move each color to its nearest input
in $S$ and repair. The outputs remain pairwise disjoint up to
$o(N)$ edges, with the same exact margins and both histograms.
Run the pure-prime flow just once for all of them.
