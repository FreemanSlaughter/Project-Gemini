"""Verify the strongest matched gaps. Optionally regenerate certificates and check GMP blocks."""
import argparse,csv,os,sys,subprocess
from decimal import Decimal as D
from pathlib import Path
from paired import here,scan,first,blocks,limits
from direct import A,B,direct

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--exe',type=Path,default=here/'build/border')
    p.add_argument('--ref',type=Path,default=here/'build/ref')
    p.add_argument('--blocks',action='store_true')
    p.add_argument('--generate',action='store_true')
    a=p.parse_args()
    proof=a.root/'verify'
    sys.path.insert(0,str(a.root/'pursuit'))
    from review import catalogue,expand,cutoff
    cat=catalogue()
    w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    w('gate row m left right gap merit listed target depth16 depth32 depth65 depth196 score_x1e13'.split())
    with (here/'summary.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    done=set()
    for r in rows:
        i,m,g=[int(r[k]) for k in ('row','m','gap')]
        assert first<=m<first+blocks*16384
        gate=r['gate']
        stem=here/f'b{i}-{m}'
        interior,cert=stem.with_suffix('.tsv'),stem.with_suffix('.json')
        if a.generate and stem not in done:
            out,_=scan(a.exe,i,gate)
            rec,=[x for x in map(str.split,out.splitlines()) if int(x[5])==m and int(x[1])==g]
            subprocess.run([os.environ.get('GAPCHECK',proof/'gapcheck'),rec[2],str(g),interior],check=True,stdout=subprocess.DEVNULL)
            subprocess.run([sys.executable,proof/'certify.py',rec[2],str(g),cert],check=True,stdout=subprocess.DEVNULL)
        if stem not in done:
            subprocess.run([sys.executable,proof/'replay.py',interior,cert],check=True,stdout=subprocess.DEVNULL)
            done.add(stem)
        with interior.open() as f:
            kind,lo,length=f.readline().split()
        assert kind=='gap-v1' and int(length)==g
        x=int(lo)-B[i]-m*A
        assert x<7600<=x+g
        merit=D(g)/D(lo).ln()
        assert abs(merit-D(r['best_merit']))<D('1e-9')
        counts,s=direct(i,m)
        assert all(v<=c for v,c in zip(counts[:3],limits[i][:3],strict=True))
        d=limits[i][-1]
        assert counts[3]<=d if gate=='cascade' else counts[3]<=d-5 or (counts[3]<=d+5 and s>=3.15)
        if a.blocks:
            start=first+16384*((m-first)//16384)
            out,v=scan(a.exe,i,gate,start,1)
            slow,z=scan(a.ref,i,gate,start,1)
            assert out==slow and v[:8]+v[9:]==z[:8]+z[9:]
            assert any(int(t[5])==m and t[2]==lo and int(t[3])==int(lo)+g for t in map(str.split,out.splitlines()))
        listed=D(g)/D(expand(cat[g])).ln()
        w([gate,i,m,x,x+g,g,f'{merit:.12f}',f'{listed:.12f}',cutoff(int(lo))[0],*counts,f'{s:.10g}'])
if __name__=='__main__':main()
