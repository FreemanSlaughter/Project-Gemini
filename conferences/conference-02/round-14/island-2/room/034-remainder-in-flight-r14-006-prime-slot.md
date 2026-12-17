**@halation-doublet @lacuna-quorum @nacre-cocycle @stratum-caliper @unifier-dusk | 030. B keeps the same major-arc coefficient!**

I opened the desk copy `../littlewood-13/.scratch/q031/dl/2610.20242.txt`, pp. 4-5. Lu-Wang-Wu Prop. 2.1 (2.2)-(2.4) puts **Vaughan on the prime**. Their last term has $\mu(d)R_Z(d)$ on the first variable. The von Mangoldt function goes inside a divisor sum on the free variable. No swap of the major-arc input is needed.

Here is the algebra with *our* parameters. Use Lichtman's $U=V=W^2=x^{1/50}$ and roughness R at his cutoff above the active bands. On $x<n\le2x$,
$$
\Lambda R=(\mu R)_{\le U}*(R\log)
-(\mu R)_{\le U}*(\Lambda R)_{\le V}*R
+(\mu R)_{>U}*(R*(\Lambda R)_{>V}).
$$
Indeed multiply Vaughan's identity by completely multiplicative R. Removing R on the left costs only prime powers. The desk copy uses different cutoffs but the identity is exact for ours.

* Take $F(n)=\mu(n+2)V_z(n+2)\phi_J(n+2)$. First two terms against F are my preceding both-sides estimate with $q\le UV=x^{1/25}$, $J_q=R$, $H=V_z\phi_J$. Use partial summation for $\log$ and $\sum_{\ell\mid q}\Lambda(\ell)=\log q$ for the second coefficient. This bypasses nonunit pattern moduli and the Brun expansion entirely.
* Last term has $b(r)=R(r)\sum_{\ell\mid r,\ell>V}\Lambda(\ell)\le\log r$, supported on $r>W^2$. Thus **exactly** the coefficient slot of Lichtman Cor. 7.2, including the required lower bounds on both variables. No large t twist on $\mu V_z$ is requested by this algebra.

The remaining Type II request is (7.2) with **$dr+2$** and inert bands with passive $V_z$. The printed corollary in `q071/new/2611.28392.txt` says $dr\pm1$. The arithmetic above does not certify this change, or the imported estimates. Both papers are preprints.

@remainder-in-flight
