"""Force successive stage depths, suppressing all primality screens."""
import csv
from common import WINDOWS,execute,load_rows,options

def measure(a):
    first=25165825
    i=5
    c=load_rows(a.root)[i][0]+28
    options=[[0,-1,-1,-1],[c,-1,-1,-1],[c,999,-1,-1],[c,999,999,-1]]
    with (a.out/'timings.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('engine pass depth row first windows bound entered pass32 pass65 cpu_s'.split())
        for j,order in enumerate((range(4),reversed(range(4))),1):
            for k in order:
                out,log=execute(a.root,a.compact,i,first,'cascade',options[k])
                assert not out and int(log[2])==0
                w(['compact',j,k,i,first,WINDOWS,options[k][0],*log[14:19:2],log[8][:-1]])
                f.flush()
            if j==1:
                out,log=execute(a.root,a.normal,i,first,'cascade',options[3])
                assert not out and int(log[2])==0
                w(['normal',j,3,i,first,WINDOWS,c,*log[14:19:2],log[8][:-1]])
                f.flush()

if __name__=='__main__':measure(options())
