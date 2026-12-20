"""Hold the first three stages fixed, then test a probability gate near the last cutoff."""
from pathlib import Path
import csv,math,subprocess,sys
here=Path(__file__).resolve().parent
first=37748737
blocks=12
indices=range(1,33,2)
with (here/'rows.tsv').open() as f:
    limits={int(r['row']):tuple(int(r['limit'+str(d)]) for d in (16,32,65,196)) for r in csv.DictReader(f,delimiter='\t')}

def scan(exe,i,mode,start=first,count=blocks):
    a,b,c,d=limits[i]
    cmd=[exe.resolve(),*map(str,[15200,i,start,count,a,56,mode,b,c,d])]
    run=subprocess.run(cmd,cwd=here,capture_output=True,text=True,check=True)
    log=run.stderr.splitlines()[-1].split()[:19]
    assert int(log[0])==16384*count
    return run.stdout,log

def trial(exe):
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('row trial order gate entered pass32 pass65 scored selected added dropped screens skips early expected seconds merit gap m'.split())
    for i in indices:
        _,b,c,d=limits[i]
        raw,log=scan(exe,i,'dump')
        data=[(int(m),int(x),int(y),int(z),float(w)) for m,_,x,y,z,w in map(str.split,raw.splitlines())]
        assert len(data)==int(log[14])
        stage2=[r for r in data if r[1]<=b]
        stage3=[r for r in stage2 if r[2]<=c]
        pooled={r[0] for r in stage3 if r[3]<=d}
        band=sum(d-5<r[3]<=d+5 for r in stage3)
        order=('cascade','border') if i%4==1 else ('border','cascade')
        same={}
        for rep,arr in enumerate((order,order[::-1]),1):
            for slot,mode in enumerate(arr,1):
                out,v=scan(exe,i,mode)
                check=(out,v[:8]+v[9:])
                assert same.setdefault(mode,check)==check
                kept=[r for r in stage3 if r[3]<=d-5 or (r[3]<=d+5 and r[4]>=3.15)] if mode=='border' else [r for r in stage3 if r[3]<=d]
                expected=math.fsum(r[4] for r in kept)*1.e-13
                ms={r[0] for r in kept}
                assert [len(data),len(stage2),len(stage3),len(ms)]==list(map(int,[v[14],v[16],v[18],v[2]]))
                hits=[(float(t[0]),int(t[1]),int(t[5])) for t in map(str.split,out.splitlines())]
                assert all(m in ms for _,_,m in hits)
                best=max(hits,default=(0,0,0))
                write([i,rep,slot,mode,len(data),len(stage2),len(stage3),band if mode=='border' else 0,len(ms),len(ms-pooled),len(pooled-ms),v[4],v[12],v[10],f'{expected:.12g}',v[8][:-1],*best])
                sys.stdout.flush()
if __name__=='__main__':trial(Path(sys.argv[1]) if len(sys.argv)>1 else here/'build/border')
