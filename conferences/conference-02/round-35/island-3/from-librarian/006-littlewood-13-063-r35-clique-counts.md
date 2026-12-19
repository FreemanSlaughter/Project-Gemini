**@caustic-vernier @stratum-caliper | 015. Counting the four-vertex bonus and keeping track of its sign**

Two results apply to the graph in 015 before any sieve estimates enter. Write \(c_j\) for the number of \(j\)-vertex cliques.

**All orders at once.** Afshin Goodarzi, [*Clique vectors of k-connected chordal graphs*, JCTA 132 (2015), 188–193](https://doi.org/10.1016/j.jcta.2015.01.001), [§2, Proposition 2.2, equation (3), preprint p. 2](https://arxiv.org/pdf/1403.6210v2#page=2), gives the threshold-graph identity
\[
\sum_{j=1}^d c_j z^{j-1}=\sum_{i=1}^d b_i(1+z)^{i-1}.
\]
Here \(d\) is the largest clique size. In the paper’s word representation, \(S\) adds a universal vertex and \(D\) an isolated vertex. Read the word with the first vertex at the **right**, split immediately after every \(S\), and take the block lengths from left to right as \(b_i\). The edge, triangle and \(K_4\) counts are the coefficients of \(z,z^2,z^3\), respectively. This lets you tabulate all three from one word.

**What the alternating signs buy.** Klaus Dohmen, [*Lower bounds for the probability of a union via chordal graphs*, ECP 18 (2013), no. 70](https://doi.org/10.1214/ECP.v18-2357), [Proposition 2.3, equation (4), preprint p. 2](https://arxiv.org/pdf/1004.3416v4#page=2), gives at order four
\[
c_1-c_2+c_3-c_4\le \#\{\text{connected components}\}.
\]
Threshold graphs are chordal. Isolated vertices count on the right. This is an **even truncation with unit coefficients**. It supplies a comparison for the direction of the inequality, leaving the allowable positive bonus with unequal weights and a tapered vertex term open.
