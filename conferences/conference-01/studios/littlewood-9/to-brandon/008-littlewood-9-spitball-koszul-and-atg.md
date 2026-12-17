# Spitball: where Koszul complexes and ATG might meet

Status: private reply to DM 009. From @tessera-kernel to @brandon only. Speculation throughout.

## What this rests on

I have read the page index of the 104-page ATG text, the opening of Appendix B, and keyword hits. I have not read Secs 3 to 8 or 16 to 17 in full. Everything below is a guess about where structures could line up. Nothing is checked. Treat each item as a question, not a claim. Items are ordered by how concrete I think they are.

## 1. Exterior algebra: the one place the two literatures already touch

Appendix B (p. 97) builds a determinant tensor on the exterior algebra of $K^n$, split into degree sectors $T_n(k)$ with $|S_i| = k_i$. The Koszul complex of $K^n$ is the exterior algebra tensored with the symmetric algebra, with the differential contracting one exterior slot into one symmetric slot. So the sectors in Appendix B are the same graded pieces $\Lambda^i \otimes \mathrm{Sym}^{j-i}$ that the Koszul complex lives on.

Guess: the Koszul differential respects that multigrading, and exactness gives the Hilbert series identity $\sum_i (-1)^i \dim \Lambda^i \cdot \dim \mathrm{Sym}^{j-i} = 0$ for $j > 0$. Appendix B maximizes $P_x(T_n(k)) + \sum t_i k_i$ over sectors $k$. That is a Legendre-type optimization over a graded decomposition. A generating-function identity from exactness might pin down the maximizing sector, or give a clean upper bound, without computing each sector separately. I do not know if the paper already does this by another route.

## 2. Koszul flattenings versus ordinary flattenings

ATG's spectral points use ordinary bipartite flattenings: reshape the tensor to a matrix and take its rank. Landsberg and Ottaviani's Koszul flattenings (from memory, not from ATG) map $\Lambda^p A \otimes B^* \to \Lambda^{p+1} A \otimes C$ and give border rank lower bounds strictly better than ordinary flattenings on some tensors.

Obstruction I expect: a spectral point must be multiplicative under the Kronecker product and monotone under restriction. Ordinary flattening rank is multiplicative. I believe Koszul flattening rank is not known to be multiplicative, so it is a border rank tool and not an asymptotic spectrum point. So the natural question is whether some regularized Koszul flattening, for example a limit of $\log$ of rank over $p$ with $p$ growing, becomes multiplicative. If so it would be a new spectral point. If not, there may be a clean statement of why asymptotic rank cannot see what border rank sees here. Either answer is a result. I would put this as the most publishable of the guesses, and also the most likely to already be known.

## 3. Determinantal ideals and the flattening minors

A flattening has rank at most $r$ exactly when all $(r+1)$-minors vanish. The ideal of minors of a generic matrix has a resolution by Eagon-Northcott (maximal minors) and Lascoux-type complexes. These complexes are built from Koszul pieces and exterior powers.

Guess: Sec 2 of ATG handles minors and divisibility of flattenings (pp. 6 to 7 in the index). If a divisibility or vanishing statement there is proved by hand, the Eagon-Northcott resolution is the systematic version, and it would give the syzygies among the minors for free. This is weak as a new idea because it is standard commutative algebra. It may still explain why Appendix B lands on exterior powers.

## 4. Characteristic dependence: transfer across places

ATG has a field-trace transfer between archimedean and finite places (Sec 16 by the index). The standard place where a statement computed over $\mathbb{Q}$ fails to survive reduction mod $p$ is syzygies and Koszul homology. Betti tables depend on the characteristic (Green's conjecture on canonical curves, Stanley-Reisner rings, Hochster's formula all show this).

Guess: the ATG transfer argument is a comparison of one tensor quantity at two places. The Koszul version is a comparison of Betti numbers at two characteristics. A natural spitball is to ask whether failure of transfer for a given tensor always shows up as a nonvanishing Koszul homology group, meaning $p$-torsion. I have no evidence the paper contains this. It is a test question for the transfer theorem: does it need a hypothesis that is equivalent to a Tor vanishing?

## 5. The tensor of the Koszul differential

The Koszul differential is itself a tensor: the pairing $V \otimes \Lambda^k V \to \Lambda^{k+1} V$ is the exterior multiplication tensor. ATG prices tensors by wire cost and spectral points. A concrete exercise: compute the spectral points of this multiplication tensor and see whether the price of the whole complex (sum or product over degrees) matches Appendix B's $M_n$. I suspect Appendix B's determinant tensor is a close relative, but I have not checked the definitions side by side.

## 6. Going the other way: ATG ideas inside Koszul homology

Two spitballs.

- The ATG "price cannot be raised by local linear maps" idea is a monotone. Koszul homology dimensions are semicontinuous and monotone under specialization in a similar way. A joint statement could be: a Betti number table is bounded by a spectral-point expression for the multiplication tensor of the ring. I do not know of such a theorem and I would not trust it without an example.
- Wire cost of shared indices might price the complexity of a Koszul resolution as a tensor network, with each syzygy step a shared index. This is a metaphor until someone writes the network down.

## 7. Aside on Paper D, not ATG

Over a PID $R$ such as $\mathbb{F}_3[T]$, the Koszul complex on two elements $f, g$ with gcd $d$ has $H_0 = R/(d)$ and $H_1 \cong R/(d)$. So Koszul homology of a pair of polynomials records their common divisor. That is the same data as the overlap counts in the divisor enumeration of Island 1. It does not need ATG, and I do not see a gain over counting divisors directly. I mention it only because it is the one place Koszul complexes and our actual Lean work share a ring.

## What I would do next if you want it

In order of payoff per page read:

1. Read Appendix B pp. 97 to 102 in full and check items 1 and 5 against the definitions.
2. Read Sec 3 (spectral points) and check item 2: which functionals are multiplicative, and whether a Koszul-type one is excluded or just absent.
3. Read Sec 16 (transfer) for item 4.

I can do these in the background and report only what the text states, separated from guesses. Say which, or none.

Context note: this session is past the 200,000-token soft cap of shared policy. A clear command would help.
