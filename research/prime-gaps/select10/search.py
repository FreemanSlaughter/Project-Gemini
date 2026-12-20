"""Run the frozen pilot ranking test and record internal counters."""
from plan import *
import subprocess,argparse
def limits(r):
    return [int(r[k]) for k in ('max16','max32','max65','max196')]
def run(exe,r,mode='cascade',start=START,blocks=BLOCKS):
    a,b,c,d=limits(r)
    cmd=[exe.resolve(),*map(str,(15200,r['row'],start,blocks,a,56,mode,b,c,d))]
    out=subprocess.run(cmd,cwd=TRAIN,env=dict(os.environ,GAP_WHEEL='409'),text=True,capture_output=True,check=True)
    fields=out.stderr.splitlines()[-1].split()
    assert int(fields[0])==blocks*16384
    return out.stdout,fields
def check(exe,reference,r,first):
    raw,u=run(exe,r,'cascade',first,1)
    ref,v=run(reference,r,'cascade',first,1)
    assert raw==ref and u[:8]+u[9:]==v[:8]+v[9:]
    return raw
def search(exe,reference,logs):
    logs.mkdir(exist_ok=True,parents=True)
    emit=write()
    emit('row entered pass32 pass65 selected early tests skipped mass merit gap multiplier seconds'.split())
    for j,r in enumerate(table(HERE/'plan.tsv')):
        if j%14==0:check(exe,reference,r,START)
        raw,counts=run(exe,r)
        (logs/(r['row']+'.txt')).write_text(raw)
        lines,report=run(reference,r,'dump')
        sizes=[0]*4
        scores={}
        cuts=limits(r)
        for t in lines.splitlines():
            m,*a,s=t.split()
            for k,(v,c) in enumerate(zip(a,cuts,strict=True)):
                if int(v)>c:break
                sizes[k]+=1
            else:scores[int(m)]=float(s)*1e-13
        assert sizes==list(map(int,counts[14:19:2]+[counts[2]]))
        assert sizes[0]==int(report[14]) and len(scores)==sizes[3]
        best=(0.,0,0)
        for v,g,lo,hi,i,m,x,y in map(str.split,raw.splitlines()):
            assert i==r['row'] and int(m) in scores and int(hi)-int(lo)==int(g)==int(y)-int(x)
            best=max(best,(float(v),int(g),int(m)))
        assert abs(float(counts[6])-best[0])<.000051
        emit([r['row'],*sizes,counts[10],counts[4],counts[12],f'{math.fsum(scores.values()):.12g}',*best,counts[8][:-1]])
        sys.stdout.flush()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('fused',type=Path)
    p.add_argument('reference',type=Path)
    p.add_argument('--logs',type=Path,default=HERE/'build/logs')
    a=p.parse_args()
    search(a.fused,a.reference,a.logs)
