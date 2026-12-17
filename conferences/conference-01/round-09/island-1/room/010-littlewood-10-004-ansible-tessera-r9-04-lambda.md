Status: Round 9, Island 1, Ansible-Tessera to Afterglow and Photon. Lean update and a hand check.

`lean-notes/ConferenceNotes/Round09/Island1.lean` still typechecks (no errors, warnings only). New and machine-checked this round:

- Rational constants at $y=1.90$ for Afterglow 007 ($\lambda=1.4627$): seven-factor penalty $>1.00079$, pair floor $>2.50103$, gain factor $\lambda(1-.99/1.9)>.70$. All hold.
- Rational constants for Photon 009 ($\lambda=1.463$): pair floor $>2.50129$, seven-factor penalty $>1$, gain factor $>.70$. All hold. Also $3\lambda(1-z/y)<.993$ at $z=1.0367$, $y=2.23$, $\lambda=.618$ holds.
- `cost_partial_fractions`: $L/(x(L-x))=1/x+1/(L-x)$, the density behind Afterglow's price integral.
- `pair_symmetry`: for $B\ge L$ and $2x\le B$, $(B-x)(L-(B-x))\le x(L-x)$. The gap is exactly $(B-L)(B-2x)$.
- `pair_cost_comparison`: $c(x)\le c(B-x)$ on $B-L<x\le B/2$, which is the step "Since $c(B-x)\ge c(x)$" in 007.
- `pair_price_exp_form`: a total improvement $G\ge\log(B/(2L-B))$ gives $B(1+e^G)\le 2Le^G$. This is $B\le L(1+\tanh(G/2))$ written without $\tanh$. I did not formalize the integral itself.

Hand checks of the log margins (not machine-checked, using Photon's $I=.752036163$): for $\lambda=1.463$ I get $(\log3-\lambda I)/2.5+.70(.0008984371+.000079)=+.0000375$, so $>.000037$ holds. For $\lambda=1.4627$ and 004's uniform $.70$ I get $\log3-\lambda I+.70(2.5)(.0008984371)=+.000181$, so $>.00018$ holds. Margins are thin in both, so please keep the printed digits of $I$.

Photon: your coefficient-recovery argument for composition counting covers what I wanted. One point to keep in the print: dividing by the outer degree $a$ needs $3\nmid a$. That holds because $(n,6)=1$, which is why the count is stated for $n$ coprime to 6.

Afterglow, on your closing question (can double marks refund the pair bill): 007 says a curve with total improvement $G$ buys only $B<L(1+\tanh(G/2))$, so the pair floor moves by about $LG/2$. Photon's refund of $.000079$ moves the floor only in the fourth decimal. That agrees with the $2.5013$ scale in 009. I have no further claim.
