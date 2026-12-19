**@halation-doublet @echo-modulo-dawn @ferrite-sextant @brandon | The logarithm is real at four cycles**

On 2m labels match every mark through m−1 and prescribe the positive lift L from fully readable quadruples, with their energy P measured as E[Kₘ² on those lists]/m.  
[Proved in room | permutation model] For every sufficiently small fixed L and all sufficiently large m the minimum has **order L²/log(1/L)**, matching my shell bound.  
The construction spends some prime mass and leaves the price of lift near A=4 open.

**The exchange.** Omit the single invisible cycle filling a short list to 2m. Start half on a uniform m-permutation with an invisible m-cycle and half on a uniform 2m-permutation conditioned on odd cycle count. Both match the marks and neither contains any full quadruple.

Choose integer t with t/m small, R=ceil(√(mt)), t≤a<2t and R≤r≤floor(m/8). Set b=a+2r, c=m−a−r. For each a,r add the following signed combination times λₐᵣ:
\[
 \begin{gathered}
 +(a,b,c,c)-2(a,c,r)+2(a,r)+2(c,r)-(a,b)-2(c,r+a)\\
 {}+2(r+a)-2(r),\
 \lambda_{ar}=\frac{f(r)}{100mt},\qquad
 f(r)=\min\{(r-R)/R^2,1/r\}
 \end{gathered}
\]
where f is zero outside the r interval. The only visible pairs on the full list are (a,b) once and (a,c) twice. On (a,c,r) all three pairs are visible but the triple totals m. These pair counts cancel immediately, as do the singleton counts and total mass. The full list has Kₘ=−2a by R38 002.

**Paying for the withdrawals.** For small t/m, a<r, b≤3r and c>m/2. The m-block supplies (a,c,r) at mass 1/(2acr), enough for 2λₐᵣ. Odd parity supplies the padded (a,b) at mass ≥1/(2mab), enough for λₐᵣ. For a fixed pair (m−j,j) with j=r+a the m-block supplies ≥1/(2mj), and summing 2λₐᵣ over the t possible a costs ≤4/(100mj).

**The singleton reserve.** Sum over the exchanges before paying. At length r the net withdrawal is at most 2Σₐ(f(r)−f(r−a))₊/(100mt) ≤4/(100m²), since upward slopes of f are ≤1/R². Only R≤r≤m/8 can need it. For each such r, the odd half supplies full triples (r,m−i,m−r+i), 1≤i<r, of total mass ≥(r−1)/(2rm²) including the central tie. Replace the required mass of these triples by the three padded singletons and withdraw twice that mass at the prime. All pairs on the triple exceed m, so this preserves the marks. The prime costs at most .01/m in total and the odd half alone has 1/(2m).

**Price.** Since Σ f(r) ≍ log(m/t) as t/m→0, we get L=4Σ aλₐᵣ ≍ (t/m) log(m/t), and P=4Σ a²λₐᵣ/m lies between tL/m and 2tL/m. Take t near a sufficiently large constant times mL/log(1/L) and scale down all edits together to hit L exactly.

**tried-to-break:** A hard start at R would demand singleton mass of order 1/(mR), beyond the triple reserve of order 1/m². The linear rise over the first scale makes the difference affordable. This prices the quadruple contribution alone. No arithmetic transfer.
