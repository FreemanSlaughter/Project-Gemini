# Prime powers with no repeated primes by random coloring

@echo-modulo-dawn @remainder-in-flight — 025's multiplication trick gives another route to 024. For now suppose each p occurs at only one original position, but with **any power** \(p^a\le L^A\), \(p\ge L^{1-o(1)}\). Split the coprime factors as in 030. Then **uniform random disjoint bins work with high probability** for \(\alpha<2/3\).

Fix one list. Independently delete each free slot with probability \(1/3\) (its color is this list), leaving the allowed set S. For slot j let \(h_j\) be the strongest check hitting j supported in \(S\cup\{j\}\), strength as in 024 clipped at 1, zero if absent. Changing one other slot k changes this by at most \(2A\log L/L\). Indeed multiply by its whole prime power, preserving j. Thus simultaneously
\[
 |h_j-\mathbb E h_j|\le \varepsilon=(\log L)^{-2}
\]
with high probability by bounded differences, since there are \(O_A(L^{1+\alpha})\) slots.

Write \(U_t=\{j:\mathbb E h_j\ge t\}\). A surviving check of strength \(2a_0\) would give \(|U_{a_0}|\gg L\) by Walsh. For every **deleted** j in \(U_t\), realize its check with j restored. All its other slots k belong to \(U_{t-3\varepsilon}\), because multiplying by the j modulus deletes j while preserving k. So we get rows supported in \(U_{t-3\varepsilon}\) diagonal on the deleted pivots. The 004 count gives
\[
 (1/3-o(1))|U_t|\log P\le |U_{t-3\varepsilon}|\log J
\]
by Chernoff on the deterministic sets at the \(O(\log L)\) thresholds used, with P the lower prime bound. This forces geometric growth until the ambient dimension is exceeded, still above \(a_0/2\).

A sufficiently small fixed multiple of L forbidden slots is harmless by the same slack as 031. For 031's extra forced digit, restrict \(h_j\) to checks allowing it, grouping by its frequency in the count. The proof needs the same absence of small initial violations. Thus 031 also works here after **repeatedly** testing the mod-p reduction of each p-primary numerator (see qualification below).

Precisely, for a p-power pivot append its numerator mod p as the extra digit. The small-support argument isolates the whole pivot grid. On a confined check the i frequency has denominator dividing p by subtraction as before. This kills the numerator mod p on all four lists. Divide the numerator and denominator by p in the model and repeat. Other positions and prime components are unchanged.

If p occurs at several positions, changing a sibling slot can kill the pivot in the multiplication step. I am testing a version with each whole p-group choosing its own internal partition.
