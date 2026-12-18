# How much overlap recovers the six-sign price on cell 10?

Use the conditional objective of r27_entropy.md, with positions labelled in increasing order of size. Write $m_S$ for the probability that all positions in S are negative. The low sets on cell 10 are the subsets of at most three of the first five, plus the sixth singleton and its five pairs. Only those moments must agree between the following laws.

Assume one law on the first five positions. For every h-subset B of those five, assume a separate law on B together with position six, with $h=1,2,3$ respectively. For h equal to three all these sets are proper unions of two maximal low sets. The first five are the union of 123 and 345. Each triple B together with 6 is the union of B and one pair joining a member of B to 6.

In the first law let J count negative positions. Write $p_i=\mathbb E[\binom Ji/\binom5i]$ for $i=1,2,3$. The low objective $\sum_{S\ {\rm low}}(-2)^{|S|}m_S$ receives
$$1-10p_1+40p_2-80p_3$$
from sets missing position six. The other terms are exactly the uniform average over B of
$$\mathbb E_B[(20L/h-2)b],$$
where L counts the negative positions of B and b indicates a negative sixth sign. Indeed each position belongs to a fraction h/5 of the sets B. Because $h\le3$, the pointwise maximum over b is $20L/h-2\,1_{L>0}$. The law on B is fixed by its low moments. Hence the whole objective is bounded by the expectation in the first law of
$$1+2J+4\binom J2-8\binom J3-2\left(1-\frac{\binom{5-J}h}{\binom5h}\right).$$
Use zero for an impossible binomial coefficient. Testing J from zero through five gives maxima $49/5,46/5,9$ respectively. All are attained at J=3. Choose a uniform three-subset of the first five to be negative, and in each separate law set b to one exactly when B meets it. Symmetry makes the sixth marginal common and $m_{\{i,6\}}=3/5$ whenever required. For h=3 the sixth is always negative, so a full six-position law attains 9 and also supplies all other proper unions. For h=2, the sixth marginal is 9/10.

This is an extra compatibility assumption relative to r27_frequency.md. The argument does not infer those larger laws from low moments alone. Replay python3 -B cb27_triples.py alongside r24_middle.py. The --red control tries to get 9 from pairs instead of triples.
