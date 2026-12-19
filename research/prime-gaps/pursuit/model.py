"""Approximate gap counts at the actual cutoffs. No model output constitutes a proof."""
from bisect import bisect_left
from functools import lru_cache
from itertools import accumulate
import math
from review import HERE, cover, PRIMES, GROUPS, STEP, P, G

# The thresholds are strict. The two ratios here are adequate for the numerical
# quadrature, not for deciding on a hit. review.py does the latter independently.
PREVIOUS = 4266 / math.log(23551312167636006257383281558685260235803052522916282348313521)
TARGETS = (24., PREVIOUS, G / math.log(P))


def cdf(z):
    return math.erfc(-z/math.sqrt(2))/2


@lru_cache(maxsize=None)
def sieve_moments(wheel, span):
    limit = 7000 if wheel <= 139 else 16384
    primes = [q for q in PRIMES if wheel < q <= limit]
    survival = math.prod(1-1/q for q in primes)
    base = math.prod(1-2/q for q in primes)
    # If q divides the distance, the two offsets cannot be struck separately.
    joint = [base]*(2*span + 1)
    for q in primes:
        for d in range(q, len(joint), q):
            joint[d] *= (q-1)/(q-2)
    joint[0] = survival
    return survival, [v - survival**2 for v in joint]


def estimate(wheel, length, row, cut, start, windows, samples=40, folder=HERE):
    a,b = cover(wheel, length, row, folder)
    density = math.prod(q/(q-1) for q in PRIMES if q <= wheel)
    half = length//2
    radius = max(half, math.ceil(max(TARGETS)*math.log((start+windows)*a+b+length)))
    survival, cov = sieve_moments(wheel, radius)
    x = [i for i in range(-radius, radius+1) if math.gcd(a,b+half+i)==1]
    inside = x[bisect_left(x,-half):bisect_left(x,half)]
    # Covariance of each offset's survival indicator with total survivors.
    rho = [sum(cov[abs(i-j)] for j in inside) for i in x]
    prefix = list(accumulate(rho,initial=0.0))
    mid = bisect_left(x,0)
    sd = math.sqrt(prefix[bisect_left(x,half)] - prefix[bisect_left(x,-half)])
    z = (cut+0.5-len(inside)*survival)/sd
    hits = [0.0]*len(TARGETS)
    for j in range(samples):
        m = start - 0.5 + (j+0.5)*windows/samples
        ln = math.log(a*m+b+half)
        prob = density/ln
        tilt = -math.log1p(-prob/survival)
        for t,score in enumerate(TARGETS):
            gap = math.floor(score*ln)+1
            first = bisect_left(x,1-gap)
            # No prime to the left in the last gap-1 positions.
            weight = (1-prob)**(mid-first)
            shift = tilt*(prefix[mid]-prefix[first])/sd
            hits[t] += weight*cdf(z+shift)
            # Otherwise fix the nearest left prime, then exclude the interior.
            for i in range(first,mid):
                stop = bisect_left(x,x[i]+gap)
                shift = (tilt*(prefix[stop]-prefix[i+1])-rho[i]/survival)/sd
                hits[t] += prob*(1-prob)**(stop-i-1)*cdf(z+shift)
    return [cdf(z)*windows] + [v*windows/samples for v in hits]


def main():
    print('run\twidth\tmodeled_selected\tmodeled_gt_24\tmodeled_gt_30_18803\tmodeled_gt_42_54018')
    for group,wheel,n,start,blocks,cuts in GROUPS:
        for k,cut in cuts.items():
            data = estimate(wheel,n,k,cut,start,blocks*STEP)
            print(group+str(k),n,*(f'{d:.8g}' for d in data),sep='\t',flush=True)


if __name__ == '__main__':
    main()
