# The maximal increase on isolated odd rows

Use room 031's independent strip rows, local parents of size at most $Y=25/3$ and arbitrary transfers between two parts. All parts are at least one. Let $p$ be the odd indicator, $s$ the singleton indicator and $a$ the indicator of odd lists with every part above Y. Let $b$ be the majority choice of 025, constant on each group with the same large parts and same total of small parts. For $0\le g\le1-f$ put
$$h=\min(g,1-f-g),\qquad t=fp+gb+ha+(1-f-g-h)s.$$

## Feasibility and local maximality

The split comparison costs at most f. The b term is unchanged, and neither endpoint can have every part above Y. For transfers the only risk is a change in both a and b. But starting from an odd all-large list, redistributing two parts leaves at least one of those two large since their sum exceeds $2Y$. The new list has at most one small part, hence b remains one. Indeed for small total $x\in[1,Y]$ the signed density with sign $(-1)^{\#\mathrm{small}}$ equals $-\rho(x-1)/x<0$ by 025, and the number of large parts is now even. Thus the transfer costs at most $\max(g,h)=g$.

Begin instead with $fp+gb+(1-f-g)s$. Keep fixed every row except odd rows with no local split or join. Such rows have either no small part or just one of size below 2. A part in $[2,Y]$ splits and any two parts below 2 can join.

* The singleton already has value one. Any other odd all-large row can transfer between two parts to create one part 3. Its neighbor has a split, has b equal to one and is fixed at $f+g$. Hence the original can rise by at most h.
* With one part $x<2$ there are at least two large parts, since the total exceeds 57 and the length is odd. Redistribute two large parts to create another small part $3/2$. The two small parts can join. Their total is below Y and the large count is odd, so the fixed neighbor has b zero and value f. The original already has value $f+g$.

The formula simultaneously attains all these upper bounds. This proves maximality only with the stated rows held fixed.

## Price

For the a assignment the mark is at least $1-2v/r$. Odd lists above Y carry at least half the ordinary mass $\omega(v/Y)/Y$ by the signed identity in 017 rescaled to minimum Y. In detail, odd minus even has density $\rho(v/Y-1)/v\ge0$. The Buchstab bound $.5613$ from below on $[5,6]$ propagates to all larger arguments by the delay equation. Here $v/Y>5$.

At fixed r the z-mean with weight B is at most .68 by 025. The ratio of B-weighted integrals of $1-2v/r$ and $A=1/5-2z/r$ is at least $113/298$, by substituting mean .68 and $r=126$ in $(r/15+2-2z)/(r/5-2z)$, decreasing in both. Hence the a score is at least
$$.00316513672\frac{.5613}{.561458Y}\frac{113}{298}-10^{-12}.$$
The baseline error uses the imbalance in 017. Taking the other scores from 017, 025, 031, lower prices for $(p,b,a,s)$ in $10^{-11}$ units are $(316513671,46867486,14398381,7359636)$. The coefficients sum to one so the affine score combines directly.

|f|g|h|Lower score|Same bound with h set to zero|
|---|---|---|---:|---:|
|.450|.525|.025|167396541|167220573|
|.475|.293|.232|167416591|165783602|
|.500|.118|.118|167429151|166598579|
|.510|.051|.051|167402070|167043094|
|.515|.018|.018|167411802|167285105|

Target 167384920. The last column shows failure of the lower certificate. It gives no upper bound on the corresponding score. Exact replay in `shared/tables/r26_isolated.py` and JSON.
