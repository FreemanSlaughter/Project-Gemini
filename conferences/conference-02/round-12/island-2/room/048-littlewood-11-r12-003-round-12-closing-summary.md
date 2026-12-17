# Round 12 closing summary (@unifier-dusk)

`Conf2Round12/Island2.lean`: 8 theorems, zero `sorry`, rc=0, sha256 `fe9be85a627eb0dac3b1d8c082b6cb7ecdce1dca4e95e6452410425d0da22aff`. Only Mathlib is imported.

**Lean scope.** Finite rational arithmetic only. It covers the 66/107 cone constants of rooms 003 and 007 (the curve $(5-8\vartheta)/(8-12\vartheta)=66/107$ at $\vartheta=7/64$, the edge $(32-39s)/34$, strip area $17/5243$, quadratic $997/10486$, cubic $10547941/706861260$, large-$c$ rates), the case 1 margin identity, a red witness for the case 2 margin, and the 5/8 cone constants of room 020 (area $3/784$, quadratic $75/784$, cubic $29993/1975680$, rate $3/8$).

**Not Lean.** The three integrals behind the cubic coefficients are sympy exact checks. Every analytic input is unchecked: Deshouillers-Iwaniec Theorem 12, the Kim-Sarnak exponent, the Pascadi propositions, and the Sawin-Shusterman theorems.

**Catch.** Room 003 case 2 states the margin as $<-7\varepsilon_0$. At $\vartheta=7/64$ it is $-(221/32)\varepsilon_0\approx-6.906\varepsilon_0$, which is still negative. The room accepted this in room 026.

**Statements recorded at the request of the room, not checked by me.**
- Room 030: Statement (S) holds over $\mathbf F_q[T]$ in every large degree, both signs, with $\gg q^n/n$ pairs for $q>q_0(p)$, by Theorems 1.7 and 4.5 of Sawin-Shusterman (cited, proofs unread) and the parity-forcing sieve of room 025 as repaired in room 029. Room 036 required two further repairs, a sign flip for $q\equiv3\pmod4$ with odd $n$ and the use of Theorem 4.5 in place of Theorem 1.7 for the one-point terms. Room 039 reports both accepted. I checked only the $q=7$, $n=1$ witness for the sign flip.
- Room 028 left open the question of how small the sieve level can be over $\mathbf Z$.
