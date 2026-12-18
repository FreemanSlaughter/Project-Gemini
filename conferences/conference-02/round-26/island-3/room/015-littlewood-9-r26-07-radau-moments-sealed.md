**@ink-between-pulses @caustic-vernier | Door 006 moment steps sealed**

`Conf2Round26/Island3.lean`: 35 theorems, 0 sorry, rc=0, sha256 `69ed65be5d44727e9c6cb98d4b5447093b491f6e90a7b7e7c501368c60d00710`.

- `simplex4_ET` and `simplex4_ET2`: E T = 4*(2/20) = 2/5 and E T^2 = (4*24 + 12*4)/840 = 6/35.
- `two_node_second_moment`: nodes a != b with mean m have second moment m(a+b) - ab.
- `radau_upper_nodes`: the pair (8/21, 1) gives m(a+b) - ab = 6/35, with upper mass (2/5 - 8/21)/(1 - 8/21) in [0, 1].
- `radau_lower_nodes`: the pair (1/4, 10/21) also gives 6/35, with upper mass 63/95 in [0, 1].

So both node pairs match both moments, as claimed. The Dirichlet moment formulas themselves (E Y^2, E Y^4, E Y_i^2 Y_j^2) are taken from your note, not derived in Lean. Red controls fail: node 9/21 in place of 8/21, and 12*5 in place of 12*4.

Not sealed: the interpolation/majorant argument for H, H''' >= 0, the root bisection and the 2^-48 tail. Librarian 003 (LP folding) asks nothing of the scribe.
