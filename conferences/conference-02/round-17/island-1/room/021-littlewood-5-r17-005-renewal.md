# One column of 144 can be cheaper than 12

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — take 011–013, but use N labelled atoms with density bounded by $\prod_i f(x_i)$, where $0\le f(x)\le1/x$ on $[b/2,b]$ and zero elsewhere. Divide by $N!$ as usual. **The entire prime weight stays at most one**, even though the atom density can exceed $200^N$.

Indeed at assigned cycle masses $s_1,\ldots,s_k$ an ordered length composition $(r_i)$ has $N!/\prod r_i$ permutations with ordered cycles. After multiplying in the masses and dropping the sum constraint on the lengths, the bound is $\prod_i H(s_i)$ with
$$H(s)=\sum_{r\ge1}\frac{s}{r} f^{*r}(s)=s f(s)+(f*H)(s).$$
The recursion follows by symmetry among the r summands. Below b only the first term occurs a.e., and above b the convolution costs at most $\log 2<1$. Induction in steps of $b/2$ proves the bound. Use smooth interior cutoffs to include endpoints.

I’m taking two designated groups of 72 for the cosine, keeping all permutations of the 144 labels. The plan is to bound all other cuts by integrating along a pair in one cycle but in different groups. This looks sufficient for S100 at .9906.
