from pathlib import Path
import runpy,sys,math

root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'pursuit'))
from review import cover
groups=[]
for folder,file in [('staged9','groups.py'),('sprint9','groups.py')]:
    ns=runpy.run_path(str(root/folder/file))
    for tag,p,n,start,blocks,k,cuts in ns['GROUPS']:
        for i in cuts:
            a,b=cover(p,n,i,root/folder)
            end=start+blocks*16384-1
            groups.append((tag+str(i),a,b,n,start,end))
for i in range(1,169):
    a,b=cover(409,15200,i,root/'lift9')
    groups.append(('p'+str(i),a,b,15200,1,7*16384))
for j,(name,a,b,n,l,u) in enumerate(groups):
    for tag,c,d,w,first,end in groups[:j]:
        if l*a+b>end*c+d+w-1 or u*a+b+n-1<first*c+d:continue
        g=math.gcd(a,c)
        assert (b-d)%g>=w and (d-b)%g>=n,(name,tag)
print('Verified',len(groups),'rows,',sum(u-l+1 for *_,l,u in groups),'disjoint windows')
