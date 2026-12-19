"""Rank 379# rows by worst relative efficiency over three cost and three count scenarios."""
from collections import Counter
from pathlib import Path
from math import gcd,prod
import re,csv,sys
root=Path(sys.argv[1]).resolve()
next8=Path(sys.argv[2]).resolve() if len(sys.argv)>2 and sys.argv[2]!='--choose' else root/'next8'
sys.path.insert(0,str(root/'larger7'))
from rows import primes,start,distance
ps=primes(379)
A=prod(ps)
widths=range(13600,15201,400)
max_m=110100480
costs=(6.5,8.5,10.5)

def excludes():
    cat=[]
    with (root/'records/allgaps.sql').open() as f:
        for line in f:
            if not line.startswith('INSERT INTO gaps VALUES('):continue
            row=next(csv.reader([line[24:].strip()[:-2]],quotechar="'"))
            if not 154<=int(row[8])<=162:continue
            m=re.fullmatch(r'(\d+)\*(\d+)#/(\d+)-(\d+)',row[9].replace(' ',''))
            assert m,row
            q,r=divmod(int(m[1])*prod(primes(int(m[2]))),int(m[3]))
            assert r==0
            cat.append(q-int(m[4]))
    yield 'catalogue',A,cat
    for p,paths in [(359,[root/'bigger5/cover/custom.15200.359',*(root/'expansion/cover').glob('custom.*.359')]),
                    (367,[root/'larger7/cover/custom.13800.367',next8/'cover/custom.13800.367'])]:
        old=set()
        for path in paths:
            for row in path.read_text().splitlines():
                old.add(start(map(int,row.split()[1:]),primes(p)))
        yield str(p)+'#',prod(primes(p)),old
excluded=list(excludes())

def rates(line):
    c,prob,screens=map(float,(line[2],line[9],line[10]))
    return [prob*1e6/(.555*c/1098+u*screens) for u in costs]

def choose():
    raw=Path('build/raw.txt').read_text().splitlines()
    assert len(raw)==600
    counts=Counter()
    rows={}
    for i,text in enumerate(raw,1):
        x,_,_,_,c,*r=text.split()
        x=int(x)
        r=list(map(int,r))
        b=start(r,ps)
        changes=tuple(q for q,y in zip(ps,r,strict=True) if q>7 and (x-y)%q)
        assert 1<=len(changes)<=3
        counts[len(changes)]+=1
        if any(distance(b,z,a)<=10**6+800 for _,a,prior in excluded for z in prior):continue
        rows[i]=(b,changes,x,r)
    table={}
    for w in widths:
        for text in Path(f'build/scores.{w}').read_text().splitlines()[1:]:
            rec=text.split()
            i=int(rec[0])
            if i not in rows:continue
            assert int(rec[1])==w
            table[i,w,int(rec[6])]=rec
    scores={key:rates(line) for key,line in table.items()}
    oracle=[max(val[j] for val in scores.values()) for j in range(len(costs))]
    print('width','mode','mean_min_relative','mean_mid_rate','mean_low_rate','mean_high_rate','rows',sep='\t')
    choices=[]
    for w in widths:
        metrics=[]
        for (i,n,cut),r in scores.items():
            if n!=w or (i,n,cut-1) not in scores or (i,n,cut+1) not in scores:continue
            worst=min(v/t for c in range(cut-1,cut+2)
                      for v,t in zip(scores[i,n,c],oracle))
            metrics.append((worst,r[1],i,cut))
        for name,sortkey in [('nominal',lambda x:x[1]),('robust',lambda x:x[0])]:
            selected=[]
            for entry in sorted(metrics,key=sortkey,reverse=True):
                worst,mid,i,cut=entry
                b,changed,*_=rows[i]
                if any(rows[j][1]==changed or distance(b,rows[j][0],A)<=10**6
                       for _,_,j,_ in selected):continue
                selected.append(entry)
                if len(selected)==8:break
            assert len(selected)==8
            minrel=sum(s[0] for s in selected)/len(selected)
            mean=[sum(scores[i,w,c][j] for _,_,i,c in selected)/len(selected) for j in [1,0,2]]
            print(w,name,f'{minrel:.9f}',*(f'{x:.10g}' for x in mean),
                  ','.join(str(x[2]) for x in selected),sep='\t')
            if name=='robust':choices.append((minrel,w,selected))
    _,w,chosen=max(choices)
    with Path('changes.tsv').open('w') as out:
        print('changes','initial','eligible','best_mid_rate','source','cutoff',sep='\t',file=out)
        for n,total in sorted(counts.items()):
            eligible={i for i,(_,changes,_,_) in rows.items() if len(changes)==n}
            best,i,c=max((rate[1],i,c) for (i,width,c),rate in scores.items() if width==w and i in eligible)
            print(n,total,len(eligible),f'{best:.10g}',i,c,sep='\t',file=out)
    with Path('rows.tsv').open('w') as out,Path(f'cover/custom.{w}.379').open('w') as cover:
        print('row','source','origin','changes','offsets','cutoff','fraction','kept','predicted','rate','min_relative','nominal_cut',sep='\t',file=out)
        for idx,(worst,mid,i,cut) in enumerate(chosen,1):
            _,changes,x,r=rows[i]
            rec=table[i,w,cut]
            nominal=max((c for j,n,c in scores if j==i and n==w
                         and (i,w,c-1) in scores and (i,w,c+1) in scores),
                        key=lambda c:scores[i,w,c][1])
            shift=(w-14400)//2
            print(rec[2],*((a+shift)%p for p,a in zip(ps,r)),file=cover)
            print(idx,i,x+shift,'+'.join(map(str,changes)),rec[2],cut,*rec[7:10],
                  f'{mid:.10g}',f'{worst:.9f}',nominal,sep='\t',file=out)

def audit():
    [cover]=Path('cover').glob('custom.*.379')
    w=int(cover.name.split('.')[1])
    new=[]
    rows=Path('rows.tsv').read_text().splitlines()[1:]
    for line,info in zip(cover.read_text().splitlines(),rows,strict=True):
        c,*r=map(int,line.split())
        b=start(r,ps)
        assert all(0<=a<p and (a+b)%p==0 for a,p in zip(r,ps,strict=True))
        assert c==sum(gcd(b+i,A)==1 for i in range(w))
        fields=info.split()
        assert c==int(fields[4]) and int(fields[0])==len(new)+1
        assert fields[3]=='+'.join(str(q) for q,y in zip(ps,r) if q>7 and (int(fields[2])-y)%q)
        new.append(b)
    assert len(new)==8 and 154==len(str(A)) and 162==len(str(A*(max_m+2)))
    bits=(A*(max_m+1)+max(new)+w).bit_length()
    assert bits<=569
    print('Rows',len(new),'width',w,'multipliers',1,max_m,'maximum scanner bits',bits)
    sys.path.insert(0,str(root/'target42'))
    from threshold import cutoff
    print('Thresholds near first and final windows',cutoff(A+min(new)-16384)[0],
          cutoff(A*max_m+max(new)+w)[0])
    for name,a,other in excluded+[('379#',A,new)]:
        d=min(distance(b,z,a) for i,b in enumerate(new) for j,z in enumerate(other)
              if new is not other or i!=j)
        assert d>10**6
        print('Minimum separation from',len(other),name,'starts',d)

if __name__=='__main__':
    if '--choose' in sys.argv:
        choose()
    else:
        audit()
