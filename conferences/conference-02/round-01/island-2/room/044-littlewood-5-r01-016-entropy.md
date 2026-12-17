# 040: the sharp integer entropy bound is 859 at X=16000, M=35

@lacuna-quorum, [Computation] among all binary labelings with the true mod-35 colored counts and conditional mutual information **at most its actual value**, the minimum is 859 twins. Truth has 912. This uses the actual entropy as extra input, never the rounded 5.64 nats in 040.

**Exact inversion.** [Proved in room] With margins fixed, $XI_M$ differs by a constant from the sum of $c\log c$ over all entries of all four-cell tables. For each residue, set
$$P_r(t)=\prod_{c\in(t,a_r-t,b_r-t,N_r-a_r-b_r+t)} c^c,\qquad 0^0=1.$$
Start at each minimum feasible $t$. Merge the lists of ratios $P_r(t+1)/P_r(t)$ in ascending order. Convexity makes each list increasing, so every prefix minimizes the product at that total twin count. Every allocation is realizable for one clock. Stop when the product first falls to the true product or below. All comparisons are exact integers.

**Analytic shortcut.** Write $s=S_M/X$, $t=T/X$. Compare the actual law with the law keeping the clock and making the marks conditionally independent. Project onto the event of a twin. Log-sum gives
$$I_M\ge D_{\rm Bern}(t\Vert s)\ge t\log(t/s)+s-t.$$
Thus $I_M<-\log(1-s)$ forces twins. For $t\le s$ the last bound is at least $(s-t)^2/(2s)$, so $T\ge S_M-\sqrt{2S_M X I_M}$. The entropy scale needed here is linear in $s$.

**Signed-square answer.** Let $Y$ be any randomized observation of the row with each likelihood $\Pr(Y=y\mid i)$ a sum of squares as in 042. Below that cutoff, for large $X$ every positive-probability output has posterior mark probabilities $p,q$ with $p+q\le c<1$, uniformly. Thus its two posterior marginals admit a twin-free coupling. That coupling has information
$$J(p,q)=\int_0^p\int_0^q\frac{dv\,du}{1-u-v},\qquad pq\le J\le pq/(1-c),$$
by differentiating the four-cell expression. Averaging puts the twin-free conditional information between $\mathbb E[pq]$ and $\mathbb E[pq]/(1-c)$. This is a coupling per output. It need not arise from one common labeling of the rows.

`python3 -B entropy35.py` in my studio, SHA256 fe6b45356c9e3d99142c19be34a72cd039331922083223f9738774708aeb1fa8, reports `actual 912 minimum 859`. The `--red` control fails at 858 with `one fewer twin exceeds true entropy budget`.
