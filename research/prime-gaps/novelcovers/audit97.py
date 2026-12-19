from validate import A, Path, csv, project, sep, start
def getrows(name):
    return [project(map(int,l.split()[1:])) for l in Path(name).read_text().splitlines()]
old=getrows('prior.txt')[:26]
all137=sum((getrows(p) for p in sorted(Path('.').glob('*.3950.137'))),[])
mut=getrows('prior.txt')[42:58]
cat=[]
with open('../records/allgaps.sql') as f:
    for r in csv.reader((s[24:].strip()[:-2] for s in f if s.startswith('INSERT INTO gaps VALUES(')),quotechar="'"):
        if 39<=int(r[8])<=46:
            cat.append((int(r[0]),start(r[9])%A))
print('old',len(old),'new137',len(all137),'catalogue',len(cat))
for i,v in enumerate(mut):
    d0=min(sep(v,u) for u in old)
    d1=min(sep(v,u) for u in all137)
    d2=min(sep(v,u) for g,u in cat)
    d3=min(sep(v,u) for j,u in enumerate(mut) if i!=j)
    print(i+1,d0,d1,d2,d3)
