"""Enclose every winning threshold and check the reporting floor for this campaign."""
from decimal import Decimal as D
from groups import GROUPS
from scan import HERE
from audit_runs import prior_starts, expand, cover, cutoff, STEP


def main():
    # If g < LIMIT crosses a center C, its lower prime lies in [C-LIMIT, C].
    # Larger gaps already exceed every threshold below. Monotonicity in p
    # makes endpoint checks sufficient for the whole range.
    limit=20000
    f=prior_starts()
    starts=[(g,expand(f[g])) for g in range(2,limit,2)]
    def earliest(x):
        return next(g for g,p in starts if p>x)
    print('run','target_low','target_high','first_possible_length_low',
          'first_possible_length_high','report_floor_high','merit_floor',sep='\t')
    for name,p,n,start,blocks,k,cuts in GROUPS:
        for i in cuts:
            a,b=cover(p,n,i,HERE)
            low=a*start+b+n//2-limit
            high=a*(start+blocks*STEP-1)+b+n//2
            g0,g1=cutoff(low)[0],cutoff(high)[0]
            smallest,largest=earliest(low),earliest(high)
            upper=int(24*D(high).ln())+1
            if not upper<smallest<=largest<limit or g1>=limit:
                raise ValueError('Insufficient reporting margin')
            # Round down for a conservative lower bound at the shown precision.
            floor=D(int(D(10**6)*smallest/D(high).ln()))/10**6
            print(name+str(i),g0,g1,smallest,largest,upper,f'{floor:.6f}',sep='\t')


if __name__=='__main__':
    main()
