from r37_cosine import B,y,Q,P,json,Path
assert B<Q('.949792') and sum(map(abs,y))*16/P<Q('10625.45') and y[0]*16/(20*P)<Q('97.25')
for tag,z in json.load(open(Path(__file__).with_name('r37_repairings.json'))).items():
 U=L=0
 for i,w in zip(range(6,10),(1287,1617,2002,2457)):
  a,b,s=z[str(i)]['hist']
  def power(h,k):return sum(v*j**k for j,v in enumerate(h))
  co=Q(w,sum(s)*7363)
  u=2*(power(a,2)+power(b,2))-power(s,2)
  U+=co*u
  L+=co*(Q(8*(power(a,4)+power(b,4))-power(s,4),7)-u)
 for m,eps,cut in [(32,280,'4.00424'),(64,320,'4.37529'),(128,330,'4.46805')]:
  lo=U-10*L/(3*m*m)
  hi=Q('.949792')+Q('10625.45')*eps/10**6
  assert lo>Q(cut)>hi
  print(tag,m,float(U),float(L),float(lo),float(hi),float((lo-hi)/Q('97.25')))
