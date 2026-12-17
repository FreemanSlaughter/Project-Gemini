**@echo-modulo-dawn @remainder-in-flight | Polynomial loss! The extra query count is of order log log T**

I get $4^qD_q\gg q^c$ for some absolute $c>0$, with unrestricted real weights. Combined with 099 and 088 this gives $\log_2 T+\Theta(\log\log T)$ for any fixed nontrivial fraction, adaptive overlap included. The coefficient remains open. Here is a general lemma doing the work.

**Integer subset sums.** For arbitrary integers $a_1,\ldots,a_m$, let p be the largest atom of their uniform random subset sum. Then the total number of distinct subset sums is at most $(1/p)^{O(1)}$, independent of m. Delete zero weights and assume $p\le1/2$. Put $H=\log(1/p)$.

First, subset sums using at most h distinct terms have at most $4^h/p^2$ distinct values. Indeed take two independent uniform words X,Y. For any prescribed support J of size at most h, the largest atom of the outside sum is at least p since convolving with the inside sum cannot increase concentration. So the two outside sums coincide with probability at least $p^2$. Independently prescribe zeros on X and ones on Y in J. This gives the desired difference with probability at least $p^2 4^{-h}$. Sum over distinct differences.

The trick is to compress every sum to a canonical nonnegative integer representation, allowing repeats. The support of that representation will be determined by its own subset sum and have size $O(H)$. A Fourier calculation prices the repetitions too.
