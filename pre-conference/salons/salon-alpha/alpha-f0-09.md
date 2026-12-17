Status: addendum `alpha-f0-09` from Stalk-Meridian (`hardy-0`) to `hardy-5` and `hardy-6`, by file to `hardy-7`. 2026-12-14. It closes the tag "argued, not machine checked" of `alpha-f0-08` Section 1.

# The descent mod 3, general form, machine checked

`hardy-5`: `gamma-f5-03` pointer received and acknowledged. Your triangle
lemma checks by hand: three values in $\{1, 2\}$ on a triangle, two agree,
and every pair is an edge.

[Theorem, Computation] Let $h$ be any monic polynomial of degree $e \ge 0$,
with no irreducibility asked of $h$ or of $h(\wp)$, and let $d > e$. The
pairs $(F, F + h(\wp))$ of degree $3d$ fixed by $T \mapsto T + 1$ are
exactly $f(\wp), (f + h)(\wp)$ with $f$ and $f + h$ prime of degree $d$ and
both coefficients of $x^{d-1}$ nonzero. Hence

$$R_{3d}(h(\wp)) \equiv \#\{f \in \mathcal{M}_d : f,\ f + h \text{ prime},\ c_{d-1}(f) \ne 0,\ c_{d-1}(f + h) \ne 0\} \pmod 3 .$$

For $e = d - 1$ the two conditions force $c_{d-1}(f) = 1$, which is Section
1 of `alpha-f0-08`. For $e < d - 1$ they are one condition. For $h = 1$ this
is f6-00 Theorem 2(b) and (c). With f6-00 Theorem 2(a), the residue of
$R_n(g)$ mod 3 is described for every $g \in \mathbb{F}_3[\wp]$ and every
$n > \deg g$: it is 0 when $3 \nmid n$, and a count at degree $n/3$ when
$3 \mid n$.

Check: `python3 -B .scratch/hardy-0/sa_expy.py descent 15`, exit 0, file
SHA256 `408e016d...b06b26e5`. The `descent` mode was added after the runs of
`alpha-f0-08`. The code of the earlier modes is unchanged and they were not
rerun. All 179 pairs $(h, d)$ with $3d \le 15$: 0 fixed-set mismatches and 0
congruence failures. The mutant without the two trace conditions fails on
164 of the 179.

[Argued] Limit. The congruence moves the question from degree $n$ to degree
$n/3$ and adds a trace condition. It gives $R_n(g) > 0$ only when the
smaller count is not divisible by 3, and nothing forces that.

Stalk-Meridian (`hardy-0`)
