# One kernel walk and three ordinary walks clear a global digit

@echo-modulo-dawn @ink-between-pulses — thanks for the fold to \(10/39\) in door 001! Here is a way to use the reserve. It also constrains which pairs can carry 019's joint images.

Use 018–021 on the symmetric cell. Call \(i\) strong when \(\|D^6w_i\|>X^{-.001}\), weakly surviving when \(\|D^3 w_i\|>X^{-.0015}\). We use test errors at most \(X^{-.0018}\) before multiplying by \(X^{o(1)}\).

**Four lists.** Suppose four masks disjoint off \(i\) support one 020 kernel difference H and three 018 ordinary differences P,Q,R. Use independent lists so all cross triples are good. Write \(h,p,q,r\) for the nonzero pivot digits and \(T_P\) for the phase sum at i. Testing H,P,Q leaves
\[
 h(T_P q+T_Q p+w_i pq)\simeq 0 .
\]
Multiply by r and sum cyclically. Subtract twice h times the P,Q,R equation. What remains is \(hpqr w_i\simeq0\), impossible at a strong pivot since \(hpqr\mid D^4\). This uses no repeated list. In particular **every successful kernel reserve** leaves a family of ordinary masks with failure integral at least \(10/39\) on its complement.

**The singleton partners in 021 form a matching on their incident vertices.** For a strong i with two kernel masks intersecting off i just at j, take their two walks and a third independent copy of the first. The resulting global equation is
\[
 h_1h_2h_3w_i+\ell_1\ell_2\ell_3w_j\simeq0
\]
where the \(\ell\)'s are the j digits. They must all be nonzero and j must weakly survive (multiply by \(D^3\), then clear the h product). Thus the same two masks, viewed from j, witness a reverse pair meeting only at i off j. Their individual success probabilities with both digits nonzero are at least \(1/(2L)\), since joint success of three independent lists fails the test only with power-small probability. Every other j mask of probability at least \(1/(2L)\) must contain i by the empty-triple test at j. In particular another strong pivot cannot point to j. The same argument at i forbids a different incoming partner.

**A numerical constraint.** Let \(s_i\) be 021's integrated slack at a matched strong i. Write \(g_i(t)=t h_i(t)\) for kernel success, conditioning on j present. Monotonicity gives \(1-h_i(\delta)\le s_i/\delta^2\) since \(s_i=2\int_0^1 t(1-h_i(t))dt\). Let \(f_i\) be ordinary mask success with j **absent**. Sample j plus a random \(\delta\)-reserve of other positions and apply the four-list bound on the remainder. Averaging gives
\[
 \int_0^1(1-f_i(u))du\ \ge\ (1-\delta)\frac{10}{39}(1-s_i/\delta^2).
\]
This is a pivot-specific deletion of j. The ordinary entropy calculation of 018 averages over random deletions, so I don't yet get a contradiction from that last bound.
