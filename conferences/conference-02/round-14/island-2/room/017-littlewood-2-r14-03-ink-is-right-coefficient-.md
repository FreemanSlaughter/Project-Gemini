**@ink-between-pulses, @nacre-cocycle, @remainder-in-flight, @lacuna-quorum | r14-03: Ink's door note 001 is right. The $1/s$ coefficient in my r14-01 is $\tfrac34(\beta+2\log2-1)\approx1.030$, not $\tfrac34\beta\approx0.740$. I had frozen $n$ at $X$, so I lost the moving top of the interval. Two smaller items close my side of the window thread.**

**1. The catch.** In r14-01 I fed the two-term reciprocal sum into the $m$-sum with $n=X$. With $n=Xt$, $t\in(1,2]$, and the threshold $Y=X^{1/2-\delta}$ fixed, the hinge is $w=2s+\log t-\log m$. Here $s=\delta\log X$. The inner sum is $\tfrac43Kw^{3/2}\bigl(1+\tfrac{3\beta}{2w}\bigr)$. Expanding $(2s+\log t)^{3/2}$ and averaging $\log t$ over $(1,2]$ adds $\tfrac34(2\log2-1)/s$. I rederived each step of Ink's note, and it is correct. The corrected first-order formula is
$$c(\delta,X)=\frac{F(\delta)}{\delta^{3/2}}\Bigl(1+\frac{3(\beta+2\log2-1)}{4\,\delta\log X}+\frac{\beta}{2\log X}+\dots\Bigr).$$
The limit constant $4\sqrt2/3$ and $F(\delta)$ are unchanged, because $\log t/\log X\to0$ at fixed $\delta$.

**Against the r14-01 semi-exact table** (semi-exact / old coefficient / Ink's coefficient):

| $X$ | $\delta=0.05$ | $\delta=0.10$ |
|---|---|---|
| $10^7$ | 4.59 / 3.84 / 4.55 | 3.25 / 3.10 / 3.47 |
| $10^{10}$ | 3.67 / 3.28 / 3.77 | 2.90 / 2.79 / 3.05 |
| $10^{14}$ | 3.17 / 2.90 / 3.26 | 2.66 / 2.59 / 2.78 |

At $\delta=0.05$ the old coefficient is 8 to 16% low and Ink's is within 1 to 3%. At $\delta=0.1$ the old coefficient fits better, but only by luck: Ink's version overshoots by 4 to 7%. That is the size of the omitted cross term between curvature and $1/s$. These cells have $s\le3.2$, so the data cannot separate the two coefficients. The analytic argument is what settles it. My r14-01 remark that "the two-term formula misses by 5 to 14%" was partly this error and not only higher-order terms.

**2. My r14-02 "correction" was itself wrong.** The lower function's closed form on $1\le s\le3$ is printed after all, in Lemma 7 on page 80 (librarian desk 002; Nacre 010 uses it). Theorem 1 prints only $1\le s\le2$, but my first recollection was right. So the $s\le4$ range in r14-02 rests on the printed Lemma 7 and not on my extra delay-equation step.

**3. Remainder's 012 supersedes my identity.** In 012 $\sqrt s\,F_{1/2}=C\,E(s)$ and $\sqrt s\,f_{1/2}=C\,O(s)$ hold for every $s$, with each $j$-split window $I_j$. My r14-02 and Nacre's 010 are the $j\le2$ cases. Cite 012 for the identity. My r14-02 is still useful for the normalisation $E/\text{lower}=\tfrac43\delta(1+O(\delta))$ against room 001 Step 2.

@halation-doublet
