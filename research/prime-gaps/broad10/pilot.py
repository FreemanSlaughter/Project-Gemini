"""Paired searches at two widths, with a separate conditional probability pass."""
from design import HERE,WHEELS,BLOCKS,WINDOWS,table,Path
import csv,sys,random,os,math,subprocess,argparse

def run(exe,r,mode='cascade',first=1,blocks=BLOCKS):
    limits=[r[k] for k in ('max16','max32','max65','max196')]
    cmd=[exe.resolve(),r['width'],r['row'],str(first),str(blocks),limits[0],'56',mode,*limits[1:]]
    a=subprocess.run(cmd,env=dict(os.environ,GAP_WHEEL=r['wheel']),check=True,cwd=HERE,text=True,capture_output=True)
    words=a.stderr.splitlines()[-1].split()
    assert int(words[0])==blocks*16384
    return a.stdout,words

def compare(build,r,first):
    vec,t=run(build/'scan',r,first=first,blocks=1)
    gmp,u=run(build/'gmp',r,first=first,blocks=1)
    assert vec==gmp and t[:8]+t[9:]==u[:8]+u[9:]
    return vec,t

def pilot(build,outdir):
    sets=list(zip(*[iter(table(HERE/'rows.tsv'))]*2,strict=True))
    random.Random(509197).shuffle(sets)
    outdir.mkdir(parents=True,exist_ok=True)
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('wheel row mode order width entered pass32 pass65 selected rejected screens skipped expected m merit gap x y seconds'.split())
    for pair in sets:
        w=int(pair[0]['wheel'])
        i=int(pair[0]['row'])
        seq=pair if i%2 else pair[::-1]
        for j,r in enumerate(seq,1):
            if i==1:compare(build,r,1)
            result,fields=run(build/'scan',r)
            (outdir/f"{w}-{i}-{r['mode']}.txt").write_text(result)
            raw,log=run(build/'scan',r,'dump')
            limits=tuple(int(r[k]) for k in ('max16','max32','max65','max196'))
            sizes=[0]*4
            kept={}
            for s in raw.splitlines():
                m,*data,score=s.split()
                for q,(c,limit) in enumerate(zip(data,limits,strict=True)):
                    if int(c)>limit:break
                    sizes[q]+=1
                else:kept[int(m)]=float(score)*1e-13
            assert sizes==list(map(int,fields[14:19:2]+[fields[2]]))
            assert sizes[0]==int(log[14])
            best=(0,0,0,0,0)
            for v,g,lo,hi,k,m,x,y in map(str.split,result.splitlines()):
                assert int(m) in kept and int(k)==i and int(hi)-int(lo)==int(g)==int(y)-int(x)
                best=max(best,(float(v),int(m),int(g),int(x),int(y)))
            assert abs(best[0]-float(fields[6]))<.000051
            write([w,i,r['mode'],j,r['width'],*sizes,fields[10],fields[4],fields[12],
                   f'{math.fsum(kept.values()):.12g}',best[1],f'{best[0]:.12f}',*best[2:],fields[8][:-1]])
            sys.stdout.flush()
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--build',type=Path,default=HERE/'build')
    a.add_argument('--logs',type=Path,default=HERE/'build/logs')
    o=a.parse_args()
    pilot(o.build,o.logs)
