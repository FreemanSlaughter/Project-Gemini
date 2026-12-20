"""Time matched scans twice in opposite orders and check selection with a diagnostic pass."""
import argparse,csv,itertools,math,random,subprocess,sys
from pathlib import Path
from common import HERE,FIRST,LAST,BLOCKS,STEP,rows,covers,crt,cmd

def run(exe,src,r,mode='cascade',first=FIRST,blocks=BLOCKS):
    program=cmd(exe,r,first,blocks,mode)
    raw=subprocess.run(program,cwd=src,text=True,check=True,capture_output=True)
    fields=raw.stderr.splitlines()[-1].split()
    assert int(fields[0])==STEP*blocks
    return raw.stdout,fields

def scan(exe,src,out,repeat=False):
    start,blocks=(LAST+1,8) if repeat else (FIRST,BLOCKS)
    end=start+blocks*STEP-1
    data=rows(src,'rows.tsv')
    patterns=list(covers(src))
    assert len(data)==len(patterns)==60
    order=list(range(20))
    random.Random(293419).shuffle(order)
    permutations=list(itertools.permutations(range(2 if repeat else 3)))
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('row parent arm first_slot entered pass32 pass65 selected early tests skipped mass m gap left right merit time1 time2'.split())
    with out.open('w') as f:
        event=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        event('row m gap left right merit'.split())
        for i,parent in enumerate(order):
            ids=[3*parent+j for j in permutations[i%len(permutations)]]
            timings={idx:[] for idx in ids}
            fixed={}
            for seq in (ids,ids[::-1]):
                for idx in seq:
                    text,v=run(exe,src,data[idx],first=start,blocks=blocks)
                    val=(text,v[:8]+v[9:])
                    if idx in fixed:assert fixed[idx]==val
                    fixed[idx]=val
                    timings[idx].append(v[8].removesuffix('s'))
            for slot,idx in enumerate(ids,1):
                r=data[idx]
                text,v=fixed[idx]
                raw,dump=run(exe,src,r,'dump',start,blocks)
                counters=[int(v[j]) for j in (13,15,17,2)]
                assert counters==[int(dump[j]) for j in (14,16,18,2)][:3]+[len(raw.splitlines())]
                assert counters==sorted(counters,reverse=True)
                scores={}
                limits=[int(r[k]) for k in ('cap16','cap32','cap65','cap196')]
                for line in raw.splitlines():
                    m,a,b,c,d,s=line.split()
                    values=list(map(int,(a,b,c,d)))
                    assert values==sorted(values,reverse=True)
                    assert all(x<=y for x,y in zip(values,limits,strict=True))
                    scores[int(m)]=float(s)*1.e-13
                assert len(scores)==counters[3]
                _,drop,rs=patterns[idx]
                A,B=crt({q:a for q,a in rs.items() if q not in drop})
                hits=[]
                for line in text.splitlines():
                    merit,g,p,q,row,m,x,y=line.split()
                    row,m,x,y,g,p,q=map(int,(row,m,x,y,g,p,q))
                    assert row==idx+1 and start<=m<=end and m in scores
                    assert p==A*m+B+x and q==A*m+B+y and q-p==g
                    assert abs(float(merit)-g/math.log(p))<1.e-9
                    hits.append((float(merit),m,g,x,y))
                best=max(hits,default=(0.,0,0,0,0))
                assert abs(float(v[6])-best[0])<0.000051
                for hit in hits:
                    if hit==best or hit[0]>=24:
                        event([idx+1,*hit[1:],hit[0]])
                write([idx+1,parent+1,r['arm'],slot,*counters,v[9],v[4],v[11],
                       f'{math.fsum(scores.values()):.12g}',*best[1:],best[0],*timings[idx]])
                sys.stdout.flush()
                f.flush()

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('exe',type=Path)
    cli.add_argument('--input',type=Path,default=HERE)
    cli.add_argument('--hits',type=Path,required=True)
    cli.add_argument('--repeat',action='store_true')
    a=cli.parse_args()
    scan(a.exe.resolve(),a.input.resolve(),a.hits,a.repeat)
