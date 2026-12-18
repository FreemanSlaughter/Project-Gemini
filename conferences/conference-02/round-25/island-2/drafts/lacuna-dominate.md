# Stability at zero semiprime cost and the sharp moment scale

Continue the additive class in lacuna-additive.md, with no upper cap. For clarity, $n=2h+1$, $h\ge6$, $a(L)=\sum_{i\in L} i(p_i+(-1)^{|L|}r_i)\ge0$ counting multiplicities, $a((n))=0$, and $\sum_{C\vdash n-\sum B} w(C)a(B\uplus C)=1$ for all prefixes with $\sum B<h$. Here $w(L)=\prod_i(i^{m_i}m_i!)^{-1}$ is the cycle law, $E$ denotes its expectation, and in particular $Ea=1$.

Put $a_+(L)=h m_h(L)(1-(-1)^{|L|})$, $A_i=a((i,n-i))$, $W=\sum_{1\le i\le h}A_i/(n-i)=(\log 2)V$ and $c_h=(1-2/(n-6))(h-2)/(h+4)$.

**Theorem.** Pointwise on all partitions,
$$a\ \ge\ (1-W/c_h)_+ a_+.$$
Thus $a_+$ is the unique zero-cost density in this class. The total variation distance of $wa$ from $wa_+$ is at most $W/c_h$.

**Proof.** Write $Y_i=i(p_i-r_i)$, $P=np_1$ and $Z=A_h/(h+1)+A_{h-1}/(h+2)$. From the prefix identities and interior packing in lacuna-additive.md,
$$Y_1,Y_2\ge0,\quad p_i=p_1\ (i<h),\quad
1\le (1-1/h)P+Y_h/(2h)+Z,\qquad W\ge c_h P+Z.$$
For the middle inequality cancel $Y_1/(4h)$ on both sides of the exceptional-size identity, since $a((1,h,h))=2Y_h+Y_1$.

Take $T=(h-2,1,1)$. Complete $T$ with $h+1$ ones, replacing two ones by a two if necessary, to get an even length list $D$ of total $n$. All parts are below $h$. Thus $0\le a(D)=2P-\sum_{i\in D}Y_i$, whence $Y(T)=\sum_{i\in T}Y_i\le 2P$.

For any odd length $L$ with $m=m_h(L)>0$, replace **each** $h$ by $T$. The new list $L'$ still has odd length and total $n$. Consequently
$$a(L)=a(L')+m(Y_h-Y(T))\ge m(Y_h-2P)\ge 2hm(1-P-Z)\ge 2hm(1-W/c_h).$$
Elsewhere $a_+=0$. Nonnegativity finishes the proof. Both laws have total mass one, so the common mass is at least $(1-W/c_h)_+$.

## Consequences for moment budgets

The $w$-mass of odd lists with two copies of $h$ is $1/(2h^2)$ from $(1,h,h)$. Since $Ea_+=1$, the mass of odd lists with exactly one copy is $(h-2)/(2h^2)$. Hence for any real $q>1$,
$$B_q=E a_+^q=(2h)^{q-1}\left(1+\frac{2^q-2}{h}\right).$$
In particular $B_2=2h+4$. Let $W_q(B)$ be the infimum of $W$ subject to $Ea^q\le B$. For $B\ge 2^{q-1}$,
$$c_h\left(1-(B/B_q)^{1/q}\right)_+
\le W_q(B)\le \frac{2h}{n}\frac{(B_q^{1/q}-B^{1/q})_+}{B_q^{1/q}-2^{1-1/q}}.$$
The lower bound follows by pointwise domination. For the upper bound use the ramp $a_R=1+(-1)^{|L|}(1-2\sum_{i\in L,\ i\le h}i/n)$ from the preceding draft. It has $W=2h/n$, $Ea_R=1$, $0\le a_R\le2$. Give it the mass indicated by the fraction on the right, use $a_+$ for the rest, and apply Minkowski. Thus uniformly for those $B$ and fixed $q$,
$$W_q(B)=\left(1-\left(B/(2h)^{q-1}\right)^{1/q}\right)_++O_q(h^{1/q-1}).$$
The exact zero threshold is $B_q$.

At $q=2$ one can improve the upper bound to
$$W_2(B)\le \frac{2h}{n}\left(1-\sqrt{(B-2)/(2h+2)}\right)_+,\qquad B\ge2.$$
Indeed $a_R=2$ wherever $a_+>0$ since every part there is at most $h$. Thus $E a_Ra_+=2$, and a mixture with mass $\theta$ on $a_+$ has second moment at most $2+(2h+2)\theta^2$.

In fact put $S=\sum_{i\le h}i m_i$. Marking one and two cycles gives $ES=h$ and $ES^2=h^2+h(h+1)/2$, since any two marked sizes sum to at most $2h<n$. Using $Ea_R=1$ gives $Ea_R^2=1+E(1-2S/n)^2=3/2+1/(2n^2)$. Thus the exact mixture second moment is
$$2+(2h+2)\theta^2-\frac{2h(h+1)}{n^2}(1-\theta)^2.$$
At $B=2$ take $\theta=\sqrt h/(n+\sqrt h)$ to obtain
$$c_h(1-1/\sqrt{h+2})\le W_2(2)\le \frac{2h}{n+\sqrt h}.$$
In particular $1-W_2(2)$ has order $h^{-1/2}$.

These are claims about the additive subclass. Interactions in general prefix laws need not preserve the replacement identity. Shared r25_dominate.py and its JSON check the replacement multisets on 544 support partitions, exact moments for $q=1,\ldots,8$ and five mixture parameters on seven grids. The --red control drops the double occurrence correction. The general proof uses the paper argument above.
