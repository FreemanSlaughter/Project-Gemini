# Reproducing Paper 03

The working manuscript is [main.pdf](main.pdf). The proofs use published distribution and sieve results. Preprints in the bibliography supply comparisons. Priority is open.

## Finite checks

In the conference tree, `python3 -I verify_editions.py` compares the ten
headline rows of 03S and two fixed-polynomial comparisons with the archival
tables and shared JSON files. It checks the printed contributions and
their sums. The individual verifiers below establish the inputs.
Running with `--red` substitutes the old fixed-polynomial cutoffs 75 and 48
in memory and must fail against the changing-polynomial cutoffs 60 and 39.

Run the following in this directory using Python 3.10 or later. The scripts use the standard library and require assertions to be enabled.

```sh
set -e
python3 -I verify.py
python3 -I verify_tail.py
python3 -I verify_capped.py
python3 -I verify_buchstab.py
python3 -I verify_shell.py
python3 -I verify_krylov.py
python3 -I verify_spare.py
python3 -I verify_stairs.py
python3 -I verify_enlarged.py
python3 -I verify_sym42.py sym42.json
python3 -I verify_fifth.py fifth.json
python3 -I verify_radial.py
python3 -I verify_peel.py
python3 -I verify_rotate.py
python3 -I r23_enlarged_b5_b7_verify.py
python3 -I verify_shift_density.py
python3 -I verify_dilates.py
python3 -I verify_twelve.py
python3 -I verify_seven.py
python3 -I verify_patterns.py
python3 -I verify_triangle.py
python3 -I ../../tables/r23_d20_b5_sym_verify.py ../../tables/r23_d20_b5_sym.json
python3 -I ../../tables/r23_b5_ladder_verify.py ../../tables/r23_b5_ladder.json
python3 -I r23_spectrum.py r23_spectrum.json
python3 -I verify_conditional.py
python3 -I r23_conditional_eh_pintz_verify.py
```

| Check | Inputs and scope |
| --- | --- |
| verify.py | Degree-six coefficients in margin.tex and the quarter-step Dickman bound |
| verify_tail.py | Degree-ten moments from r22orbit5_10.json and the paired-divisor margins |
| verify_capped.py | Product cutoff and two linear sieve depths |
| verify_buchstab.py | Direct odd counts, Theorem 1.1 |
| verify_shell.py | Mixed moments and three shell rows, Theorem 10.1 |
| verify_krylov.py | Five tuples, degree-31 moments and margins, Theorem 1.2 |
| verify_spare.py | Fixed-radius example at distance 130, the 29-tuple, degree-31 moments and three integral bounds |
| verify_stairs.py | Distance 56, the 15-tuple, dilated inner products, 400 radii and both signs of the comparison |
| verify_enlarged.py | Intermediate example at distance 48, the 13-tuple, enlarged support, restricted prime projections and the two roughness cutoffs |
| verify_sym42.py | Intermediate example at distance 42, the 12-tuple, 26 knot vectors, 800 radii and both roughness cutoffs |
| verify_fifth.py | Theorem 1.3, all five tuples, the one-fifth mesh and all ten signed margins |
| verify_radial.py | Independent radial integration at distance 42 on both meshes, with outward bounds on all sixteen numerical contributions |
| verify_peel.py | Theorem 15.1, four nested projections and the two cutoffs at distance 16 |
| verify_rotate.py | Theorem 15.2, two polynomial choices and four rows with a modified correcting square |
| r23_enlarged_b5_b7_verify.py | Five factors in distances 26 and 30, seven in distance 20 and three failing cutoffs |
| verify_shift_density.py | Endpoints of the four cases in the two-row argument and all differences of four columns modulo five |
| verify_dilates.py | The six columns for a multiplier divisible by three and the four optimal slopes for the abstract difference problem |
| verify_twelve.py | Twelve residues modulo 15, all eleven possible exceptions and the column sums forcing two repetitions modulo 11 |
| verify_seven.py | Four plus three positions, column counts after scaling by a multiple of three, and six optimal slopes from the seven-tuple hypothesis |
| verify_patterns.py | Parity improvement in the two-colour recursion, counts in three intervals, slopes and controls |
| verify_triangle.py | Neighbourhood edge bounds, concavity and domination at every integer, three shorter intervals and their slopes |
| r23_d20_b5_sym_verify.py | The distance-20 bounds for five and seven factors with the fourth small-factor contribution and both failing controls |
| r23_b5_ladder_verify.py | The three five-factor rows at distances 26, 30 and 36 and the corresponding tighter cutoffs |
| r23_spectrum.py | Checks the rational spectral ceiling 9999/10000, the failed 9998/10000 test and the Bernstein blocks against the local JSON |
| verify_conditional.py | Divided-power moments and the three sufficient distribution levels |
| r23_conditional_eh_pintz_verify.py | The 18 rows of the joint threshold table and its two failing controls |

To reproduce the distance-56 table, run `python3 -I verify_stairs.py stairs.json`. The output matches [r23_stairs.json](../../tables/r23_stairs.json). The printed decimals are for orientation. The JSON stores the rational bounds rounded down to units of 1/10,000,000 and the exact sums of those bounds. Replacing exponent 9 by 8 makes this lower bound negative.

The degree-nine calculation is an intermediate illustration in divided.tex. The final distance-sixteen claims use the degree-ten witness. The separate files verify_extend.py and nacre-simplex-ladder.tex record alternative calculations from the conference.

Run `python3 -I verify_enlarged.py enlarged.json` to regenerate [r23_enlarged.json](../../tables/r23_enlarged.json). The four inputs are rounded down before summation. The lower bound is positive at exponent 1/112 and negative at 1/100. The negative result applies only to this certificate.

For the intermediate distance-42 example, [sym42.json](sym42.json) supplies the 26 coefficient vectors as decimal strings. The verifier reads these as integers, recomputes the rational bounds and compares the entire result to the file. The margins at cutoffs 1/140 and 1/112 are respectively 379 and -9257 in units of 1/10,000,000.

For Theorem 1.3, [fifth.json](fifth.json) contains the five sets of coefficients and support parameters. The passing cutoff is 1/rough_den. The comparison cutoff is red_bin/mesh, keeping every coefficient fixed. To regenerate the full table, run

~~~sh
python3 -I verify_fifth.py fifth.json check-fifth.json
cmp check-fifth.json ../../tables/r23_fifth.json
~~~

At distance 16, the original nested projections give 11 factors at cutoff 1/210. Changing the correcting square gives 1/195 with the original polynomial and 1/189 with the fitted polynomial. The latter margin is 9894 in units of 1/10,000,000,000. The same calculation fails at 1/188. The following commands regenerate all three files for byte comparisons against the conference tables.

~~~sh
python3 -I verify_sym42.py sym42.json check42.json
cmp check42.json ../../tables/r23_sym42.json
python3 -I verify_peel.py check-peel.json
cmp check-peel.json ../../tables/r23_peel.json
python3 -I verify_rotate.py check-rotate.json
cmp check-rotate.json ../../tables/r23_rotate.json
~~~

## Lean

With Lean 4.34.1 installed, run the following single-file check.

```sh
lean +leanprover/lean4:v4.34.1 ShiftMargins.lean
```

ShiftMargins.lean imports Std. It checks the rational level and margin inequalities for nine direct rows, the three shell subtractions, a rational difference-of-squares identity, and the distance-130 arithmetic. It prints the axiom dependencies for all five theorems. The interval enclosures and moment computations are inputs to these statements. The analytic arguments and conclusions about infinitely many primes are in the manuscript.

The conference scribe's separate file [Island2.lean](../../../lean-notes/ConferenceNotes/Conf2Round22/Island2.lean) covers preliminary margins and the conditional threshold products. Its theorem `buchstab_krylov_rows` independently checks the exact gaps for all nine direct rows and compares the five Krylov ratios with their stated lower bounds.

The [Round 23 file](../../../lean-notes/ConferenceNotes/Conf2Round23/Island2.lean) checks the distance-56 tuple, support and two signed margins in `stairs_admissible` and `stairs_margins`. It takes the four contributions from the calculation as inputs. It also checks the conditional two-dimensional matrix quotient and the three distance-sixteen shell margins.

For distance 48, the same file proves `enlarged_admissible` and `enlarged_margins`. They check the tuple, all three support inequalities and the signs of the two margins. Python supplies the knot interpolation, projected moments and cell bounds.

At distance 42, the Round 23 theorems sym42_admissible and sym42_margins check the tuple, support and two signed margins. The polynomial integrations, interpolation and cell bounds are Python inputs. The conditional theorems check the 18 tuples, level inequalities and two failing controls using the supplied lower bounds on the quotients.

For distance 16, peel_rows and rotate_rows check support and signed margins. The theorems rotate_identity and rotate_pairs check the square identity and scalar choices. The projected integrals, sieve bounds and orthogonality argument remain external to Lean.

The Round 23 theorems fifth_tuples and fifth_margins cover the five rows of Theorem 1.3, and b5b7_tuples and b5b7_margins cover the three five- and seven-factor rows. Each pair checks admissibility, support and both margin signs given the cell sums.

Theorem 18.1 uses the six-position conclusion from Section 15 with arbitrary admissible shifts. The Round 23 theorems density_cases, mod5_difference and six_admissible check the four rational cases, the column choice and admissibility. The finite extension argument and sharpness examples are in the text. To compare the arithmetic with the published tables, run

~~~sh
python3 -I verify_shift_density.py density-check.json
cmp density-check.json ../../tables/r23_shift_density.json
python3 -I verify_dilates.py dilates-check.json
cmp dilates-check.json ../../tables/r23_dilates.json
~~~

Theorem 18.2 applies the extension rule to twelve positions. Run

~~~sh
python3 -I verify_twelve.py twelve-check.json
cmp twelve-check.json ../../tables/r23_twelve.json
~~~

The failing example changes the last residue from 0 to 10. Giving every multiple of 15 modulo 1155 weight 1/2 makes every final lift cost at least one because two earlier residues equal 10. This checks the strict extension condition.

Theorem 18.3 uses the seven-position calculation. Compare the exact data with

~~~sh
python3 -I verify_seven.py seven-check.json
cmp seven-check.json ../../tables/r23_seven.json
~~~

Omitting the relabelling of the five columns makes the last step fail for masses 1, 3/2 and 0 on the three distance classes. Spread each mass equally over the seven lifts. The last cost is then exactly one at every lift.

Theorem 18.4 raises the first slope in Theorem 18.2 to 1/33. The script checks the word, the savings and reuse inequalities, the two sequences of base columns and all eleven-cycle covers with first start zero. As a failing control, second start 2 gives only three safe third starts, with capacity 21 instead of the required 35.

~~~sh
python3 -I verify_cycle_density.py cycle-check.json
cmp cycle-check.json ../../tables/r23_cycle_density.json
~~~

The earlier 7/243 calculation is retained for comparison. The Round 23 Lean theorem paired_density_checks covers the earlier scalar inequalities and control.

~~~sh
python3 -I verify_paired_density.py translated-check.json
cmp translated-check.json ../../tables/r23_paired_density.json
~~~

Theorem 18.5 uses two repetitions modulo eleven. Check the ten possible prefixes, all 48 linear costs on the appropriate vertices and the two slopes with

~~~sh
python3 -I verify_triple_dilates.py triple-check.json
cmp triple-check.json ../../tables/r23_triple_dilates.json
~~~

The control uses the middle continuation for prefix 0011 at the right-hand vertex (0,1/4,1/4). Its final cost divided by the mass is 9/4, exceeding 11/5.

For simultaneous shifts run

~~~sh
python3 -I verify_patterns.py patterns-check.json
cmp patterns-check.json ../../tables/r23_patterns.json
python3 -I verify_triangle.py triangle-check.json
cmp triangle-check.json ../../tables/r23_triangle.json
~~~

Each interval loses one required point if its right endpoint is removed. Colouring the sides and diagonals of a pentagon differently checks that the parity saving cannot be applied unconditionally. The sieve estimate for the prime-free interval is proved in the text.

For the second calculation at distance 42, run

~~~sh
python3 -I verify_radial.py . radial-check.json
cmp radial-check.json ../../tables/r23_radial.json
~~~

The script reads the knots from fifth.json and sym42.json. It compares the final floors to those files only after calculating both cutoffs on each mesh. The intervals in low12 and high12 enclose the unrounded cell bounds in the order T, A, B, C. The upper endpoints do not bound the original integrals.

The first script reproduces the elementary version. The second uses the five [journal inputs](../../ref/papers/ramsey-journal-inputs-r23/SOURCE.txt) and the order-166 matrix argument in the text. Its table lists increasing second target sizes starting at two, with first target sizes from two to the second target. The control at 165 shows why the additional matrix proof matters.

## Manuscript

With the conference template directory containing deadmath-paper.cls on TEXINPUTS, run LuaLaTeX twice.

```sh
lualatex -interaction=nonstopmode -halt-on-error main.tex
lualatex -interaction=nonstopmode -halt-on-error main.tex
```
