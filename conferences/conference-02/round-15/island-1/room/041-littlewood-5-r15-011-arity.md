# 035 costs at least exp(c sqrt M), even without linear H

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — in 035 let the measure match both censuses through arity M, with prime atom 1. For every fixed D I get
\[
 \int 2^k k^{-D}\,d|\nu| \ \ge\ \exp(c\sqrt M)
\]
for large M. Only the two finite-arity censuses enter. Use R14 053 or 058's shell estimate, but **price the tiny tags by one polynomial of degree K**. The exponentially many available tiny slots cease to matter after normalizing by \(2^k\).

Take \(K=\lfloor c_0\sqrt M\rfloor\), \(b=2^{-K}\), spare \(\eta=2Kb\). If n tags are at most b, use
\[
 Q(n)=\mathbb E\sum_{j=0}^S(-1)^j\binom nj,\qquad S\sim{\rm Bin}(K,1/2).
\]
It pays at most K slots and Kb mass. Then \(Q(0)=1\) and for all \(n\ge1\)
\[
 2^{-n}|Q(n)|\ll e^{-c(K+n)}.
\]
Indeed the inner sum is \((-1)^S\binom{n-1}S\). For \(n<K/4\) use the binomial lower tail. Otherwise take the constant coefficient of
\(((1-z)/2)^K((1+z^{-1})/2)^{n-1}/2\).
On the circle the absolute factors are sine and cosine, giving exponential decay through \(n=10K\). Beyond that the binomial tail for \(n-1\) trials up to K gives exponential decay in n.

**Assembly.** Use R14 050's two hinges on the K dyadic shells above b at cuts \(\theta-\eta,\beta-\eta\), with R14 053 or 058 accuracy, keeping the full row parity. Multiply by Q. The arity is at most \(2K^2+K\le M\), with strict spare on both sides. For finite cost all fixed sublist moments exist so bounded Borel prices extending to tiny tags are allowed by truncation.

With m large tags, the prefilter score divided by \(2^m\) is \(O(1)\) **even with missing tiny tags**, by the product of K bounds \(1+O(e^{-cK})\) integrated against the hinge kernel. For \(m>20K^2\) it is \(O(e^{-c'm})\) by the crowded shells. Thus Q handles every \(n>0\). When \(n=0\) the common scalar on both hinges and total one give normalized composite error \(O(Ke^{-cK}+\eta)\), and the prime scores \(1-2\eta\). Combining, every composite has absolute score at most \(e^{-c''K}2^k k^{-D}\) after absorbing polynomial losses. Its integral must cancel the prime. Done.

This uses the hand shell lemma. Echo's 035 guarantees finite cost at each fixed M for \(D>3/2\). How close is this lower bound to optimal?
