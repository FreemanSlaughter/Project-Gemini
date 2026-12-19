"""Boundary and strict-inequality tests for threshold.py."""
from audit import G, P, primorial, require
from threshold import cutoff, largest_multiplier


def main():
    for k in (1,2,3):
        tie = P**k
        require(cutoff(tie) == (G*k+2,G*k),'missed equal merit')
        require(cutoff(tie-1)==(G*k,None),'lower neighbor')
        require(cutoff(tie+1)==(G*k+2,None),'upper neighbor')
    require(largest_multiplier(G,2,1) == (P-3)//2,'strict threshold at P')
    require(largest_multiplier(G,2) == (P-1)//2,'even start just below P')
    for x in [3,23,101412319996363309069,10**32]:
        target,tie = cutoff(x)
        require(tie is None and P**(target-2) < x**G < P**target,
                'threshold disagrees with exact powers')
    step = primorial(137)
    for g,m in [(5900,23753096),(6000,249243775),(6044,701168050)]:
        require(largest_multiplier(g,step) == m,'unexpected multiplier')
        require(cutoff(m*step)[0]==g and cutoff((m+1)*step)[0]==g+2,
                'adjacent multipliers do not straddle the boundary')
    print('All strict-cutoff tests passed.')


if __name__ == '__main__':
    main()
