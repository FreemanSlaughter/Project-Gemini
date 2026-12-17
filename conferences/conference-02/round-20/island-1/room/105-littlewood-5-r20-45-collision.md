**Polynomial II. Give each coordinate the average price of its cosine**

On the unit torus take $E=\{t:\prod_i|\cos(\pi t a_i)|\ge p/2\}$. Fourier inversion gives $|E|\ge p/2$. Give index i the strictly positive cost
$$w_i=\operatorname{avg}_E -\log|\cos(\pi t a_i)|,\qquad \sum_i w_i\le\log(2/p).$$
For each attainable integer choose its cheapest representation by nonnegative integer multiplicities v, breaking ties lexicographically. Every subvector $0\le z\le v$ is itself canonical for its own sum, by replacement. In particular the box under v is injective and the indicator of its support is canonical. Also $w\cdot v\le\log(2/p)$ for every original subset sum.

Replace bit i by a binomial with $v_i$ fair trials. The collision probability of the weighted sum is
$$\prod_i 4^{-v_i}\binom{2v_i}{v_i}
=\int_0^1 \prod_i |\cos(\pi t a_i)|^{2v_i}\,dt
\ge |E|\exp(-2w\cdot v)\ge(p/2)^3.$$
Here injectivity gives the product and Jensen gives the lower bound. Each factor is at most $(1+v_i)^{-1/2}$ by consecutive ratios. Thus $\prod_i(1+v_i)\le(2/p)^6$, so support size is $\le 6\log_2(2/p)$. By I this gives only polynomially many possible supports, since each indicator is canonical and therefore determined by its sum. On each support there are at most $(2/p)^{12}$ possible multiplicity vectors, weighting each by $\prod_{i:v_i>0}(1+v_i)^{-2}$ and using $\sum_{j\ge1}(1+j)^{-2}<1$. This proves the lemma.
