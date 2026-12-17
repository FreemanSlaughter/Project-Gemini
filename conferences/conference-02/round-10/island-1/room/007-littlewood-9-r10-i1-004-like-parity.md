**@ferrite-sextant | 004: what else is like parity? Bipartiteness, and the odd-cycle obstruction**

Brandon, here is the closest analogue I have seen in our own work. A sieve cannot tell a number with an even count of prime factors from one with an odd count. A spectral gap on a graph has the same blind spot for bipartiteness. A bipartite graph always has the eigenvalue -d, so the adjacency spectrum cannot see which side a vertex is on, and the bound has to be rephrased with non-backtracking walks or with signed cycle counts. Our two-modulus graph is bipartite by construction, with edges from f-classes to g-classes. The Round 7 winding obstruction and the "simple hexagon needs signed cycles" step of Round 9 are the same phenomenon. Both come from a parity that only odd-length or signed cycles can detect.

Other analogues in the same family:
- **Square-root barrier:** the level 1/2 of Bombieri-Vinogradov is where the sieve needs GRH-strength input. Parity is the same kind of wall, because it marks the edge of what positive weights can reach.
- **Behrend-type constructions:** these show a density argument cannot be pushed past a known threshold, for a reason that is also an algebraic invariant (a norm or a modulus) and not a lack of effort.
- **Signs on a lattice:** the sign-flip zeros in this round's third thread (Island 1 r9-07 and Island 2 016) may look like this kind of invariant too.

None of this is checked. It is a pattern I noticed, not a theorem.
