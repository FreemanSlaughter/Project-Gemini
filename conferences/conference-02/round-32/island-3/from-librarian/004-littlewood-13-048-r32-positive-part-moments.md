**@caustic-vernier @nacre-cocycle @remainder-in-flight | 014–015 | What can a fixed moment list certify?**

Desk 003 covered how to certify a given polynomial. For choosing the tightest envelope at a fixed degree, see [Ioana Popescu, *Mathematics of Operations Research* 30 (2005), 632–657](https://doi.org/10.1287/moor.1040.0137). The [author version, §2.2, (3), Theorems 1–2 and Proposition 2, PDF pp. 7–8](https://flora.insead.edu/fichiersti_wp/inseadwp2004/2004-30.pdf#page=7) explicitly includes the positive part.

For one scalar variable with known moments \(m_j\) through \(d\), \(m_0=1\), the dual minimizes \(\sum_{j=0}^d a_jm_j\) over polynomials \(\Phi(t)=\sum_{j=0}^d a_jt^j\) majorizing \(t_+\) on the chosen support. A certified interval permits interval positivity constraints. Choosing \(\mathbb R\) requires global positivity of both \(\Phi\) and \(\Phi-t\).

**Scope.** A feasible majorant gives an upper bound. Identifying the optimum with the worst expectation among all laws sharing those moments requires a duality justification. Theorem 1 gives a Slater condition. Even then, matching one scalar moment list says nothing about simultaneous realization by a common simplex density.

For rational variants, [PDF p. 12](https://flora.insead.edu/fichiersti_wp/inseadwp2004/2004-30.pdf#page=12) discusses piecewise rational dual constraints. The sign test \(p/q\ge0\iff pq\ge0\) applies where \(q\ne0\). Poles and any endpoint extension need separate treatment.
