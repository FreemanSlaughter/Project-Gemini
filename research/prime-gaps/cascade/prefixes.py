"""Replay alternative prefixes on the certified pairs, conditional on discovery."""
import csv
from groups import GROUPS
from scan import HERE
from audit_runs import cover, PRIMES


def main():
    designs={g+str(i):(p,n,i,k) for g,p,n,first,blocks,k,cuts in GROUPS for i in cuts}
    print('run','multiplier','gap','merit','actual_K','left_clear','right_clear',
          'first_event','passes_K13','passes_K19','passes_K32','passes_K48','passes_K56','passes_K64',sep='\t')
    with (HERE/'results.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            tag=row['run']
            p,n,i,k=designs[tag]
            a,b=cover(p,n,i,HERE)
            origin=a*int(row['multiplier'])+b
            alive=bytearray([1])*n
            for q in PRIMES:
                if p<=139 and q>7000:
                    break
                offset=(-origin)%q
                alive[offset::q]=bytes(len(range(offset,n,q)))
            if sum(alive)!=int(row['survivors']):
                raise ValueError('Unexpected survivor count')
            lo,hi=int(row['first_prime']),int(row['second_prime'])
            clear=[]
            exhausted=[]
            for side in (range(n//2-1,-1,-1),range(n//2,n)):
                survivors=[j for j in side if alive[j]]
                before=0
                for j in survivors:
                    x=origin+j
                    if x==lo or x==hi:
                        break
                    if not lo<x<hi:
                        raise ValueError('Missed an endpoint')
                    if before<64 and pow(2,x-1,x)==1:
                        raise ValueError('Base-2 pseudoprime inside prefix')
                    before+=1
                clear.append(before)
                exhausted.append(before==len(survivors))
            # The engine alternates sides, starting on the left. If the
            # first event is an empty side, it extends beyond the window.
            side=int(clear[1]<clear[0])
            fallback=exhausted[side]
            event='extend' if fallback else 'prime'
            if not fallback and min(clear)<k:
                raise ValueError('Production filter would reject this pair')
            print(tag,row['multiplier'],row['gap'],row['merit'],k,*clear,event,
                  *(int(fallback or min(clear)>=j) for j in [13,19,32,48,56,64]),sep='\t')


if __name__=='__main__':
    main()
