# Reviewing the 100-factor estimate

The [three-page guide](reports/CancellationGuide.pdf) gives the definitions and a short proof sketch. Page references below are to the [75-page report](reports/CancellationReport.pdf). The article PDFs have their own page numbers.

## How to follow the proof

1. **Expansion and normalization.** Read the [absolute expansion](reports/inputs/absolute.pdf) and [many-factor sieve](reports/inputs/fifthswitch.pdf) for the earlier reductions. The current proof uses the limiting factor densities and a model density of 8/5.
2. **Signed sum.** On pages 14–27, fix the small prime factors of the successor $p+2$ and sum over all complementary factor counts. The [variable-level argument](research/08-cancellation/eighthlevels.tex) uses 425 levels from 88/64 through 512/64. Check the application of [Maynard, Corollary 1.2](https://arxiv.org/abs/2006.06572v2) and the treatment of lists that fail at some levels.
3. **Corrections.** On pages 4–13 the proof recovers the exact cutoff at 100. A factor $q$ is small if $\log q/\log(p+2)<1/40000$. The signed sum includes every configuration with at least 86 small factors. The proof subtracts configurations through 100 that were included, and adds omitted configurations above 100 with fewer than 86 small factors. Check both count inequalities and the changes of variables in the Fourier estimate.
4. **First omitted count.** Pages 28–47 use rank comparisons, weighted unions and energy bounds for the 102-factor term. See the [previous rank argument](reports/inputs/seventhmain.pdf) and [position estimate](reports/inputs/sixthoptimal.pdf) for the earlier inputs.
5. **Independent comparisons.** Pages 48–56 give a separate estimate for all even cutoffs. Pages 57–75 study absolute and signed decay. The proposed lower bound for the absolute simplex integral does not give a lower bound for the actual error for primes. The stronger decay estimates for regular densities would require additional regularity of the prime densities to apply here.

## Error budget

| Contribution | Rounded upper bound |
| --- | ---: |
| Signed sum over all counts with at least 86 small prime factors | 0.000057640 |
| Correction through 100 factors | 0.000584547 |
| 102 factors, fewer than 86 small | 0.000952325 |
| At least 104 factors, fewer than 86 small | 0.001001364 |
| Model and minimum-coordinate terms | $10^{-14}$ |
| **Claimed strict bound** | **0.00259588** |

The last figure rounds up. The [final checker](research/08-cancellation/eighthmain_check.py) verifies each subtotal and the combined bound using rational numbers. These checks leave the analytic steps, including the sieve arguments and limiting operations, for mathematical review.

## Running the checks

Run these commands from the root of a checkout. Keep assertions enabled in both Python and C++. Python 3.10 or newer is recommended. The quick command needs only the Python standard library.

| Command | What it does |
| --- | --- |
| `python3 reproduce.py quick` | Sums the published tables and checks the final numerical inequalities. |
| `python3 reproduce.py pdf` | Rebuilds volume 8 and its ZIP without rerunning the numerical programs. |
| `python3 reproduce.py full` | Regenerates the count and support tables, checks the constants and builds volume 8. |
| `python3 reproduce.py pdf --volume 7` | Rebuilds a selected earlier report. Any number from 1 through 8 works. |
| `python3 reproduce.py full --volume all` | Rebuilds every volume in order with its original checks. |

The PDF builds need PyMuPDF (installed with `python3 -m pip install -r requirements.txt`) and TeX Live with Latin Modern, `pdflatex`, `microtype`, `mathtools`, `booktabs`, `fancyhdr` and `hyperref`. Some earlier build scripts always run their arithmetic checks. Full runs also need `g++` with C++17, signed 128-bit integers and the signed integer overflow sanitizer. Allow several minutes for the larger computations.

Each volume keeps the sources and checkers used for that edition, including shared files. The [build wrapper](reproduce.py) assembles the older inputs expected by each script in a temporary directory, then copies the regenerated PDFs and ZIPs to `build/`. The original reports remain untouched. To keep single-volume builds independent, earlier PDFs included in a ZIP come from the committed reports. Timestamps and PDF metadata can change across builds.

### Inspecting individual steps

Run the following from [research/08-cancellation](research/08-cancellation/) to examine particular parts. The [volume notes](research/08-cancellation/NOTES8.md) list the rest of the checks.

```sh
python3 eighthlevels_check.py
python3 eighthmain_check.py --reuse
python3 eighthmain_check.py
```

The first command bounds the coefficient of the small-prime estimate. The second consumes the supplied raw tables. The third compiles [eighthcount.cpp](research/08-cancellation/eighthcount.cpp), runs it with denominator 40000 and flags 1 and 0, and compares the resulting integers against [eighthhigh.raw](research/08-cancellation/eighthhigh.raw) and [eighthlow.raw](research/08-cancellation/eighthlow.raw). The integers use units of $2^{-58}$. The rank and support computation has its own [table](research/08-cancellation/eighthrank2.txt), [output](research/08-cancellation/eighthunion.raw) and [checker](research/08-cancellation/eighthunion_check.py).

