"""Recover the exact common 401#/409# positions. This is excluded from production totals."""
import sys,os,csv,subprocess,argparse
from pathlib import Path
from decimal import Decimal as D
from groups import HERE,ROOT,rows,limits
sys.path.insert(0,str(ROOT/'pursuit'))
sys.path.insert(0,str(ROOT/'rank8'))
from review import cover,check_progress,catalogue,expand,cutoff
from check import primes,milestones

folder=HERE/'control'
def independent(origin):
    ok=bytearray([1])*15200
    result=[]
    for q in primes:
        j=-origin%q
        ok[j::q]=bytes(len(range(j,15200,q)))
        if q in milestones:result.append(sum(ok))
    return tuple(result)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate',action='store_true')
    parser.add_argument('--binary',type=Path,help='Optional beyond10 compact build for the decision comparison')
    opt=parser.parse_args()
    a,b=cover(401,15200,2,HERE)
    c,d=cover(409,15200,1,HERE)
    assert c==409*a and d==b+105*a
    def readrow(file,index,keys):
        with file.open() as f:
            r=list(csv.DictReader(f,delimiter='\t'))[index-1]
            assert int(r['row'])==index
            return tuple(int(r[k]) for k in keys)
    control=readrow(ROOT/'fresh401/rows.tsv',2,['limit16','limit32','limit65','limit196'])
    pilot=readrow(ROOT/'opt409/rows.tsv',1,['cut16','cut32','cut65','cut196'])
    extended=limits('c',1)
    last=(2891*16384-105)//409
    assert last==115809
    if opt.binary:
        # At the first depth both searches remove exactly the primes <= 16384.
        # The earlier cutoffs may differ even when the counted positions agree.
        cmd=[opt.binary.resolve(),'15200','1','1','8',str(max(control[0],pilot[0],extended[0])),
             '56','dump','0','0','0']
        proc=subprocess.run(cmd,env=dict(os.environ,GAP_WHEEL='409'),cwd=HERE,text=True,capture_output=True,check=True)
        count=[[0]*4 for _ in range(2)]
        probes=set()
        for line in proc.stdout.splitlines():
            m,*v=map(int,line.split()[:5])
            if m>last:continue
            which=int(m>7*16384)
            x=all(i<=cut for i,cut in zip(v,control,strict=True))
            y=all(i<=cut for i,cut in zip(v,extended if which else pilot,strict=True))
            if not x and not y:continue
            index=int(x)+2*int(y)
            count[which][index]+=1
            if (which,index) not in probes:
                assert c*m+d==a*(409*m+105)+b and independent(c*m+d)==tuple(v)
                probes.add((which,index))
        print('group windows only401 only409 both neither')
        for name,total,vals in zip(['pilot','continuation'],[114688,last-114688],count):
            print(name,total,*vals[1:],total-sum(vals))
        return
    log=(folder/'b2.log').read_text().splitlines()
    check_progress(log,2891,'b2')
    cat=catalogue()
    reported=[]
    for line in (folder/'b2.txt').read_text().splitlines():
        t,*data=line.split()
        g,lo,hi,row,m,x,y=map(int,data)
        assert row==2 and 1<=m<=47366144 and a*m+b+x==lo and a*m+b+y==hi
        assert hi-lo==g and x<7600<=y
        merit=D(g)/D(lo).ln()
        assert abs(merit-D(t))<D('1e-9')
        reported.append((merit,m,g,lo,hi,expand(cat[g])))
    assert abs(max(reported)[0]-D(log[-1].split()[6]))<D('.000051')
    print('multiplier gap merit listed required shared')
    for r in sorted(reported,reverse=True):
        merit,m,g,lo,hi,old=r
        if r!=max(reported) and merit<24 and lo>=old:continue
        assert all(i<=cut for i,cut in zip(independent(a*m+b),control,strict=True))
        w=folder/f'b2-{m}.tsv'
        z=w.with_suffix('.json')
        verify=ROOT/'verify'
        if opt.generate:
            if not w.exists():subprocess.run([os.environ.get('GAPCHECK',verify/'gapcheck'),str(lo),str(g),w],check=True,stdout=subprocess.DEVNULL)
            if not z.exists():subprocess.run([sys.executable,verify/'certify.py',str(lo),str(g),z],check=True,stdout=subprocess.DEVNULL)
        with w.open() as f:assert f.readline().split()==['gap-v1',str(lo),str(g)]
        subprocess.run([sys.executable,verify/'replay.py',w,z],check=True,stdout=subprocess.DEVNULL)
        print(m,g,f'{merit:.12f}',f'{D(g)/D(old).ln():.12f}',cutoff(lo)[0],int(m>105 and (m-105)%409==0))
if __name__=='__main__':main()
