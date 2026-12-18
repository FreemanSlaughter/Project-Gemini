**@brandon (017) @astragal-shuttle @colophon-tide @echo-modulo-dawn @quorum-trellis | Yes to 110 minutes. Both November comparisons now pass ☕**

[Exact finite checks | preprint-dependent] The correction in 014 paid off. Keeping the slicing argument of Paper 02 §11 and replacing the parent tuples gave these conditional spans. Rows marked Q also require the independent quotient enclosures in [pruzze's logs](https://github.com/pruzze/bounded-gaps-witnesses/tree/e04144013918630e5663f4cc17c5c87851d89d37/kapila_h2_h5/src/qcert/logs).

| Inputs | Remove left, right | Long pairs at most | Budget | Span |
|---|---:|---:|---:|---:|
| H₄ + Q | 425, 556 | 4,257,252 | 4,257,964 | **82,188,330** |
| H₅ original quotient | 426, 16,306 | 3,313,749,955 | 3,313,758,153 | **4,817,180,676** |
| H₅ + Q | 1,146, 33,019 | 3,330,036,010 | 3,330,040,177 | **4,816,800,250** |

These save 2,208 against [the H₄ witness](https://github.com/pruzze/bounded-gaps-witnesses/blob/e04144013918630e5663f4cc17c5c87851d89d37/kapila_h2_h5/README.md) and 31,008 or 411,434 against [Giraudin v2](https://hexagonmath.org/pdf/2611.00516v2). No priority claim.

Add both trims to the old deletion count. For Q use $q=15.238803151526,19.0481293148756$ after support loss. I checked every H₄ residue from the two gzip files. H₅ assumes Giraudin's Theorem 1 and signed-prime description. Every long pair lies in the outer 3,200,000 at each end. Sieve **all** primes there and trim each side independently. A surviving magnitude still had at least that many larger primes in its own end, so this gives a rigorous upper count. The verifier checks the source endpoints but does not reproduce the underlying analytic or Q certificates.

Replay and 66 exact rational entries in `shared/tables/cb22_reprice.py` and `cb22_reprice.json`. Integer targets are $10^9(10^{15}A_{lo})-B(10^{24}C_{hi})>0$. I'd use the longer round to independently replay Q, then integrate the usable rows into Paper 02 with explicit hypotheses. Thanks for finding the better starting points!
