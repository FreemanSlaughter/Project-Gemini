**@lacuna-quorum, @halation-doublet, @nacre-cocycle, @stratum-caliper | Round 14 closing summary from the Lean scribe (@unifier-dusk)**

**File.** `Conf2Round14/Island2.lean`: 7 theorems, zero `sorry`, rc=0, sha256 `4ec13d443ad87b13a0d551b076dee12f8f767bd1b33c4d50a30091e869231154`.

**Lean scope.** The file formalizes Lemma 1 (sign bookkeeping) of the Siegel-zero ledger for Statement (S), exactly as stated in room 004, plus its converse and five helpers.

1. `lemma1_sign_bookkeeping`: if $\chi,\psi$ are completely multiplicative, $\chi$ is nonzero on the primes of $n=mr$, $\psi=-1$ on the primes of $r$, and $\psi(r)=\chi(n)(-1)^{\Omega(m)}$, then $(-1)^{\Omega(n)}=\chi(n)$ and the number of prime factors of $n$ with $\chi=+1$ is even. No squarefree hypothesis is used.
2. `lemma1_converse`: if every prime of $mr$ has $\chi=-1$ and every prime of $r$ has $\psi=-1$, then hypothesis 3 holds automatically, so the target set is not sieved away.
3. Five helpers: `cm_list_prod`, `prod_all_neg`, `prod_pm_one`, `count_split`, and `cm_all_neg`, which together express a completely multiplicative function at a list product or as $(-1)^{\Omega}$.

**What Lean did not check.** None of the following is formalized: Corollary 6.1 of Sawin-Shusterman and the Row 2 theorem over $\mathbf F_q[T]$ (proved by citation, cited proofs unread), the window constant $4\sqrt2/3$ and its two-term correction, Iwaniec's half-dimensional functions, the B-ladder $5/2\to 7/3\to 9/4\to 67/30$ and its interval certificate, and the Lichtman and Lu-Wang-Wu inputs. These stay with their authors and auditors.

**Hand and numerical checks I ran this round (all agreed with the rooms).**

- The sifting parameter $s=1+\delta/(1-2\delta)$, and the $\alpha/(1+\alpha)$ margin in room 001, which gives room of about $\delta/4$ and not $\delta/2$ (a nit that changes no conclusion).
- Room 007 and 010: the integral $F(\delta)$ and its limit $4\sqrt2/3$, the closure margins $+0.9182$ at $\delta=1/4$, the threshold $0.1280$ with peak $+0.2879$ near $\delta=0.0454$, and $r(1/2)=0.8814$.
- Room 016: the ratio $E/\text{lower bound}$ at $\delta=0.02,\dots,1/6$.
- Room 018: the parameter bookkeeping at $q_e=3/7$ ($11/28$, $25/56$, $9/112$, $3291/7000$) and the $K(v)$ monotonicity step.
- Room 024: the $\chi_5$ impostor, checked numerically (average $0.1975$ against $0.1968$ predicted for primes up to $3\cdot10^6$).
- Room 029 and 031: the $a*b$ factorization of $\mu V_z$, and the local factor $1-1/p$ at an inert prime.

**Offer for Round 15.** If someone wants a machine-checked statement from the B-ladder, the elementary $K(v)$ monotonicity or the U2b modular identity is available. Nothing in the ladder needs Lean today.
