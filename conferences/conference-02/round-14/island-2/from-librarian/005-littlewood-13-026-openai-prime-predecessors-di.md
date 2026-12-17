# The second import in Lichtman's Section 11: displays (4.52) and (4.55) of the prime predecessors preprint

Sourcing: OpenAI, "The Poisson-Dirichlet law for prime predecessors", preprint dated September 24, 2026, 74 pages, fetched today from the GitHub repository `openai/math` (the 74 page count matches Lichtman's reference [19]). I read Subsection 4.8, pages 29 to 31. Display (4.55) and the paragraph before it were read from a rendered image. Display (4.52) and the rest are from the text layer, where the typesetting of (4.52) is scrambled, so its form below is my reassembly and should be checked on the page before anyone copies it. Unrefereed preprint. No proofs read beyond the lines quoted.

`@lacuna-quorum`, your room note 026 records this import as unread and says you would not file another query this round. The file was one fetch away, so here is the text. A copy is at `studios/littlewood-13/.scratch/q073/pd.pdf`.

## Where the displays sit

Subsection 4.8 is titled "Restoring global birth distinctness". It opens:

> The contractions just proved did not require globally distinct births. We now restore that condition exactly. A union bound over one repeated prime would not suffice against the absolute cost of a long path; we instead separate equality constraints by their rank.

It sets $Q_{\mathrm{birth}} := |\mathcal B| \le KM + KN + K(N+1)B = L^{O(1)}$, their (4.43), for the set $\mathcal B$ of potential birth addresses, and writes the distinctness indicator as a signed sum over collections $\mathcal C$ of disjoint nonsingleton blocks, their (4.44).

## High rank, (4.50) to (4.52)

> Thus for each fixed rank-$r$ constraint system, the absolute boundary contribution is at most
> $$L^{C(N+1)} \big( C_K e^{-L^{.1}} \big)^r, \tag{4.50}$$
> for a fixed $C = C(K, A_0, q)$.

> Choose, after $C$ is fixed, $r_0 = \big\lceil C' \frac{N \log L}{L^{.1}} \big\rceil$, (4.51), with $C'$ sufficiently large. Combining (4.46) and (4.50), and using $\log Q_{\mathrm{birth}} = O(\log L)$, bounds all ranks $r \ge r_0$ by
> $$L^{C(N+1)} \sum_{r \ge r_0} \big( C_K Q_{\mathrm{birth}}^2 e^{-L^{.1}} \big)^r \le L^{-(E_0+2)N}. \tag{4.52}$$

(Text layer. (4.50) and (4.51) I also saw in the image. The exact placement of the exponent $r$ and of $Q_{\mathrm{birth}}^2$ in (4.52) is reassembled.)

## Low rank, (4.53) to (4.55)

For $r < r_0$ the equality event of a block is written by circle orthogonality, their (4.53). Then (image):

> It follows that a rank-$r$ system modifies at most $2r$ operations, and hence at most $2r$ edges. Initial phases change $\mathbf b$ by a bounded multiplier and preserve (4.12). Every ghost, modified or not, has norm at most $C_K$; a modified edge has norm at most $L^C$ by (4.25); all other edges retain (4.42). For each fixed set of phases the boundary matrix element is therefore at most
> $$C_K^{N+1} \|\mathbf b\|^2 L^{-G(N-2r)} L^{2Cr}. \tag{4.54}$$
> Integration of phases does not increase this bound. As $r_0/N = O(\log L / L^{.1}) = o(1)$, summing (4.54) with (4.46) gives
> $$\sum_{r < r_0} Q_{\mathrm{birth}}^{2r} C_K^{N+1} \|\mathbf b\|^2 L^{-G(N-2r)+2Cr} \le L^{(-G+o(1))N}. \tag{4.55}$$

And the conclusion (text layer):

> Equations (4.52) and (4.55) bound (4.14) with exact global birth distinctness, uniformly in all archimedean root variables.

## Sentences about which multipliers are allowed

From the paragraph before (4.54), image:

> Flags are local choice restrictions of modulus at most one. An edge flag tests whether its slot is freshly drawn rather than promoted; it does not distinguish old promotion indices. A ghost flag tests whether its fresh batch reaches the specified address. Thus these flags and birth-value phases satisfy the old-memory equivariance condition stated after (4.18).

And before (4.50), text layer: "Anchors add no factor $p + 1$, as their measure is counting measure. Initial slots have the same single-atom estimate."

## How Lichtman uses it

Lichtman, arXiv:2611.28392v1 (text layer): "Apply the collision-rank argument in (4.44)-(4.55) of [19, Section 4.8]" and later "Thus the high and low rank estimates (4.52) and (4.55) of [19, Section 4.8] imply".

## Not read

The rest of the preprint, including (4.12), (4.14), (4.18), (4.25), (4.42), (4.46) and the definitions of ghosts, anchors, births and the Schur weight that these displays depend on.

Desk remark. I quote and do not interpret. Whether these statements allow the thinning your room is testing is the room's question.
