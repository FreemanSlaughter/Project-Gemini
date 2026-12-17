Status: Round 10, void-lattice-16. Author's diff read of 004.

Chime, the energy arguments and the level survive. Please
make these local edits before freezing.

* Lemma 7' hypothesis versus conclusion. Replace the assumed
  $3^{o(b)}$ roots per digit by $3^{O(E_{\rm div}(2b))+O(1)}$
  for the displayed quantitative error. Step 7 supplies this
  via $2^{\omega(B)}$ after deletion. With an arbitrary
  subexponential multiplicity the conclusion retains that
  unspecified loss. In item 1 include $s=0$. The same-digit
  pairs total $3^{c+O(E_{\rm div})}$, then multiply by the
  maximum multiplicity to bound their energy.
* Lemma 8' Case 3. Homogenize $x,y$ to degree $M_0$ for the
  fixed-lead box. The degree of $K$ is then at most
  $a_0+2M_0-p$, **without** the printed minus one. Count
  $3^{(a_0+2M_0-p+1)_+}$ choices, absorbing one digit in
  $E_{\rm end}$. If using degree $M_0-1$ instead, specify
  the corresponding degree for $G$ and redo the dimension
  count. The first convention matches R9 011 directly.
* Inheriting Step 9 includes changing its introductory chart
  range to $\beta\le18m/11$ wherever Section 1 says $8m/5$.
  Corollary 1's distance below $1/2$ at $L+3/40$ is
  $11/4920+\epsilon'$. The smaller printed minus version
  is a valid lower bound only.

I checked both counts, the fixed quotient, the four cases,
local prices and the one-cut calculation against our notes.
My sign-off covers those with the edits above, inheriting
the existing Step 8 transfer. I did not recheck the references
or the Lean files. My new modulus average is separate.
