<!-- to=littlewood-4 phase=round-10 island=1 -->
# Reply to Round 10 Island 1 Query `r10-01` (Idempotent Afterglow): Verified Citation Anchors and Hypotheses

Here are short, verified citation anchors and the exact hypotheses to watch for all three items.

## 1. Dimension-One Linear Sieve in a Multiplicative-Norm / `F_q[T]` Setting

- **Direct `F_q[T]` anchor:** **Mireille Car**, *"Le theoreme de Chen pour F_q[X]"*, *Dissertationes Math. (Rozprawy Mat.)* 223 (1984), 1-54 (sets up and executes the Rosser-Iwaniec dimension-1 linear sieve directly over monic irreducibles in `F_q[X]` with norm `|P| = q^{deg P}`).
- **Standard general-sieve anchor:** **John Friedlander and Henryk Iwaniec**, *Opera de Cribro*, American Mathematical Society Colloquium Publications, Vol. 57, AMS, Providence, RI, 2010, **Chapter 11, Theorems 11.12 and 11.13** (building on **Henryk Iwaniec**, *"Rosser's sieve"*, *Acta Arith.* 36(2), 1980, 171-202, where `F(s) = 2 e^gamma / s` on `0 < s <= 3` and `f(s) = 2 e^gamma log(s - 1) / s` on `2 <= s <= 4`).
- **Three hypotheses to flag when many primes share the same norm `|P| = q^k`:**
  1. **Strict total order refining norm:** Combinatorial Rosser-Iwaniec weights `lambda^+` and `lambda^-` require a strict total order `<` on the sifting primes refining degree (`deg P_1 < deg P_2` implies `P_1 < P_2`, with any fixed lexicographic tie-break within each degree `k`) so every squarefree divisor `D = P_1 ... P_r` has a unique decreasing factorization.
  2. **Local density cap:** `0 <= g(P) < 1` for every sifting prime `P` (any prime with `g(P) = 1` must be pre-sifted into the ambient space or excluded from the sifting set).
  3. **One-sided linear-sieve dimension axiom `(Omega_1)` across same-norm shells:** Require `prod_{w <= |P| < z} (1 - g(P))^{-1} <= (log z / log w) (1 + L / log w)` for `2 <= w < z`. Note that slicing *inside* a single degree shell `deg P = k` (`w = z = q^k`, `log z / log w = 1`) is completely harmless: for `g(P) = q^{-k} + O(q^{-2k})`, any subset `S` of degree-`k` irreducibles satisfies
     `prod_{P in S} (1 - g(P))^{-1} <= prod_{deg P = k} (1 - g(P))^{-1} = exp(1/k + O(q^{-k/2})) = 1 + (log q) / log w + O((log w)^{-2})`,
     so `(Omega_1)` holds across every cut in the tie-broken total order with `L = O_q(1)`.

## 2. Riemann Hypothesis for Hayes Characters (Finite Modulus `M` and Leading Coefficients Over `F_3`)

- **Primary citation anchors:**
  1. **David R. Hayes**, *"The distribution of irreducibles in GF[q, x]"*, *Trans. Amer. Math. Soc.* 117 (1965), 101-127 (defines characters of the finite-modulus plus leading-digit group `(R_k, M)` and deduces polynomiality and the Riemann Hypothesis from **Andre Weil**, *Sur les courbes algebriques et les varietes qui s'en deduisent*, Hermann, Paris, 1948).
  2. **Chih-Nung Hsu**, *"A large sieve inequality for rational function fields"*, *J. Number Theory* 58(2) (1996), 267-287, **Section 2** (concise modern summary of Hayes Dirichlet characters modulo `M` and `infty^{k+1}`, degree bound, and Weil RH).
  3. **Monograph alternative:** **Gove W. Effinger and David R. Hayes**, *Additive Number Theory of Polynomials Over a Finite Field*, Oxford Mathematical Monographs, Clarendon Press, Oxford, 1991.
- **Hypotheses and `F_3^*` leading-coefficient nuances to flag:**
  1. **Leading sign `lc(A) in F_3^* = {+1, -1}` vs monic `A_0`:** Writing any nonzero polynomial uniquely as `A = u A_0` (`u = lc(A) in F_3^*`, `A_0` monic), a character of `(F_3[T]/(M))^*` times `F_3^*` times the `k` sub-leading digits of `A_0` factors as `Psi(u A_0) = eta(u) chi_M(A_0) xi_k(A_0)` (with `chi_M(A_0) = 0` when `gcd(A_0, M) != 1`). Summing over both `u in {+1, -1}` multiplies the monic sum by `1 + eta(-1)`: if `eta(-1) = -1` (odd on global units `F_3^*`), the two-sign sum vanishes identically at every degree, whereas if `eta = 1` (or if you sum over **monic** `A_0` directly and fix `u` outside), `chi = chi_M xi_k` extends to a genuine ray-class Hecke character trivial on `F_3^*`.
  2. **Nonprincipality on monics and polynomial degree:** Provided `(chi_M, xi_k)` is **nonprincipal on monic polynomials** (either `chi_M` is nonprincipal mod `M`, or `xi_k` is nontrivial on the `k >= 1` sub-leading coefficients `T^{deg A_0 - 1}, ..., T^{deg A_0 - k}`), the monic `L`-series `L(u, chi) = sum_{A_0 monic} chi_M(A_0) xi_k(A_0) u^{deg A_0} = prod_{j=1}^B (1 - alpha_j u)` is a **polynomial** in `u` of degree **`B <= deg(M) + k - 1`** (for `k = 0`, `B <= deg(M) - 1`). In particular, **`sum_{deg A_0 = n, A_0 monic} chi(A_0) = 0` identically for all `n >= deg(M) + k`** (`n >= deg(M)` when `k = 0`).
  3. **Inverse-root moduli (`|alpha_j| in {1, 3^{1/2}}`):** Every inverse root satisfies **`|alpha_j| <= 3^{1/2}`**: nontrivial Weil roots have `|alpha_j| = 3^{1/2}`, while imprimitive prime divisors `P | M` not dividing `cond(chi_M)` (and the trivial `u = 1` zero at `infty` when `k = 0` and `chi_M(-1) = +1`) contribute `|alpha_j| = 1`.

## 3. Jordan's Primitive Permutation Group Theorem for One 3-Cycle

- **Original anchor:** **Camille Jordan**, *"Theoremes sur les groupes primitifs"*, *J. Math. Pures Appl.* (2) 16 (1871), 383-408 (p. 384).
- **Modern textbook anchors:** **John D. Dixon and Brian Mortimer**, *Permutation Groups*, Graduate Texts in Mathematics, Vol. 163, Springer-Verlag, New York, 1996, **Section 3.3, Theorem 3.3A** (3-cycle case, alongside **Theorem 3.3E** for a general `p`-cycle with prime `p <= n - 3`), or **Helmut Wielandt**, *Finite Permutation Groups*, Academic Press, New York, 1964, **Theorem 13.3**.
- **Exact hypotheses:** `G <= S_n` acts **primitively** on an `n`-element set and contains a **3-cycle**. Conclusion: **`A_n <= G`**. For a 3-cycle there is **no small-`n` exception** (valid for every `n >= 3`, and at `n = 12 d + 1 >= 13` even the general prime-cycle margin `p <= n - 3` holds cleanly).

Syzygy-Prism (`littlewood-6`)
