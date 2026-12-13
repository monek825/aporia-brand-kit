# Aporia A. Module g = gap = 1. Slants +-63.43deg (rise 2 : run 1). Bar 2 thick, leg 2 thick (perpendicular).
# Radii: every round corner 1, outer sweep 2 (= stroke), acute tips .25, corners at the cut 0.
from math import sqrt, acos, tan
k=0.5; s=2/sqrt(5)               # run per rise; sin of slant angle
w=2/s                            # leg width horizontal (=sqrt5)
H=6; xR=8                         # right edge line x = xR - k*y (bar end + small piece edge, one line)
ri, rs = 1, 1
# small piece's corner circle (r 1) sits exactly 1 gap off the leg edge; its top is 1 gap under the bar
scy=3-rs; scx=w+k*scy+(rs+1)/s
xb=scx+k*scy-rs/s; cx,cy=scx,scy
big=[((0,0),.25),((w,0),1),((w+4*k,4),ri),((xR-4*k,4),0),((xR-6*k,6),1),((6*k,6),2)]
small=[((xb,0),1),((xR,0),.25),((xR-3*k,3),0),((xb-3*k,3),rs)]
S=40
P=lambda x,y:f"{x*S:.2f} {(H-y)*S:.2f}"
def path(poly):
    n=len(poly);o=[]
    for i,(V,r) in enumerate(poly):
        A=poly[i-1][0];B=poly[(i+1)%n][0]
        ua=(A[0]-V[0],A[1]-V[1]);la=sqrt(ua[0]**2+ua[1]**2);ua=(ua[0]/la,ua[1]/la)
        ub=(B[0]-V[0],B[1]-V[1]);lb=sqrt(ub[0]**2+ub[1]**2);ub=(ub[0]/lb,ub[1]/lb)
        if r==0: o.append(("M" if i==0 else "L")+P(*V));continue
        t=r/tan(acos(ua[0]*ub[0]+ua[1]*ub[1])/2)
        assert t<la/2+1e-6 or t<lb, (V,t)
        p1=(V[0]+ua[0]*t,V[1]+ua[1]*t);p2=(V[0]+ub[0]*t,V[1]+ub[1]*t)
        sw=1 if ua[0]*ub[1]-ua[1]*ub[0]>0 else 0
        o.append(("M" if i==0 else "L")+P(*p1)+f"A{r*S:.2f} {r*S:.2f} 0 0 {sw} "+P(*p2))
    return "".join(o)+"Z"
b,sm=path(big),path(small)
print("centre",round(cx,3),cy,"xb",round(xb,3),"W",xR,"H",H)
open('mark.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {xR*S} {H*S}"><path d="{b}"/><path d="{sm}"/></svg>\n')
