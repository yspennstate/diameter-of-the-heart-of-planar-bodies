# Remark 5.2: diameter, minimal width and chord midpoints of the hexagons, in floating point
from math import *
E=lambda s:(cos(radians(s)),sin(radians(s)))
add=lambda a,b:(a[0]+b[0],a[1]+b[1])
X,Y=E(12); z1=(0,Y); z2=(X,0); T=add(z1,E(48))
print(abs(T[0]-add(z2,E(108))[0])+abs(T[1]-add(z2,E(108))[1]))
for d in (0,1e-2,1e-4,1e-6):
    B=add(T,E(252)); B=(B[0],B[1]+d)
    V=[z1,B,z2,add(z1,E(24)),T,add(z2,E(138))]
    n=len(V); cr=[(V[(i+1)%n][0]-V[i][0])*(V[(i+2)%n][1]-V[(i+1)%n][1])-(V[(i+1)%n][1]-V[i][1])*(V[(i+2)%n][0]-V[(i+1)%n][0]) for i in range(n)]
    D=max(dist(a,b) for a in V for b in V); M=9
    for i in range(n):
        a,b=V[i],V[(i+1)%n]; l=dist(a,b); u=((b[1]-a[1])/l,(a[0]-b[0])/l); h=[v[0]*u[0]+v[1]*u[1] for v in V]; M=min(M,max(h)-min(h))
    C=V[3]; xr=z2[0]+(C[0]-z2[0])*Y/C[1]
    print(d,'convex',min(cr)>0,'D',D,'M/D',M/D,'cos18',cos(radians(18)),'midpoint gap',X-xr/2)
