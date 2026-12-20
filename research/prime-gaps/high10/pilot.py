"""Matched full searches with a second scoring-only pass."""
from design import HERE, FIRST, BLOCKS, WINDOWS, table, Path
import argparse,csv,subprocess,sys,math,itertools,random
def execute(exe,folder,r,mode,first=FIRST,blocks=BLOCKS):
    cuts=[int(r[k]) for k in ('max16','max32','max65','max196')]
    args=[exe.resolve(),*map(str,[15200,int(r['row']),first,blocks,cuts[0],56,mode,*cuts[1:]])]
    p=subprocess.run(args,cwd=folder,check=True,text=True,capture_output=True)
    v=p.stderr.splitlines()[-1].split()
    assert int(v[0])==blocks*16384
    return p.stdout,v
def search(exe,folder,save):
    data=table(folder/'rows.tsv')
    save.mkdir(exist_ok=True,parents=True)
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('row parent arm entered pass32 pass65 selected rejected tests skipped expected best_m gap left right merit cpu'.split())
    # Rotate the order with each parent while shuffling the parent list.
    parents=list(range(20))
    random.Random(449211).shuffle(parents)
    for i in parents:
        for j in list(itertools.permutations(range(3)))[i%6]:
            r=data[3*i+j]
            out,v=execute(exe,folder,r,'cascade')
            (save/f"{r['row']}.txt").write_text(out)
            dump,w=execute(exe,folder,r,'dump')
            assert [w[k] for k in (14,16,18)]==[v[k] for k in (14,16,18)]
            keep={int(q[0]):float(q[-1]) for q in map(str.split,dump.splitlines())}
            assert len(keep)==int(v[2])
            best=(0,0,0,0,0)
            for val,g,lo,hi,k,m,x,y in map(str.split,out.splitlines()):
                assert k==r['row'] and int(m) in keep and int(hi)-int(lo)==int(g)==int(y)-int(x)
                best=max(best,(float(val),int(m),int(g),int(x),int(y)))
            assert abs(best[0]-float(v[6]))<.000051
            write([r['row'],r['parent'],r['arm'],*v[14:19:2],v[2],v[10],v[4],v[12],
                   f'{math.fsum(keep.values())*1e-13:.12g}',*best[1:],f'{best[0]:.12f}',v[8][:-1]])
            sys.stdout.flush()
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('exe',type=Path)
    p.add_argument('--folder',type=Path,default=HERE)
    p.add_argument('--save',type=Path,default=HERE/'logs')
    a=p.parse_args()
    search(a.exe,a.folder,a.save)
