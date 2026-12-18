"""Companion for r23_cubic.cpp. Run beside r23_palette.py and r23_palette.json.
Optional --generate writes the numerical certificate. Default replays it.
"""
from pathlib import Path
import json,sys
from r23_palette import check,prime,sign,test,row
root=Path(__file__).resolve().parent
target=root/'r23_cubic.json'
pool=json.loads((root/'r23_palette.json').read_text())['pool89']
check(pool==list(map(int,(root/'r23_cubic.cpp').read_text().split('int T[]={')[1].split('};')[0].split(','))))
N=89
A=2*N*(N-1)*(N-2)
B=3*N*(N-1)+11*N*N+400*N
def gate(s):return (11*N-900)*s*s-A*s-B
check(gate(17250)<0<gate(17251) and 158*17251>A)
summary=dict(A=A,B=B,gate=gate(17251),red_gate=gate(17250),top=17251**2,
             count_cpp=8064247,worst_q=286826401,max_translation=3407,
             uniform=510,except3=490,except3_5_13=486)
finite={}
for q in range(5,547,4):
    if not prime(q):continue
    for e in (1,-1):
        d={ (5,-1):490,(13,-1):488 }.get((q,e),486)
        S=sign(q,e)
        t=test(q,S,d)
        row(q,S,t,d)
        if d>486:check(not test(q,S,d-1))
        finite[f'{q}_{e}']=t
summary['n_small']=len(finite)
q=summary['worst_q']
check(prime(q) and q%4==1)
seen=set()
for a in range(1,3408):
    v=[pow(a+t,(q-1)//2,q) for t in pool]
    for e in (1,-1):
        if v.count(e%q)>=50:seen.add(e)
    if a==3406:check(len(seen)<2)
check(len(seen)==2)
data=dict(tier='Finite verification',framework='Prescribed Legendre signs, 50 shifts. Large-q extension uses Hasse and fixed-modulus BV.',
          rationals={k:dict(num=x,den=1) for k,x in summary.items()},finite=finite)
if sys.argv[1:]==['--generate']:target.write_text(json.dumps(data,indent=1)+'\n')
check(data==json.loads(target.read_text()))
print(summary)
