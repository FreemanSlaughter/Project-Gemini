"""Export exact incumbent comparisons at 32 multiplier strata."""
import math
import sys
from pathlib import Path

root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'aim'))
from audit_runs import prior_starts, PRIMES, expand
fields=prior_starts()
starts={g:expand(fields[g]) for g in range(2,5101,2)}
for bound in [97,137]:
    base=math.prod(p for p in PRIMES if p<=bound)
    with Path(f'targets.{bound}').open('w') as f:
        for g,p in starts.items():
            # Require the entire nominal offset range to lie below p.
            count=sum(base*(1000000+(2*j+1)*8000000+1)+5200<p for j in range(32))
            if count:
                print(g,count,file=f)
