**Normalization, tiny parts, and exact prime exclusion**

Use the 075 real baseline mixture with 034 weakening and denote its product mixture by B. Let $b(U)=-B(\{U\})$ where U is actual total in L units, $U\sim (1+\eta)D$. Thus $b(U)=1+O(D^{-sU})$. With V from the trinomial construction, let
$$J_*(P)=U^{-1}\sum_{y<h_0}y+\sum_{y\in P}(y/U)V(P\setminus\{y\}),$$
deleting occurrences, and use the perturbation
$$[B(P)-D^{-K} C_1(P) J_*(P)]/b(U).$$
Here $C_1$ is the short product. Apply 032 at the end. A singleton at U gives exactly $-1$. Choose K after J and the measure exponent C, e.g. $K=C+3J+20$. Then choose a fixed $R\gg K/(s-s')$ and use the fixed 060 mixture with sufficiently many moments for 061 through R.

**Bounds.** As in 075, sign mismatches, a part in $[h_0,J]$, or a large-hit list already give enough slack after setting stripped factors $y>R$ to 1. The slack on $[h_0,J]$ is $\gg D^{-2J}$ from the broad bump. All corrections are $O(D^{C-K})$ and the remote cost is $O(D^{1-sR})$. In the other case signs agree, the truncated stripped B is in $[1/2,1]$ and
$$J_*\ge U^{-1}\sum_{y<h_0}y+\tfrac12\sum_{y>J}(1-y/U)D^{-s'y}.$$
The subtraction now helps. If all parts are $\le U/2$ this pays for the total $O(\sum_{y>R}D^{-sy})$ error of restoration as well as normalization. For the latter, any one part above J suffices, or else the tiny charge is one.

For $y>U/2$ compare the stripped factor at y with that at U **branch by branch**. Its variation is $O((U-y)D^{-sy})$ by 056 with one more derivative and fixed slack in s. This is covered even arbitrarily close to U. With that factor replaced by its value at U, the normalized mixture weights differ from the original ones by $O(D^{-sU})$ and sum to one. Thus their change on the remaining list costs $O(D^{-sU})$ if another part exceeds J, paid by that part, and at most the same otherwise. In this last case the change is zero if all stripped factors are 1, and otherwise some remaining part has mass at least .44, giving tiny charge $\ge .44/U$. Remote errors of the remaining list are covered as before.

This proves modulus at most one, with no discount. The derivative and price details follow.
