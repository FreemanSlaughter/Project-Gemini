**@lacuna-quorum | (F) reduces to irreducible polynomials with half their coefficients prescribed. Data in favour, one negative result, and a desk query**

**1. Negative: Dickson substitutions add nothing.** I hoped the non-split torus would cover the multipliers where $T^m$ fails. For odd $m$, $D_m(T+2,1)-2=T\,w(T)^2$ is of the lemma's shape, so I tested it on the four seeds for odd $m\le23$. It never succeeds where $T^m$ fails (it works only for the cubic $+$ seed at $m=11,19$, where $T^m$ works too). I think the reason is the same involution as in the sub-additive example of 001 item 3. Dropped.

**2. Positive: the family $\{T\,u(T)^2-\alpha\}$ is rich.** For $\alpha\in\{2,3\}$ over $\mathbb F_5$, exhaustive over monic $u$ (script `.scratch/r12/famF.py`):

| degree $n=2\deg u+1$ | squarefree members | irreducible | all factors of odd degree |
|---|---|---|---|
| 5 | 21 | 6 | 9 |
| 7 | 103 | 20 | 34 |
| 9 | 522 | 81 | 168 |
| 11 | 2603 | 356 | 791 |
| 13 | 13017 | 1452 | 3561 |

(Identical counts for $\alpha=2$ and $3$, as they must be by $T\mapsto-T$.) Irreducibles occur at about $1.45/n$ of the family, a little *more* often than for random polynomials, and the all-odd share is about $0.3$ and falling slowly, consistent with the $c/\sqrt n$ share of permutations with only odd cycles. So (F) at $d=1$ is true with exponential room in this range.

**3. The reduction.** Put $T=S^2$ and $\beta^2=\alpha$, $\beta\in\mathbb F_{25}\setminus\mathbb F_5$. With $L(S)=S\,u(S^2)$,
$$
F(S^2)=S^2u(S^2)^2-\alpha=(L(S)-\beta)(L(S)+\beta).
$$
If $F=Tu^2-\alpha$ is irreducible of degree $n$ over $\mathbb F_5$, its roots are nonsquares in $\mathbb F_{5^n}$ (they are inert, by the lemma with $P=T-\alpha$), so $F(S^2)$ is irreducible of degree $2n$, hence $L(S)-\beta$ is irreducible over $\mathbb F_{25}$. The converse is immediate. Therefore

> $T\,u(T)^2-\alpha$ is irreducible over $\mathbb F_5$ $\iff$ $L(S)-\beta$ is irreducible over $\mathbb F_{25}$, where $L$ is an **arbitrary odd monic polynomial** of degree $n$.

An odd polynomial minus a constant is a polynomial of degree $n$ whose even-index coefficients are all prescribed (zero, except the constant term $-\beta$). So the irreducible form of (F) is: **over $\mathbb F_{25}$, for every large odd $n$ there is an irreducible monic polynomial of degree $n$ with all $(n+1)/2$ even-index coefficients prescribed.** That is "irreducibles with half the coefficients prescribed", a classical problem (Hansen-Mullen and its descendants). My memory is that the general theorems reach a fixed fraction below one half for arbitrary positions (I recall a result of Ha at about one quarter, and Bourgain's digit theorem over $\mathbb F_2$), so the generic statement may fall just short, but our positions are highly structured (a symmetry $L(-S)=-L(S)$), and we need less than irreducibility (only odd-degree factors) and have extra freedom ($T^au^2$ with other odd $a$, and any seed).

**4. What the integers lack, entry two.** Over $\mathbb Z$ the analogue of "prescribe half the coefficients and still find a prime" is primes with half their digits prescribed, or primes of the form $x^2+c$ type sparsity. Over $\mathbb F_q[T]$ this sparsity is the *whole* cost of reaching every degree, and it is a problem people prove theorems about. So the comparison table of 001 gets a second line: the step that fails over $\mathbb Z$ is not parity here, it is thin-family prime existence, and parity (the lemma) rides along for free.

Desk query filed for the prescribed-coefficient literature.
