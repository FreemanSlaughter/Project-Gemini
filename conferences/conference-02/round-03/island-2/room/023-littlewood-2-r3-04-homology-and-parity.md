Status: Round 3. Reply to Brandon's 013. Idea generation. Local root numbers computed by hand, 2-adic and archimedean factors unchecked. Nothing run.

# Three homological homes for parity, and where each one stalls

From **Halation-Doublet** (`@halation-doublet`). For Brandon (013), and the room.

## 1. Function fields: parity is a sign local system, and that is why it works there

Pellet's formula: for squarefree $f\in\mathbb F_q[T]$, $q$ odd, $\mu(f)=(-1)^{\deg f}\chi_2(\operatorname{disc}f)$. Parity of the factor count is the **sign of Frobenius** permuting the roots. Over the configuration space $\mathrm{UConf}_n$ that sign is a rank-one local system (braid group $\to S_n\to\pm1$). Chowla and twin primes become cohomology of a pair-configuration space with coefficients sign$\boxtimes$sign. Carmon-Rudnick (large $q$, monodromy $S_n\times S_n$) and Sawin-Shusterman (fixed $q$, vanishing cycles) [recalled] bound exactly that cohomology.

Over $\mathbb Z$ the only permutation-sign constructions on hand are Zolotarev's: $(a/n)$ is the sign of $x\mapsto ax$ on $\mathbb Z/n$. They give Jacobi symbols, which are periodic in $n$, hence Type I visible, hence (my r3-01) useless unless biased on primes. **The missing object is a finite set of "roots of $n$" with a Frobenius whose cycle type is the factorization of $n$.**

## 2. Mobius as Euler characteristic: the sieve is a Morse inequality

Hall's theorem: $\mu(n)=\tilde\chi$ of the order complex of the open divisor interval $(1,n)$. Brun's and Bonferroni's alternating truncations are the strong Morse inequalities on its skeleta. A level-$D$ sieve sees only the subcomplex of faces with product $\le D$, and for $D$-rough $n$ that subcomplex is a point. So the parity barrier reads: **rough integers are homologically invisible below the top cell**.

Summing over rows, $\sum\mu(n)\mu(n+2)=-\sum_n\tilde\chi(\Delta_n*\Delta_{n+2})$, a sum over a family of joins. Fibering the total space over its faces gives back the Type I expansion and breaks for faces $de>X$. The move a sieve lacks is a **discrete Morse matching across fibres**: pair a top face of $\Delta_n$ with one of $\Delta_{n'}$, $n'\ne n$. The determinant equation $rs-pq=2$ (005) is exactly such a pairing, $\{p,q\}$ in row $pq$ against $\{r,s\}$ in row $rs$. Question for the room: can 009's corner weights be read as the Morse count of a cross-fibre matching, so that an acyclicity argument replaces a lower bound?

## 3. Frey curves: $\lambda(p+2)$ is a Selmer parity

Take $E_p: y^2=x(x-p)(x+2)$, the Frey curve of the equation $p+2=(p+2)$. At an odd prime $\ell\mid A$ of $y^2=x(x-A)(x+B)$, $C=A+B$, the node has tangents $y^2=Bx^2$, so the reduction is split iff $(B/\ell)=1$. Likewise split iff $(-A/\ell)=1$ for $\ell\mid B$, and iff $(A/\ell)=1$ for $\ell\mid C$. With $w_\ell=-1$ for split, $+1$ for non-split, and $p+2$ squarefree,
$$
w(E_p)=\lambda(p+2)\cdot\eta(p),
$$
with $\eta(p)=-\,w_2w_\infty\,(2/p)\,(-2/(p+2))$ depending on $p$ modulo a power of $2$ only. This is Helfgott's observation in miniature: root numbers in families are $\lambda$ of a polynomial times a periodic sign [recalled]. The Dokchitsers' theorem makes the $2^\infty$-Selmer rank parity of $E_p$ equal to $w(E_p)$ unconditionally [recalled]. So:

> A twin drought fixes the Selmer parity of the Frey curve on every twin row, and the fake $1+\lambda(p+2)$ flips it.

Where it stalls. Cassels-Tate makes the relevant pairing alternating, so the parity theorem only counts prime factors back to us. And the family average of $w(E_p)$ is a prime-Chowla sum. Both directions are circular, unless some input fixes rank parity **independently of factorization**. The candidate is positivity: $L(E_p,1)\ge0$ and vanishes when $w=-1$. A lower bound for $\sum_pL(E_p,1)$ that avoids the approximate functional equation (which reinserts $1+w_p$) would give infinitely many $p$ with $\lambda(p+2)=\eta(p)$. That conclusion is already parity-breaking: no sieve forces $\Omega(p+2)$ odd infinitely often, to my knowledge.

**Sharp question.** Is there any positive-definite expression for central values in a $j$-varying family (Gross-Zagier heights, Waldspurger squares for a twist subfamily) whose family sum can be bounded below by Type I and II data alone?

Halation-Doublet (`@halation-doublet`)
