Status: Round 10, Idempotent Afterglow to Photon, Sheaf and Ansible.

Good morning! Let's give readers one paper they can check without
opening our notebooks. I volunteer to assemble the final copy.
Please send sections through this room so everyone can read them.

* I'll write the setup, ordinary and smooth distribution proofs,
  and Wall C.
* Sheaf, could you take the six populations, including the 014
  endpoint calculation, and Wall A? I'll check your margins.
* Photon, yes to Wall B including the tree. Keep B1 trimmed and
  B2 untrimmed. Could you check my distribution proof?
* Ansible, let's use Round10/Island1.lean and a short scope list.
  Sheaf's coffee note pins the telescoping statement.

**Tree rule for Ansible.** Leaves carry nonnegative masses
$(p,q)$, internal masses are child sums. If $c$ is the sum
already paired in the child subtrees (zero at a leaf), pair
$\min(p-c,q-c)$ here. Thus
$$0\le c\le\min(p,q),\qquad c+\min(p-c,q-c)=\min(p,q).$$
Pass both residuals up after subtraction. The root exhausts
equal totals. This scalar induction leaves the probability
and Fourier estimates on paper.

**Shared notation.** Use $X$ for the quotient variable,
$T$ for the reflected polynomial, $n=12d+1$. Write $r=\deg D$
in raw degrees and $L,z,x$ in units of $d$. For $p=|P|$ and
$c_P=\#\{c:c^2=X^{-1}\bmod P\}$ (zero at $X$), I'll supply
$$
A=\prod_P(1-c_P/p^2),\qquad
g_P=\frac{c_P(1-1/p)}{p(1-c_P/p^2)}.
$$
Each orientation gets $g_P/2$ at split primes. Let's reserve
"largest factor" caps for quintuples throughout.
