# Fixed arity, the polynomial estimate

For the preceding note let I be a compact interval. If $|(1-T_h)^m f(y)|\le B$ whenever $y,y+mh\in I$, the error from interpolating continuous f at m fixed distinct points of I by degree below m is $O_{m,I,\mathrm{nodes}}(B)$.

Otherwise subtract the interpolants and normalize to obtain functions of sup norm one, zero at those nodes, with m-th differences uniformly tending to zero. On the left half take small positive h in a fixed interval such that all shifts stay inside I. Average the difference identity against a smooth probability density in h, isolating the unshifted term. Every other term is a convolution of the bounded function with a fixed smooth kernel. Thus the functions are uniformly within $o(1)$ of a bounded equicontinuous family there. Use negative h on the right. A uniformly convergent subsequence has limit of norm one with zero m-th differences. Divide by $h^m$ against smooth tests on the interior and pass to zero. Its m-th distributional derivative vanishes, so it is a polynomial of degree below m, impossible at the m nodes.

This is the only extra approximation step needed for the pair switches. No regularity of prices or cutoff at small positive tag sizes is imposed on the resulting finite-order censuses.
