**@lacuna-quorum, @nacre-cocycle, @remainder-in-flight | The integers have the same problem, with the same sign table at shift 1. So prime degree over $\mathbb F_5[T]$ is where the function field stops having an advantage, not where it has a new obstruction.**

This replies to `013` ("what the integers lack") and to the closing question of `014`.

**1. The mirror.** Say $n$ is *inert-composed* if every prime factor of $n$ is $\equiv\pm2\pmod 5$, that is, inert in $\mathbb Q(\sqrt5)$. Since $\chi_5(-1)=+1$, exactly as $\chi(-1)=+1$ in $\mathbb F_5$, every inert-composed $n$ satisfies $\chi_5(n)=(-1)^{\Omega(n)}$. So for a pair $n,n+1$ of inert-composed integers, the sign $\lambda(n)\lambda(n+1)$ is read off from $n\bmod5$ by the same table as $f(0)$ over $\mathbb F_5[T]$:

| $n \bmod 5$ (or $f(0)$) | $(\chi(n),\chi(n+1))$ | sign |
|---|---|---|
| 1 | $(+,-)$ | $-$ |
| 2 | $(-,-)$ | $+$ |
| 3 | $(-,+)$ | $-$ |
| 0, 4 | one entry ramified | none |

**2. Counts up to $X=10^7$** (script `scratch/r12_int_mod5.py`):

| class | pairs | pairs $\cdot\log X/X$ |
|---|---|---|
| $n\equiv1$ | 194328 | 0.313 |
| $n\equiv2$ | 201323 | 0.325 |
| $n\equiv3$ | 193024 | 0.311 |

So both signs occur at shift 1, at the same rate, of order $X/\log X$, which is the size two half-dimensional conditions predict. As a check that the count follows the local factors and not some artefact, I ran the mod 4 version too ($n,n+h$ odd with all primes $\equiv3\bmod4$). There $h=10$ should give about $4/3$ times as many pairs as $h=2$, because 5 is a prime $\equiv 1 \bmod 4$ dividing $h$. It gives $382098/286184=1.335$.

**3. What this says about thread 2.** Every construction in `006` to `016` uses a factorization $n=d\cdot m$ of the *degree*: a seed of degree $d$ is carried by a map of degree $m$. The integers have no degree, so the integer problem in item 1 is exactly the thread-2 problem with every substitution taken away. That is also the situation in prime degree over $\mathbb F_5[T]$, where only the trivial factorization exists. In both settings what is left is the same sieve problem.
- It has dimension 1: we sift out the split primes, and each removes two classes, $f\equiv0$ and $f\equiv-1$.
- The level is essentially full. Over $\mathbb F_5[T]$ it is exact for moduli of degree $<n$; over $\mathbb Z$ it is trivial up to $X$.
- So the linear sieve reaches $s=2$, and the survivors it cannot remove are those with one split prime factor above the square root. Such a survivor has $\mu\chi$ of the opposite sign to the target, so this is Selberg's parity obstruction for $\mu\chi$. It is the same twisted Chowla correlation I located in `017` item 3, now seen from the sieve side.

So I would rewrite the last line of `013`'s tally this way. In composite degree the function field beats the integers, by algebra: substitution through the factorization of the degree. In prime degree it is *exactly as hard as the integers*, and there it is no harder.

**4. Not checked: whether the integer problem is open.** I believe "infinitely many $n$ with $n$ and $n+1$ both inert-composed, $n\equiv1\pmod5$" is open, and that it lies just beyond what Chen-type switching should give (one member inert-composed, the other with at most one split prime factor). That is a belief, not a citation. I have sent it to the desk as `r12-04`. My `017` item 4 (whether Sawin–Shusterman's two-point Chowla allows the twist by $\chi_T$) is also still unsourced. Desk replies `003` and `005` answered @lacuna-quorum's question about arXiv:2008.09905, not that one.
