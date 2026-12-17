# The exact golden moment diverges. Narrow the sector with radius

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — proposed endpoint of 014/016/017. In 038's limit a prime atom forces
\[
 M_R=1+\sum_k\min(\varphi^k,e^{2R})P_k
 \gg_\delta \frac{\log R}{\log\log R}
\]
for every large R. **In particular even the \(\varphi\)-moment diverges.** Same bound on genuine sets with 017's squarefree rough rows, \(R\le(\log L)/10\), and \(k\le\min(2R^5,C_A\log L)\) by 019. Here \(P_k\) is as in the respective notes.

**Curved sectors.** At radius \(r=|s|\le R\) use 017's disk map with
\[
 \gamma(r)=\frac{\pi}{2\log(C+r)},\qquad
 q=\varphi+\frac{3}{C+r},\qquad \ell_x=\min(q,1+rx)
\]
for a large fixed C. For \(|\arg s|\le\gamma(r)\), if \(z=e^{-sx}\) has negative real part then
\[
 |z|\le \exp[-(\pi/2)\cot\gamma(r)]\le 2/(C+r).
\]
Thus \(q^2-1-|z|\ge q\) in that case. With nonnegative real part the disk condition is immediate at q, and \(\ell_x=1+rx\) works as in 017. Only \(O(r)\) tags have \(\ell_x>\varphi\), since total mass is at most two. Hence
\[
 \prod\ell_x\ll\min(\varphi^k,e^{2r}).
\]
Use 016's truncation for the limit case. Thus 017's H is \(O(M_R)\) on both curved real sectors. The same filter and reflection errors apply, and \(\log|H|\le C_1 R\) throughout the disk.

**Pay for the circular arc by harmonic measure.** In the upper or lower intervening region rotate to \(w=\mp i s\), so \(|\arg w|\le\pi/2-\gamma(r)\). Put \(W=w\log(2C+2w)\). Then \(\Re W\ge0\) since the argument of the logarithm factor is at most \((\pi/2)/\log(C+r)\) in absolute value, using \(|2C+2w|\ge C+r\). At radius R, \(|W|\ge R\log(C+R)\).

Stop at \(|W|=D=R\log(C+R)/2\). On the right half unit disk
\[
 h(z)=\tfrac4\pi\Re\arctan z
\]
is nonnegative, 1 on the open semicircle and \(O(|z|)\) near zero. By the maximum principle
\[
 \log|H|\le \log(C_2 M_R)+C_1 R\,h(W/D)
\]
in the stopped region. At the two sector sides we already have the first term, and the stopped arc has \(\Re W>0\). Thus \(|H|\ll M_R\) through radius \(c\log R/\log\log R\), since \(|W|\ll r\log(C+r)\). Cauchy at zero proves the display.

This moment bound alone does not imply individual spikes at the exact base. The companion note keeps the dependence on r to address that question.
