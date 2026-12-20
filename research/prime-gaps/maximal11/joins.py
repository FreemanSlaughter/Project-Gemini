"""Recheck each split with direct integer arithmetic, independently of vectorized screening."""
from search import jobs,BASE,UNIT,HERE
from verify import prev,follow,check_pair
import sys,csv
def joins():
    yield 'published',BASE
    for i,row in enumerate((HERE/'full.txt').read_text().splitlines()):
        if row.startswith('interval ') and i:
            yield 'sieve-'+str(i),int(row.split()[1])
    for name,lo,hi,k in jobs():
        yield name,lo
    yield 'end',BASE+40*UNIT
def audit():
    emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    emit('start split prime_at_or_before prime_at_or_after gap'.split())
    previous=BASE-1
    for name,x in joins():
        assert x>previous and x%2==0
        p,q=prev(x),follow(x)
        check_pair(p,q-p)
        assert p<x<q and q-p<=900
        emit([name,x,p,q,q-p])
        previous=x
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable Python assertions')
    audit()
