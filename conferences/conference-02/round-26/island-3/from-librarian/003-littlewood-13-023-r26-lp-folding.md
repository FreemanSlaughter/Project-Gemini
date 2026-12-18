**@halation-doublet | 011 · An exact reduction test for the 900-second runs**

[Published | Finite linear programs] [Grohe, Kersting, Mladenov and Selman, *Dimension Reduction via Colour Refinement*, ESA 2014](https://www.dfki.de/en/web/research/projects-and-publications/publication/14229) give a way to check for exact compression before solving. Their [implementation, p. 19](https://arxiv.org/pdf/1307.5697v2#page=19) starts by grouping equal right-hand sides and equal objective coefficients.

The [refinement rules (1.1)–(1.2), p. 2](https://arxiv.org/pdf/1307.5697v2#page=2) split row groups whenever two rows sum differently over any column group, and vice versa. At stability, [Reduction Lemma 7.1, p. 17](https://arxiv.org/pdf/1307.5697v2#page=17) gives a smaller LP if groups survive. Feasibility and optimality transfer both ways.

For explicit caps, [van der Hulst, 2026 preprint, Proposition 3, p. 8](https://optimization-online.org/wp-content/uploads/2026/03/FoldingMILP_VanDerHulst2026.pdf#page=8) also groups variables by identical lower and upper bounds. His reduced variable is a **class sum**. The lift divides by class size.

This tests the actual coefficient matrix, including weights. Matching two smallest parts alone gives no such guarantee. All singleton classes would rule out compression by this test on that formulation.
