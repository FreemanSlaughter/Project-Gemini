"""Rebuild the four-count grid and the ordinary sliding-score grid."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from pilot import parse,model

def optimize():
    a=parse()
    data=model(a,16,8507786,32,581)
    m,c,x,y,z,s=np.array(data).T
    assert len(data)==47382
    print('model coarse max32 max65 max196_or_rank retained mass CPU_s rate')
    low=np.array([569,526,488,441])
    high=np.array([581,544,506,456])
    shape=tuple(high-low+1)
    def cdf(k,weights=1):
        # Bin out-of-range counts at the next tick and ignore that last tick.
        histogram=np.zeros(tuple(n+1 for n in shape[:k]))
        axes=tuple(np.clip(v.astype(int)-lo,0,d) for v,lo,d in zip((c,x,y,z)[:k],low,shape))
        np.add.at(histogram,axes,weights)
        for i in range(k):histogram=histogram.cumsum(axis=i)
        return histogram[(slice(None,-1),)*k]
    selected=cdf(4)
    mass=cdf(4,s)
    total=255659+2.4*cdf(1)[:,None,None,None]+4.3*cdf(2)[:,:,None,None]+12.4*cdf(3)[:,:,:,None]+126*selected
    def report(name,values,count,score,cost):
        print(name,*values,int(count),f'{score*1.e-13:.10g}',f'{cost*1.e-6:.7f}',f'{score*1.e-7/cost:.10g}')
    results=[]
    for i in range(13):
        cc=569+i
        idx=(i,*np.unravel_index(np.argmax(mass[i]/total[i]),shape[1:]))
        report('cascade',low+idx,selected[idx],mass[idx],total[idx])
        scores=np.sort(s[c<=cc])[::-1]
        sums=scores.cumsum()
        cost=255659+20*len(scores)+126*np.arange(1,len(scores)+1)
        j=int(np.argmax(sums/cost))
        report('slide',[cc,0,0,f'{scores[j]:.8f}'],j+1,sums[j],cost[j])
        results.append((sums[j]/cost[j],cc,scores[j]))
    assert list(low+np.unravel_index(np.argmax(mass/total),shape))==[576,534,497,450]
    assert max(results)[1]==572 and round(max(results)[2],2)==2.16
    example=next(v for v in data if v[0]==8769930)
    report('baseline',[569,0,0,0],sum(c<=569),s[c<=569].sum(),1238260.)
    print('# h16:',*example[:5],f'{example[-1]:.12g}')
if __name__=='__main__':optimize()
