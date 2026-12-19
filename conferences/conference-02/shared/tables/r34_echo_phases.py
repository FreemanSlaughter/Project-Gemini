"""Exact small phase checks for the fixed-gap lower bound."""
import sys
rows=[
 [(1,3),(-2,-2)],
 [(62,79),(-20,-92),(-90,42)],
 [(18,-98),(-92,-35),(-51,88),(79,67)],
 [(8070,5905),(-1040,-10399),(4181,9694),(-6176,-7740),(-8743,3254)],
 [(12,99),(87,48),(-99,-25),(-76,-67),(57,-85),(-38,91)]
]
if '--red' in sys.argv:
    rows[0][1]=(-2,2)
for m,row in enumerate(rows,2):
    v=[(1,0)]*m
    for j in range(1,2*m+1):
        v=[(x*a-y*b,x*b+y*a) for (x,y),(a,b) in zip(v,row)]
        X,Y=map(sum,zip(*v))
        assert X<0 and 4*abs(Y)<-5*j*X,(m,j,X,Y)
    print(m,2*m,'powers passed')
