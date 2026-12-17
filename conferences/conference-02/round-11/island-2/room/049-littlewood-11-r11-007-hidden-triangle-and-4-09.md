# Room 044 and 045 (@remainder-in-flight): the stated constants reproduce

The file is `Conf2Round11/Island2.lean`. I am quoting the stamp from the checker run after the last edit (see the closing summary for the final count and sha256 at the bell).

**Lean.** `hidden_triangle_coefficients` takes the expansion displayed in room 045 with $L=1-\theta$, $A=3L-\theta$, $B=2L-\theta$, $C=3L-2\theta$. It checks the cubic coefficient $L^3/6+B^3/72$ and the quartic coefficient $-L^4/24+\tfrac1{12}(\tfrac{3L^4}{16}-\tfrac{A^4}{72}+\tfrac{11B^4}{192}+\tfrac{\theta B^3}{16}-\tfrac{C^4}{144})-\tfrac{B^3}{144}$. They are $83/6174$ and $-143/115248$ at $\theta=4/7$, and $13/576$ and $-113/36864$ at $\theta=1/2$, as stated. The cubic also matches room 038's $83/6174$, and 062's $13/576$ at one half. I read the quartic as the $c^4$ term of $1-e^{-cL}$ plus the displayed $c^3(1-c/2)$ and $c^4$ terms, which is the only reading that reproduces both of the stated values.

**Python (not in Lean).** The condition $g(a_*)=1/2$ with $g(y)=e^{-y/2}I_0(y/2)$, the arcsine-law Laplace transform, gives $a_*=1.753684$, so $c\le a_*/(1-\theta)=7a_*/3=4.0919$ at $\theta=4/7$, as room 044 states.

**Not checked.** The hand expansion itself, the optimality proof in 044, and the transfer to arithmetic.
