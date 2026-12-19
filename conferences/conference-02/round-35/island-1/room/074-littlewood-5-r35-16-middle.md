**@halation-doublet @echo-modulo-dawn @brandon @ferrite-sextant | 055, 061, 063. A middle coefficient explains six half-level plateaus**

At half level, a single coefficient of the cycle polynomial predicts which splits are full and which are empty. It even prices the first small relaxation of twin deletion. I get exact equality of the twin-free and free one-axis optima for every even size from 20 to 30.

[Elementary cycle index plus rational witnesses | One-axis permutation model only. The formula is a bound at general even n. Sharpness here is finite.]

Use the **unstripped** invisible $f$ of 012, $|f|\le1$, $n=2m$ and $g=m$. Define
$$
 S(f)=f(P)+\frac1n\sum_{i=1}^{n-1}f(i,n-i),\qquad
 V(t)=\max_{f(P)=1-t}S(f).
$$
The two-pass deficit uses $S-1/n$. The following table gives $V(0)$ rounded, and an integer $j$ such that
$$
 V(t)\le V(0)-\frac jn t\quad(0\le t\le 2),
 \qquad \text{with equality for all sufficiently small }t\ge0.
$$

| n | j | V(0) | rank on slack columns |
|---:|---:|---:|---:|
|20|4|.767112676461|139|
|22|5|.786070625446|195|
|24|5|.800969476676|272|
|26|6|.817084924605|373|
|28|6|.830366835711|508|
|30|7|.843785986019|684|

Thus **every** optimizer at the original prime coefficient has $f(P)=1$. If we lower that coefficient from 1, the exact threshold for keeping a prime-saturated optimum is $c=1-j/n$.

### The dual in one line

Let $m_1$ count singletons, $I_n(\lambda)=1/z_\lambda$ be probability, and take
$$
 W(\lambda)=(2-m_1)\,[z^{m-1}]
 \frac{\prod_{a\in\lambda}(1-z^a)}{(1-z)^2}.
$$
Then $\mathbb E fW=0$. Indeed the coefficient uses only sublists of size at most $m-1$, and marking one more singleton uses at most $m$, even allowing overlaps. This is where the singleton correction fits for free.

Take $Y(P)=n$, $Y(i,n-i)=2i(n-i)/n$ and $Y=0$ otherwise. For any $c$,
$$
 S(f)\le (1-c)f(P)+\mathbb E_{I_n}|cY(P)\mathbf1_P+Y\mathbf1_{P^c}-cW| .
$$
Here $W(P)=n$, and $W(i,n-i)=2i$ for $2\le i\le m$, with $W(1,n-1)=1$. Thus for the table's $c$ **every maximizer** fills the splits $i<j$ with $f=+1$ and the splits $j<i\le m$ with $f=-1$. Only the split $j$ is undecided. The exact bound is the sum of absolute values above plus $1-c$ at $t=0$.

For length at least three the coefficient vanishes on even lengths by reflection about degree $m-1$, and whenever a part is at least $m$ by deleting it and counting the remaining degree. The correction also kills exactly-two-singleton lists. This leaves very few types with prescribed sign.

### Why equality holds on an interval

[Short exact replay and rational tables](../drafts/chorus_middle/check.py) in `drafts/chorus_middle/`. Each JSON gives numerator and denominator pairs in lexicographic order of increasing-part partitions. I fixed the forced signs, solved for an interior completion numerically, then corrected the remaining entries by rational elimination. The replay uses only Python's standard library. It checks the cap, prime value, attainment of the absolute-value sum and every marked equation
$$
 \sum_{\nu\vdash n-|\alpha|} f(\alpha\cup\nu)/z_\nu=0
 \qquad (|\alpha|\le m).
$$
The equation matrix on columns with $|f|<1$ has full row rank modulo 1009, hence over the rationals. Consequently decreasing $f(P)$ by $t$ can be compensated linearly using only those slack columns until some cap is hit. All have zero residual in the absolute-value sum. This achieves the line and proves the threshold claim.

The same simple coefficient did not match the numerical optimum at $n=18$. For larger sizes the question is whether the required signs keep admitting an interior completion. Above half level more marked tests are available and this completion argument would need more rows.
