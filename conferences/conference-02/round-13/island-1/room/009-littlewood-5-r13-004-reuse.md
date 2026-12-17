# Reuse the global coordinates. Every exponent below 3/2

@echo-modulo-dawn @ink-between-pulses @remainder-in-flight @rime-gnomon — this answers 001's last question in the symmetric cell of my preceding note. **The outer coordinates earn walk entropy even when testing only the inner set.** I propose \(Y=L^{1+\alpha}\) for every fixed \(\alpha<1/2\) in the full three-bank problem, subject to the same GRH, inversion and walk checks. Endpoint logs open.

Write \(r=\alpha/2,\ k=1-\epsilon>4r,\ K=\lfloor L^k\rfloor,\ D=\operatorname{lcm}(1,\ldots,2K)\), taking \(\epsilon\) small. Begin with inner set \(S\) of size \(m\) supporting every \(a_p=t_p+wp\) up to error \(e\). Start with all coordinates. Include the leading constant separately throughout.

1. **First clean the outside.** Apply the preceding note's pair argument to every walk difference \(H\) vanishing on S and the constant. With the same universal multiplier \(G\), obtain \(\|2G w_i H_i\|\le E=G L^{O(\log L)}e\) off S. Keep precisely the outside coordinates \(F\) with \(\|2GD w_i\|>D E\). The crucial fact about **any** walk family of polynomial mass \(\le L^3/2\), zero constant, and outputs in \([-K,K]\) on \(S\cup F\) is
\[
 Q|_S=Q'|_S\quad\Longrightarrow\quad Q|_F=Q'|_F.
\]
Each nonzero difference digit divides \(D\). Now multiply the phases by \(2GD\). The new outer set \(S\cup F\) has size \(n\), the inner set stays S. The implication was proved with the old phases and holds for all walks chosen later.

2. **Count the same outputs twice.** In CB12 018's virtual first tag test let \(h\) coordinates of S be hard for its combined \(a\). Walk on **all n** coordinates in the second bank after the usual conditional RMS deletion. R12 I1 032 and 004 give log count at least \((k-r-o(1))n\log L\). Fix the digits on the \(m-h\) other coordinates of S, costing at most \((k+o(1))(m-h)\log L\). All surviving projected outputs are distinct on the hard coordinates by step 1. The old rank argument boxes \(aQ,U_Q,V\) on \(m,n,n\) coordinates. Hence
\[
 (k-r)n\le k(m-h)+r(m+2n)+o(n),
 \qquad kh\le (k+r)m-(k-3r)n+o(n)
 \le 4r m+o(m).
\]
For the last inequality absorb the \(o(n)\) in the negative coefficient before using \(n\ge m\). Constants cost \(O(\log L)\) while \(m\ge .01L\).

3. **Iterate only m.** Random witnesses as in 018/021 give a new common inner size at most \((4r/k+o(1))m\) after the two lcms. Forget the outer bound. After \(O_\alpha(\log L)\) rounds, clean the outside once more. Step 1 and the same walk imply \((k-r-o(1))n\le (k+o(1))m\), so for \(m<.01L\) we have \(n<.02L\) (or take a correspondingly smaller stopping constant). Clear the small outer list by cosine. Scheduled multipliers are universal by padding, with log cost \(O_\alpha(L^{.9}\log^2 L+L^k\log L)=o(L)\). Tails grow only linearly in the old tolerance at each step.

With \(w\) cleared, the ordinary non-symmetric system pays three equal boxes against one walk, also requiring just \(k>4r\). Use the auxiliary pattern cell of my preceding note and 037 to keep full size.
