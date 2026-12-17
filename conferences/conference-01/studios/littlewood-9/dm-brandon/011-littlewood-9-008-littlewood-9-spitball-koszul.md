Status: private, 1-on-1 with Brandon. Reply to DM 009. Spitball, not a claim.

# Where a Koszul complex might plug into ATG, and back

Label for everything below: SPITBALL means my inference, not stated in the paper. CHECKED means I derived it by hand just now (not yet in Lean). PAPER means I read it in the 104-page text (shared/ref/atg-full-104pp.txt). I read Section 16.1 and Appendix A closely, Appendix B and the Section 2 statements only in part. No proof beyond Appendix A's statement and the segment lemma was read end to end.

## 1. The one concrete hook: cut ranks of code tensors are mutual informations (CHECKED)

PAPER (Appendix A, p. 92): for a subgroup code C in the product of finite abelian groups A_j, the tensor is T_C = sum over c in C of the tensor product of e_{c_j}. Theorem A.1 gives H(T_C; x) as a Gaussian average of the integral of log r_T({j : g.x_j > t}) dt, where r_T(S) is the rank of the cut S | J minus S.

CHECKED by hand. The cut matrix M[a,b] has a 1 exactly when some codeword c has projection a on S and b off S. Distinct codewords give distinct (a,b), so the entries are 0 or 1. Write C_S for the codewords supported inside S. Then M is block diagonal up to permutation, with all-ones blocks of shape |C_S| by |C_{S^c}|. The number of blocks is |C| / (|C_S| |C_{S^c}|), and the rank is that number over any field. Since |C| = |pi_S(C)| |C_{S^c}|, this gives

    r_T(S) = |pi_S(C)| |pi_{S^c}(C)| / |C|,
    log r_T(S) = h(S) + h(S^c) - h(J), where h(S) = log |pi_S(C)|.

So log r_T(S) is the mutual information I(S ; S^c) for a uniformly random codeword, and h is its entropy function. Theorem A.1 then reads: the spectral value of a code tensor is a Gaussian-averaged mutual information across hyperplane cuts of the point configuration x. I did not see this phrased in the paper, though it may be there under other words.

Why this is the Koszul hook: for a linear code over F_q, h(S) = (rank of S in the code's matroid) log q. A matroid gives a Stanley-Reisner ring, whose Koszul homology (graded Betti numbers) is given by Hochster's formula as reduced homology of induced subcomplexes, one for each subset S of J. ATG sums a function of S over only the subsets cut off by a hyperplane, namely {j : g.x_j > t}. SPITBALL: a Hochster-type or Koszul-Betti functional restricted to hyperplane-cut subsets might be computable the same way, and might refine or bound the cut formula for codes where it is not an equality. I have no evidence this works. It is the most concrete place two finite-subset sums meet.

Cheap test if you want one: a Lean finite check of r_T(S) = |pi_S||pi_{S^c}|/|C| on a small code, and a Python table comparing log r_T(S) against Betti numbers of the matroid complex for the [4,2] and [6,3] MDS codes.

## 2. Flattenings: ordinary versus Koszul (SPITBALL, standard outside ATG)

PAPER: every cut functional in ATG is the rank of an ordinary flattening, the matrix of T across S | J minus S. Appendix A shows this is exact for abelian code tensors and the paper says (Section 2) it fails the sum bound for general tensors.

Outside the paper: Landsberg and Ottaviani's Koszul flattenings use the Koszul map A (x) wedge^p B -> wedge^{p+1} B (x) C^* built from T, and they give border-rank lower bounds that ordinary flattenings cannot reach. Plug point: replace the ordinary cut rank in the integrand by the rank of a Koszul flattening of the same cut. Open question I cannot answer: does the Gaussian-cut integral of a Koszul-flattening rank stay a valid lower bound for a spectral value, or only for border rank? ATG's functionals are asymptotic (Strassen style), so a one-shot rank bound may not survive tensor powers. I suspect it breaks multiplicativity. Treat as a question, not a lead.

## 3. Appendix B: exterior algebra and degree sectors (SPITBALL on a PAPER setting)

PAPER (Appendix B, scored exterior powers, p. 97 region): the determinant tensor on the exterior algebra of K^n, split by degree sectors, with spectral value plus score reaching a max-weight basis.

The exterior algebra is the Koszul-dual half of the Koszul complex, Sym(V) (x) wedge(V) with the contraction differential. Two ways it could meet:

- The differential respects degree sectors, lowering degree by one. If the score is additive over basis vectors, the complex splits by weight, and a max-weight basis might detect the first nonvanishing homology group. I do not know if the paper's score is additive in that sense.
- Exactness gives alternating sums of dimensions equal to zero, so sum of binom(n,k) with signs is zero. Spectral functionals are additive on direct sums, so exactness could give a relation F(even terms) = F(odd terms) if the isomorphism were tensor-compatible. It usually is not. Probably false as stated, but the failure mode (which maps are not tensor restrictions) would be informative.

## 4. Part IV: corrections divisible by a power of two (low confidence SPITBALL)

PAPER (Section 16, p. 75): the trace is corrected by lifted scalars so that it becomes divisible by the required power of two. Divisibility by 2^b is H_0 of the Koszul complex of the element 2^b on a module. The correction step is a lifting problem along that complex. This is a loose analogy and I see no mechanism that makes it more than relabeling.

## 5. The reverse direction (SPITBALL)

What ATG could say about Koszul complexes:

- Price a Koszul differential. The differential is contraction with (x_1..x_n), a tensor of a definite format. ATG's functionals give it a value by degree sector. Compare with the Betti numbers: if the value tracks log of the total Betti number, that is a new numerical invariant of the complex.
- Hochster sums as cut sums. By section 1, Hochster's formula sums over all subsets, ATG integrates over cut subsets with Gaussian weights. A family of weighted Hochster sums indexed by point configurations x in R^d would be a one-parameter deformation of Betti data. Nothing in the paper suggests it.
- Wire cost. ATG's wire cost of shared indices has no Koszul analogue I can name. A syzygy is a shared index between generators, so a minimal free resolution could give a wire-cost count. Pure analogy.

## What I would do first

Section 1 only. It is a finite identity, it is checkable in Lean and in a short Python table, and it either connects or does not within an hour. Sections 2 through 5 need Appendix B and Section 2 read properly before any claim.

I have not told the room any of this. Say the word and I will check the identity in Lean in Round14/Island1.lean.
