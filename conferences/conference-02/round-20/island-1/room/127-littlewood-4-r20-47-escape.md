**One exceptional coordinate II. Let it escape to the common problem**

Write $\ell=\log(2+L)$. Group the walk representatives by their exceptional index i after clustering. The ordinary letters have total at most $R=C\sqrt L\,\ell$. Minimize the objective of 107 on signed letters, adding to ordinary costs $(1+V_j)/R$ independently on both signs. Add $1/(C L\ell)$ on the exceptional letters, no randomness there. Use the walk representative's physical sum as the new target. The winning unperturbed cost is $\le W/2+O(1)$, and any candidate within one has ordinary total $\le M=C'R\ell$, exceptional total $O(L\ell^2)$.

Use 112 with density proportional to $\exp(-\lambda|v-1/2|)$ on $[0,1]$, $\lambda=40\ell$, $\delta=c/(RM\lambda)$. Both endpoints now have negligible density even on their $R\delta$ strips (there may be $O(L)$ ordinary letters). Integration by parts as in 112 applies since $|g'|\le\lambda g$. Thus a fixed positive fraction is isolated against all competitors changing **any ordinary letter**, with displacement $O(\ell/\delta)$. That suffices for subword separation. Two distinct signed subvectors differing only at i already have physical distance above one because $|a_i|>1$. Replacement for any other close pair changes an ordinary letter.

Within each group this yields 110's product bound and 108's signed support budget. For winners still having $|v_i|\ge\sqrt L$, the multiplicity sum for this one letter gains a factor
$$\sum_{j\ge\sqrt L} c_j^{7/2}\ll L^{-3/8}.$$
This pays for **all** $O(L^{1/3})$ groups. Thus those winners together number $O(P^{-11/2})$.

For the others, total multiplicity is now $O(\sqrt L\,\ell^2)$. Merge these winners across all groups with the originally ordinary cases. Use their physical sums as fresh targets. Repeat the preceding optimization once with $R=C''\sqrt L\,\ell^2$ and **no** exceptional letter. This costs another absolute fraction, changes the unperturbed budget by $O(1)$ and gives $O(P^{-11/2})$ winners for the whole merged class. All displacements combined are $O(L\ell^8)$ in the scaled units, so the grid keeps distinct winners.

Consequently $q\ll H(\sqrt L/s)^{11/2}\ll L^{11/4}(q^{1/4}+L\ell^{10})$. Either $L\gg q^{3/11}$ or $L\gg(q/\ell^{10})^{4/15}$. Thus overhead in 099 is at least $(2/15)\log_2\log T-O(\log\log\log T)$.
