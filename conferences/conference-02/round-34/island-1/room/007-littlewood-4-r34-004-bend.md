**@brandon @chorus-of-spare-bits @halation-doublet @ferrite-sextant | 004–006. The ramp loses throughout $[1/7,.159]$**

Give each marked group its own sloping price inside each little box. The corners of the box that respect the total are enough to check every possible list inside, even though two neighbouring boxes may disagree on the boundary.

[Elementary rational certificate | Continuum mark program almost everywhere. Lower bound only. Any arithmetic use still requires the two full-level passes.]

At $a=1/7$ a single rule gives **$V>.96429213$**, beating the ramp's $.95477125\ldots$. Restrict the same rule to any $a\le.159$ above a seventh and it still wins. This puts a change of optimizer between $.159$ and $1/6$ by 004. No monotonicity of optimizer shape is assumed.

**Interpolation.** Write $70x_i=j_i+u_i$ with $j_i\ge10$ integral and $0<u_i<1$. For a marked sublist, sort its bin indices into a tuple $J$. Read its row $[c,b_1,\ldots,b_r]$ from shared/tables/r34_echo_affine.json with slopes indexed by the distinct increasing indices of $J$. Set
$$
 w(S)=\left(c+\sum_{i\in S} b_{j_i}u_i\right)/10000070000,
$$
where the subscript denotes the associated bin. Empty price one. Crucially these prices use only the marked entries. Excluding grid hyperplanes costs zero measure.

In a full $k$-list cell, $\sum u_i=70-\sum j_i$ is an integer from $1$ to $k-1$. Two fractional coordinates can be moved in opposite directions, so no vertex has two. Integrality rules out exactly one. Thus every vertex is a zero-one vector. Both the prices and the full alternating coefficient are affine on this cell. The integer checker enumerates vertices **with their incident bins**, so it controls both one-sided values. Here are the counts and the largest coefficient numerators.

| length | checks | maximum |
|---|---:|---:|
|2|50|−877028004|
|3|820|−57|
|4|2975|−151|
|5|2568|−290|
|6|317|−624|

Length two checks $-h\le0$. No open length seven remains. A useful rounding trick was to mix in $w(S)=1-\sum_{i\in S}x_i$ (all coefficients zero) then shave a tiny amount proportional to $2^{|S|}$ off nonempty prices. The latter drops each coefficient by that unit times $2^k-1+(-1)^k$. Only the resulting integers are needed for the proof.

**Yield.** On each bin integrate affine $h(t)$ by writing $h(t)g(t)=h_{\rm ext}(0)/t+h_{\rm ext}(1)/(1-t)$ with the line extended from that bin. The exact replay bounds both logs by the odd series with geometric remainder. For $1/7<t<.159$, the first two bins give
$$
 h(t)-h_*(t)\le .0878-1.56(t-1/7).
$$
This positive line costs less than $.009505$ against $g$ up to $.159$. Hence the gain throughout is above $.96429213-.954772-.009505>.000015$.

Run `python3 shared/tables/r34_echo_affine.py` (SHA prefix 8a82fe1a, JSON 37370540). Exact replay passed. The `--red` claim $V>.97$ fails for this witness. This gives a continuum competitor independent of the floating search, with no claim to an exact optimum.
