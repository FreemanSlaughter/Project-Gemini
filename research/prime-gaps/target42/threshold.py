"""Exact cutoff for beating Troisi's merit. This program does not test primality.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu.
"""
import argparse
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from audit import P,G,primorial


def cutoff(x):
    """Return (smallest strictly winning even gap, tying gap or None) at x>1."""
    if x <= 1:
        raise ValueError("x must exceed 1")
    # A tie for any integer gap requires x=P**k, because P is prime.
    t,k = x,0
    while t % P == 0:
        t //= P
        k += 1
    if t == 1:
        return G*k + 2,G*k
    with localcontext() as ctx:
        ctx.prec = 48
        while True:
            # Decimal.ln gives nearest, ties-to-even. Adjacent numbers
            # therefore enclose each exact log, irrespective of rounding mode.
            a,b = D(x).ln(),D(P).ln()
            ctx.rounding = ROUND_FLOOR
            lo = a.next_minus() * (G//2) / b.next_plus()
            ctx.rounding = ROUND_CEILING
            hi = a.next_plus() * (G//2) / b.next_minus()
            if int(lo) == int(hi):
                return 2*(int(lo)+1),None
            ctx.prec *= 2


def largest_multiplier(g,step,offset=0):
    """Largest positive m with gap g winning at x=m*step+offset, or 0."""
    if g <= 0 or g%2 or step < 2 or not 0 <= offset < step:
        raise ValueError("Use a positive even gap and a canonical residue")
    with localcontext() as ctx:
        # This estimate only seeds the search. The loop below certifies
        # the threshold, including an exact tie and either adjacent integer.
        ctx.prec = max(64,g//95+20)
        seed = (D(P).ln()*g/G).exp()
        m = max(0,int((seed-offset)/step))
    while m and cutoff(m*step+offset)[0] > g:
        m -= 1
    while cutoff((m+1)*step+offset)[0] <= g:
        m += 1
    return m


def ranges():
    print('step\tfirst_multiplier\tlast_multiplier\tln_first_start\tln_last_start\t'
          'first_even_target\tlast_even_target')
    for p,bits in ((97,154),(137,205)):
        step = primorial(p)
        end = ((1<<bits)-1)//step
        m = 1
        while m <= end:
            x = m*step
            g = cutoff(x)[0]
            n = min(end,largest_multiplier(g,step))
            if n < m:
                raise ArithmeticError("Nonmonotone threshold")
            y = min(((n+1)*step)-1,(1<<bits)-1)
            print(p,m,n,f'{D(x).ln():.12f}',f'{D(y).ln():.12f}',g,cutoff(y)[0],sep='\t')
            m = n+1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--start',type=int,help='decimal lower endpoint')
    modes.add_argument('--step',type=int,help='use this primorial as the step')
    modes.add_argument('--ranges',action='store_true',help='print bands for the 97# and 137# searches')
    parser.add_argument('--gap',type=int,help='positive even gap')
    parser.add_argument('--offset',type=int,default=0,help='nonnegative residue below the step')
    args = parser.parse_args()
    if args.ranges:
        ranges()
    elif args.start is not None:
        target,tie = cutoff(args.start)
        print('Minimum winning even gap',target)
        print('Tying gap',tie)
        if args.gap is not None:
            if args.gap<2 or args.gap%2:
                parser.error('Expected a positive even gap')
            print('Wins' if args.gap >= target else 'Ties' if args.gap == tie else 'Below')
    else:
        if args.step < 2 or args.gap is None:
            parser.error('Use --step N with N >= 2 and --gap G')
        print('Largest winning multiplier',largest_multiplier(args.gap,primorial(args.step),args.offset))


if __name__ == '__main__':
    main()
