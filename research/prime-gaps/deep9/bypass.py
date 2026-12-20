"""Estimate a fifth sieve applied only to rows near the fourth-stage cutoff."""
import csv
from collections import defaultdict
from math import log
from profile5 import here,parse,run,stage

def sample(opt,indices,first):
    fixed=0.
    rows=defaultdict(lambda:[0,0.])
    for i in indices:
        t,raw=run(opt,i,first,16,262143,12,mode='dump')
        fixed+=16*16384*.49+2.4*int(t[14])+4.3*int(t[16])+12.4*int(t[18])
        d=stage(opt,i)[-1]
        assert len(raw.splitlines())==int(t[20])
        for _,c,v,s,b in map(str.split,raw.splitlines()):
            key=int(c)-d,(450*int(v)-225+d-1)//d
            cell=rows[key]
            cell[0]+=1
            cell[1]+=float(s)*1.e-13
    # A common folded histogram lets us sweep thresholds without rescanning inputs.
    hist={}
    for bound in range(425,456):
        entries=defaultdict(lambda:[0,0.,0,0.])
        for (x,z),(count,score) in rows.items():
            entry=entries[x]
            entry[0]+=count
            entry[1]+=score
            if z<=bound:
                entry[2]+=count
                entry[3]+=score
        hist[bound]=entries
    return fixed,hist

def evaluate(sample,mark,bypass,extra,bound):
    cost,hist=sample
    direct=marked=retained=0
    total=0.
    for x,(c,h,n,s) in hist[bound].items():
        if x<=bypass:
            direct+=c
            total+=h
        elif x<=extra:
            marked+=c
            retained+=n
            total+=s
    cost+=direct*126+marked*(1+mark)+retained*126*log(196607)/log(262143)
    return total*1.e6/cost,direct,marked,retained,total,cost*1.e-6

def main():
    opt=parse()
    with (here/'grid.tsv').open() as f:
        t=next(csv.DictReader(f,delimiter='\t'))
        assert t['depth']=='262143'
        mark=float(t['mark_us'])
    train=sample(opt,[1,3,4],11534337)
    test=sample(opt,range(13,19),4194305)
    _,policy=max((evaluate(train,mark,b,e,z)[0],(b,e,z))
                 for b in range(-24,1) for e in range(0,13) for z in range(425,456))
    print('set policy bypass extra z direct marked retained mass CPU_s rate relative')
    for name,s in [('train',train),('test',test)]:
        ref=evaluate(s,mark,0,0,440)[0]
        for tag,t in [('control',(0,0,440)),('all',(-999,1,440)),('selective',policy)]:
            rate,d,m,n,h,c=evaluate(s,mark,*t)
            print(name,tag,*t,d,m,n,f'{h:.12g}',f'{c:.8f}',f'{rate:.12g}',f'{rate/ref:.7f}')

if __name__=='__main__':main()
