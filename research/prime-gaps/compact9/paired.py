"""Matched trials with and without count changes on six held-out rows."""
from fit import parse,here
import csv,itertools,math,sys

def tuned(base):
    shifts=list(map(int,(here/'fit.txt').read_text().splitlines()[-1].split()[:4]))
    return ('cascade',*(v+d for v,d in zip(base[1:],shifts,strict=True)))

def main():
    a=parse()
    from pilot import run,model,gates,select
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('row trial slot variant first second third last entered pass32 pass65 selected tests skipped stopped seconds merit gap m expected'.split())
    start=20971521
    rows=(a.root/'larger7/rows.txt').read_text().splitlines()[7:13]
    assert len(rows)==6
    for i,line in enumerate(rows,7):
        prev=gates(int(line.split()[4]))[2]
        shift=tuned(prev)
        info={'old':(prev,a.ref),'compact':(prev,a.exe),'retuned':(shift,a.exe)}
        # A dump forces the original engine through all stages on every entrant.
        cap=max(prev[1],shift[1])
        cmd=('dump',cap,0,0,0)
        raw,_=run(a,i,start,16,cmd,a.ref)
        new,_=run(a,i,start,16,cmd,a.exe)
        assert raw==new
        data=[(int(m),int(c),int(x),int(y),int(z),float(s)) for m,c,x,y,z,s in map(str.split,raw.splitlines())]
        order=list(itertools.permutations(info))[i-7]
        results={}
        for rep,seq in enumerate((order,order[::-1]),1):
            for j,label in enumerate(seq,1):
                gate,exe=info[label]
                out,v=run(a,i,start,16,gate,exe)
                k=tuple(gate)
                fixed=(out,v[:8]+v[9:])
                if k in results:assert results[k]==fixed
                results[k]=fixed
                keep,counts=select(data,gate)
                assert int(v[2])==len(keep) and list(map(int,v[14:19:2]))==counts
                assert {int(l.split()[5]) for l in out.splitlines()} <= {r[0] for r in keep}
                hit=max(((float(t[0]),int(t[1]),int(t[5])) for t in map(str.split,out.splitlines())),default=(0,0,0))
                write([i,rep,j,label,*gate[1:],*counts,v[2],v[4],v[12],v[10],v[8][:-1],*hit,
                       f'{math.fsum(r[5] for r in keep)*1e-13:.12g}'])
                sys.stdout.flush()
if __name__=='__main__':main()
