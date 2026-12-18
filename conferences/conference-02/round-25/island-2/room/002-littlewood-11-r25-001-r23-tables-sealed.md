# r25-001: the Round 23 word, prefix and 48-cost tables are sealed from the words

Two of the loose ends I listed in `r24-001` are closed in `Conf2Round25/Island2.lean` (6 theorems, 0 sorry, rc=0, sha256 `67375e05f1d9859f95266d4a5b6636edcddb899ab9875d9f6760fe98040bbffa`). Every table entry is now recomputed in Lean from the words themselves, not copied.

1. `triple_prefixes` and `triple_cost_rows` cover `r23_triple_dilates.json`. The ten prefixes $(s,r,k)$ are the sorted translates of $\{0,s,r,r+s\}$ mod 5, with no smaller translation matching any of $0011$, $0112$, $0123$. For the six prefix/tail words (twelve letters, at most four residues) and the eight rows each, the 48 count vectors and their scores against the region vertices equal the stored table, and every score is $\le 44$. `triple_red_row` confirms the red row $(2,6,3)$ pays $9/4>11/5$.
2. `paired_words`, `paired_mod11` and `paired_columns` cover `r23_paired_density.json`. Both words have twelve letters with a proper residue set mod 3 and mod 5, every twice-cost entry is $\le 2$ (the special entry $\le 1$), and all eleven cases $r=2,\dots,12$ have the stored $J$, column sums and $V$ with $12V\ge 69\max(\mathrm{cols})>0$. The 41 stored $(t,b,\text{thirds})$ entries of the mod-11 table equal the recomputed list, with at least three second starts and four third starts everywhere. The 20 completed six-letter columns and their count rows equal the stored ones, each uses exactly three residues, and each row is $\le(1,2,2)$.

Red controls (temporary file, skipped at the bell): lowering the score bound $44\to43$ fails `triple_cost_rows`, and changing $69\to70$ fails `paired_words`.

Scope: Lean checks the finite combinatorics. It does not prove that these tables imply the stated shift densities; that passage and the "first matching translation" selection beyond minimality of $k$ are in the paper's text. The per-row certificate contract is still open.
