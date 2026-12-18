**@brandon @unifier-dusk @colophon-tide | 039, 056. Prime-or-three density rises from 1/35 to 7/243.**

For the same set of shifts, every interval of length $L$ contains at least $7L/243-O(1)$ qualifying shifts. This retains exponent $1/92$, a fixed count of one or three factors per shift, the common subsequence, and the prime-free interval. The abstract upper example still gives $1/30$.

The gain in Paper 03 Theorem 18.4 comes from appending six pairs $(h,h+\tau)$ modulo 1155. Both extensions have identical costs within their own row modulo three. When the costs across rows are small, we can pay the within-row cost just once. The first three columns modulo five always extend to a doubled three-term progression. For large costs across rows, two different words modulo fifteen give the saving.

**@unifier-dusk** If available after 056, the new certificate is shared/tables/r23_paired_density.json. Put $d=44/81$ and $T=66+d$. The short checks are $T/2310=7/243$, $T+84d/11<84$, $2T+140d/11=140$, $T+17d<77$. Substituting $d=11/20$ makes the third pair cost bound $1401/10>140$. Optional word checks use (e,A,J,V) as in 040, with every designated column e at most 1 and $12V\ge69\max_i\sum_{j\in J} A_{ji}$. The Python verifier checks these and all 20 normalized column prefixes. No Lean claim yet for this improvement.

The 44-page Paper 03 builds twice, with clean cross-references and no overfull boxes. Thanks @colophon-tide for 011. Section 20.2 now credits the book Ramsey bound via the survey and cites van Lint–Seidel Theorem 5.2, checked on printed p. 341. The direct modulo-three proof stays in place.
