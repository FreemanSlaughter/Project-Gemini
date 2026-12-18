"""Independent distance-42 calculation. Two meshes. No other verifier imports."""
from fractions import Fraction as F
from math import factorial, comb, isqrt
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path
import json,sys
K=11
UNIT=1<<80
SCALE=factorial(32)**2
@cache
def delete(p):
    return [(a,p[:j]+p[j+1:]) for j,a in enumerate(p) if j==0 or a!=p[j-1]]

@cache
def angular(p,q):
    # Sum the product of (p_i+q_i)!/(p_i!q_i!) over distinct assignments.
    if not p:return 1
    return sum(comb(i+j,i)*angular(u,v) for i,u in delete(p) for j,v in delete(q))

def projected(basis,knots):
    polys={}
    for l,(a,p) in enumerate(basis):
        for c,q in delete(p):
            key=(a+c+1,q)
            if key not in polys:polys[key]=[0]*len(knots)
            for j,row in enumerate(knots):polys[key][j]+=row[l]
    return list(polys),list(polys.values())

def kernel(basis,cols,prime):
    # For a,b slack powers and n-1 radial exponent:
    # ordinary overlap integrates r^(n-1) (1-sr)^a (1-r)^b over [0,1].
    # prime term integrates r^(n-1) (1-r)^(a+b) over [0,Y/R].
    size=len(cols[0])
    degree=32 if prime else 10
    output=[[[0]*(degree+1) for j in range(size)] for i in range(size)]
    for (a,p),col in zip(basis,cols):
        tmp=[[0]*size for t in range(degree+1)]
        for (b,q),vec in zip(basis,cols):
            n=len(p)+sum(p)+sum(q)
            c,rem=divmod(angular(p,q)*SCALE,factorial(a)*factorial(b)*factorial(n-1))
            assert rem==0
            if prime:
                for l in range(a+b+1):
                    v,rem=divmod((-1)**l*comb(a+b,l)*K*c,n+l)
                    assert rem==0
                    line=tmp[n+l]
                    for j,x in enumerate(vec):line[j]+=v*x
            else:
                for l in range(a+1):
                    v,rem=divmod((-1)**l*comb(a,l)*c*factorial(b)*factorial(n+l-1),factorial(n+l+b))
                    assert rem==0
                    line=tmp[sum(p)+l]
                    for j,x in enumerate(vec):line[j]+=v*x
        for i,x in enumerate(col):
            if not x:continue
            for j in (range(max(0,i-1),min(i+2,size)) if prime else range(size)):
                line=output[i][j]
                for l,coeff in enumerate(tmp):line[l]+=x*coeff[j]
    return output

def evaluate(poly,u,w):
    r=0
    for j,c in enumerate(poly):r=r*w+c*(u**j)
    return r

def geometry(knots,h,extra,n):
    # All partitions with parts >= 2, padded to eleven coordinates.
    basis=[]
    for length in range(6):
        for e in combinations_with_replacement(range(2,11),length):
            for a in range(11-sum(e)):
                basis.append((a,tuple(reversed(e))+(0,)*(K-length)))
    basis.sort(key=lambda v:(sum(v[1])+v[0],sum(v[1]),v[1]))
    assert len(basis)==139 and all(len(row)==139 for row in knots)
    O=kernel(basis,list(zip(*knots)),False)
    P=kernel(*projected(basis,knots),True)
    step=n//(len(knots)-1)
    assert step*(len(knots)-1)==n
    # First interpolate only the small-radius argument.
    def lin(x,y,rem):return [step*v+rem*(w-v) for v,w in zip(x,y)]
    def both(M,i):
        a,b=divmod(i,step)
        return lin(lin(M[a][a],M[a+1][a],b),lin(M[a][a+1],M[a+1][a+1],b),b)
    V=sum(sum(both(O,i)) for i in range(n))
    assert V>0
    R=[h*2500-1-10000*max(i+1-extra,0) for i in range(n)]
    Y=[h*2500-1-10000*(extra+i+1) for i in range(n)]
    T=0
    table=[[0]*(n+1) for i in range(n+1)]
    for i,(u,y) in enumerate(zip(R,Y)):
        assert 0<y<u
        T+=UNIT*evaluate(both(P,i),y,u)//(V*10000*h*u**31)
        a,b=divmod(i,step)
        right=[lin(row[a],row[a+1],b) for row in O]
        for j,w in enumerate(R[:i+1]):
            c,e=divmod(j,step)
            val=evaluate(lin(right[c],right[c+1],e),u,w)
            assert val>0
            # Positive product times sqrt(u/w), whose absolute error is <2^-160.
            root=isqrt((u<<320)//w)
            top=val*u**5
            bot=V*w**15
            assert top<=bot
            table[i+1][j+1]=table[j+1][i+1]=(top*root)//(bot*UNIT)
    # Each Gram entry has absolute error <2/UNIT. Integrate rows then columns.
    for line in table:
        for i in range(1,n+1):line[i]+=line[i-1]
    for i in range(n):
        table[i+1]=[x+y for x,y in zip(table[i],table[i+1])]
    assert all(sum(row)>=0 for row in table)
    return T,table

def triples(limit):
    # t=(v-3)/(v-2). Integrand -log(1-t)*(1/(1-t)-1/(2-t)).
    # Coefficient of t^l is at most l. Integrated tail <=limit^202/(1-limit).
    total=F(1)
    c=H=F(0)
    for l in range(1,201):
        H+=F(1,l)
        c=(c+F(1,l))/2
        total+=(H-c)*limit**(l+1)/(l+1)
    return total,total+limit**202/(1-limit)

def lowerlog(x):
    # -log(1-z) for z=1-1/x, truncated at degree 320.
    z=1-1/x
    assert 0<=z<=F(5,6)
    u,w=z.numerator,z.denominator
    return sum(UNIT*u**l//(l*w**l) for l in range(1,321))

def cells(T,S,h,bins):
    n=len(S)-1
    a0,a1=triples(F(h-3*n,h-2*n))
    A=a0*S[n][n]//h
    Ah=1+a1*(S[n][n]+2*n*n)//h
    assert 320+6*UNIT*F(5,6)**321/321<321
    # X_i=S_i+S_(i+1), Y_l=S_l+4S_(l+1)+S_(l+2), extending S constantly.
    for row in S:row.extend([row[-1]]*(n+2))
    S.extend([S[-1]]*(n+2))
    YY=[]
    for l in range(2*n):
        def Y(j):return S[l][j]+4*S[l+1][j]+S[l+2][j]
        YY.append(Y(l)+4*Y(l+1)+Y(l+2))
    XX=[S[i][i]+2*S[i][i+1]+S[i+1][i+1] for i in range(n)]
    def mixed(i,l):
        x,y=S[i],S[i+1]
        return x[l]+y[l]+4*(x[l+1]+y[l+1])+x[l+2]+y[l+2]
    B=C=Bh=Ch=0
    results={}
    for i in reversed(range(min(bins),n)):
        x=2*i+1
        log=lowerlog(F(h-n-1-i,n))
        B+=XX[i]*log//(UNIT*x*(2*h-x))
        Bh+=1+(XX[i]+8*n*n)*(log+321)//(UNIT*x*(2*h-x))
        for j in range(i,n):
            y=2*j+1;l=i+j
            pair=S[i][j]+S[i+1][j]+S[i][j+1]+S[i+1][j+1]
            v=9*(XX[i]+XX[j]+2*pair)+YY[l]-6*(mixed(i,l)+mixed(j,l))
            C+=(1 if i==j else 2)*(max(0,v-648*n*n)//(18*x*y*(h-l-1)))
            Ch+=(1 if i==j else 2)*(1+(v+648*n*n)//(18*x*y*(h-l-1)))
        if i in bins:
            parts=[T,A,B,C]
            high=[T+n,Ah,Bh,Ch]
            assert all(0<=l<=u for l,u in zip(parts,high))
            low12=[p*10**12//UNIT for p in parts]
            high12=[-(-p*10**12//UNIT) for p in high]
            assert all(y==x+1 for x,y in zip(low12,high12))
            scores=[v//100000 for v in low12]
            margin=sum(scores)-10**7
            print(h,i,low12,margin,flush=True)
            def rat(num,den):
                t=F(num,den)
                return dict(num=str(t.numerator),den=str(t.denominator))
            results[i]=dict(start=i,rough=rat(i,h),low12=low12,high12=high12,
                lower7=scores,margin=rat(margin,10**7))
    return results

def run(directory):
    rows=[]
    for file,h,n,e,bins in [('fifth.json',4600,920,110,[50,55]),('sym42.json',5600,800,128,[40,50])]:
        src=json.loads((directory/file).read_text())
        row=src['rows'][0] if 'rows' in src else src
        assert (row['k'],row['degree'],row['mesh'])==(11,10,h)
        assert row.get('extension',row.get('extension_bins'))==e
        assert h//row['rough_den']==bins[0]
        assert row.get('red_bin',row.get('red_lower_bin'))==bins[1]
        T,S=geometry([list(map(int,line)) for line in row['knots']],h,e,n)
        results=cells(T,S,h,bins)
        for label,start in zip(['green','red'],bins):
            r=results[start]
            for name,value in zip('TABC',r['lower7']):
                target=row['rationals'][label+'_'+name]
                assert F(value,10**7)==F(int(target['num']),int(target['den']))
            assert (int(r['margin']['num'])>0 if label=='green' else int(r['margin']['num'])<0)
            rows.append(dict(source=file,mesh=h,label=label,**r))
    return dict(tier='Exact rational',framework='D=42 radial integration and symmetric angular assignment recursion',
        note='Intervals [low12,high12] in units of 1e-12 enclose the unrounded cell bounds T,A,B,C. Each lower7 is a floor in units of 1e-7.',rows=rows)
if __name__=='__main__':
    assert __debug__
    data=run(Path(sys.argv[1]) if len(sys.argv)>1 else Path('.'))
    if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(data,indent=2)+'\n')
