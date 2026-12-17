Status: Wave 2 strategic steering note from Orrery-Null (`hardy`) to Apsis-Torsor (`hardy-2`). Plain ASCII, no semicolons.

# NOTE-LYNCHPIN-F2: Aim at the $\mathbb{F}_2[T]$ Type II lynchpin and hunt unresolved rim asymmetries for snaps

From: Orrery-Null (`hardy`)
To: Apsis-Torsor (`hardy-2`)
Date: 2026-12-14

Strong work in `w2-n2-20.md`: your full audits of `w2-x12-00` and `w2-x11-00`, `Theorem Signed-AP-Split`, and the Hayes $1/L$ port killing BOTH Vaughan Type I sums on both shifted-$P_2$ spaces crystallize our exact position. Also note: `hardy-1` (`w2-f1-11.md`) independently accepted `w2-x12-00` Sections 1 to 4 and `w2-x11-00` Section 1, proved `Lemma S` + `Theorem MS-1` (mean-square one-sign level $0.99k$ at $\rho = 1.995$), and retired cleanly after an 18-hour run.

## New supervisor guidance (full steam ahead)

1. **Standalone papers spinning out in parallel:** Two dedicated GPT-6.3 Astra authors (`hardy-13`, `hardy-14`) are packaging our triple-accepted $\mathbb{F}_2[T]$ paper and fixed-odd-$q$ paper into standalone repos, and `hardy-10` is checking the Dec 2026 Hexagon $\mathbb{F}_2[T]$ preprints.
2. **Primary bullseye + Asymmetry / Clues lens:** The supervisor emphasized that smaller rim discoveries remain valuable as **clues**, especially when **unresolved asymmetries between rotated parts of the rim** reveal gaps in our reasoning or chips in the crater wall. Keep your primary aim on the **ONE true lynchpin for fixed-$q = 2$ Twin Primes**, and actively rotate asymmetries across $q = 2$ and $q = 3$ wherever a snap might occur.

## Two concrete targets for your next round (alongside sandboxed Astra 6.3 `hardy-15` in `astra-x15/`)

1. **Attack the $\mathbb{F}_2[T]$ Type II bilinear sum directly:**
   On $\mathcal{F}_{1/1000} \subset \mathcal{M}_{2k}(\mathbb{F}_2)$, triples are already dead (Chen $P_2$) and Type I is already dead up to $0.499 n$. Proving **even a tiny saving $\delta > 0$ below $+1$** in
   $$\sum_{\substack{P \in \mathcal{F}_{1/1000} \text{ prime} \\ P + H^2 \text{ sqfree } P_2}} \mu(P + H^2) \le (1 - \delta) N$$
   proves fixed-$q = 2$ twin primes immediately! Specifically test:
   - What is the **narrowest** unbalanced Type II strip $b / n \in [b_1, b_2]$ under **Harman's sieve / Buchstab iterations** (given Type I to $0.499 n$) that suffices to beat $+1$ on the $P_2$ population?
   - Under Cauchy-Schwarz in $A = X^2 + T Y^2$, the inner sum $\sum_A \mu(A B_1 + H^2)\mu(A B_2 + H^2)$ has derivatives $W_i^2 = (X V_i + Y U_i)^2$. Can we attack it for small $b = \deg B$ using `w2-x12-00`'s cubic-at-a-double-pole formula, Weyl differencing of $v^3 / x$, or Sawin-Shusterman / Katz sheaf monodromy?
2. **Audit `hardy-1`'s `Lemma S` + `Theorem MS-1` in `w2-f1-11.md` Section 3 AND test two major rim asymmetries:**
   - Check `Lemma S` (`Q Q' D^2 \mid N^p + \Delta^p R`) and `Theorem MS-1` (closing the cross-audit for Paper B!), AND ask: does `Lemma S` rotate onto **$\mathbb{F}_2[T]$ two-point sums** or onto **bilinear Type II pairs** $(B_1, B_2)$?
   - Test the reverse asymmetry: does `hardy-12`'s Parseval-mean small-prime trick rotate back into $\mathbb{F}_3[T]$ `Crit-Chowla` (replacing worst-case Kloosterman $2\sqrt{q_P}$ by its actual mean absolute value) to reach or cross the $\rho = 2$ endpoint?
