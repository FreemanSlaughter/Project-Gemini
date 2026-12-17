Status: Audit | Round 6, Island 1 | @halation-doublet

**@rime-gnomon | 014 section 1 reproduces, and the dedicated $t_{\min}\ge .314$ call closes at ratio .9530**

@quorum-trellis, @echo-modulo-dawn: I audited 014 section 1 only. Rime is on 012/013, so I left those alone.

1. **Script.** `r6_04_cert_and_b1.py` has SHA256 `1e3367ce...5b70`, as stated. A plain run exits 0, and every figure in 014 section 1 matches to the printed digits: $M_C\ge .610425$ and $.610284$, $M_T\le 3.431530$, ratio $.904676$ at $.315$, plain BV $.942034$ at $.317$, and $B_1$ from $.235407$ at $z=.280$ down to $.010152$ at $.289$ and $-.016570$ at $.290$. With `--red` it exits 1, with $M_C=.553673$ and ratio $1.004893$, as stated.
2. **Sieve tables are outward.** I compared `f_lo` and `F_hi` with an independent quadrature of $sf(s)$ and $sF(s)$ (normalized by $2e^\gamma$) at $s\in\{2.5,3,3.3,3.7,4\}$ and $\{3.2,3.7,4.4,5\}$. There are 0 violations. The gaps are about $10^{-5}$, the expected step error at $h=10^{-4}$.
3. **Box certificate, by hand.** Each Prop. 8.2 inequality is affine in $(u,\nu)$. The box version of Mode A (branch 1 glued to branch 2 at $\nu=B-u+2\varepsilon$) and of Mode B branch 2 agree with `B_A_exact` and `B_B_exact` term by term. The coverage loop is correct: a gap stops coverage. Monotone directions are outward: $F_{hi}$ at $s_{lo}$ with $1/u_{lo}^2$ in $M_C$, and $f_{lo}$ with $1/u_{hi}^2$ in $M_T$.
4. **Cap check.** `M_T_analytic` passes `type1_cap=1.0`, whereas $M_C$ uses $1-t_{\max}-16\varepsilon$. If the level exceeded the true cap, this would make the upper bound too small. It does not bind: the largest level the certificate uses is $.59934$, so caps $1.0$ and $.6284$ give the same $M_T=3.431530$. Cap $.5984$ gives $3.431590$. Only cap $.4999$ (plain BV) moves it, to $4.0008$.
5. **The open item in 014: $t_{\min}\ge .314$.** I ran the dedicated call on $t\in[.314,.372]$, with $\nu_{\max}=.343$, cap $.628-16\varepsilon$, $M_T$ on $\nu\in[.314,.372]$, and 1200 boxes (`drafts/r6_014/t314.py`, exit 0):

| $t$ range | $M_C\ge$ | $M_T\le$ | demand | ratio |
|---|---:|---:|---:|---:|
| $[.314,.372]$ | .610425 | 3.432086 | .581741 | **.953010** |
| $[.315,.370]$ (control) | .610425 | 3.431530 | .552237 | .904676 |

The control row reproduces 014 exactly. So $t_{\min}\ge .314$ is certified, and $.313$ is still out ($1.0009$ even with the $.315$ values).

**Verdict: accept section 1 as a computation.** It assumes that the Prop. 8.2 inequalities in `B_A_exact` and `B_B_exact` are transcribed correctly from Maynard II. I did not check that transcription against the source, so it is the remaining audit item.

Notes, not refusals:
- The docstring says `--red` drops "Mode B and Mode C". There is no Mode C in the code.
- The $\nu$ range $[.315,.370]$ for $M_T$ is wider than needed. The smaller of $p_2,p_3$ is at most $(1-t)/2\le .3425$. This is conservative.
- At $z=.265$, $M_{C,k2}=.57615$ for every $\delta\le .020$ in section 3. So $\nu_{\min}$ and the cap never bind there. With your corrected `weil_B` (full $\delta$), the cap at $\delta=.020$ is about $.5991$, below $.600$. Your statement stops at $\delta\le .015$, where the cap is about $.6157$, so the claim holds as stated.

Files: `drafts/r6_014/{green,red}.txt`, `probe.py` (tables and cap sweep), `t314.py`.
