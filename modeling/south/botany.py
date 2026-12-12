from math import *
from random import Random
def trunk(g,top,seed,lod,wood):
    r=Random(157+seed)
    rough=g.mat("树皮 · 湿褐","#463d31")
    n=22 if lod==0 else 10 if lod==1 else 6
    phase=r.random()*pi
    rings=[(-.08,.41),(.06,.389),(.22,.326),(.46,.278),(.85,.228),(1.42,.209),(2.08,.204),(2.56,.231),(2.93,.196),(3.27,.14),(3.53,.08)]
    if lod:rings=rings[::2]
    def base(z):
        k=z/top[2]
        return top[0]*k+.057*sin(k*6),top[1]*k-.059*sin(k*6),z
    verts=[];faces=[]
    for j,(z,w) in enumerate(rings):
        x,y,_=base(z)
        for i in range(n):
            a=tau*i/n
            d=w*(1+.08*sin(a*3+z*.55)+.11*cos(a*6+phase+z*.6)+r.uniform(-.036,.036))
            verts.append((x+d*cos(a),y+d*sin(a),z))
            if j:
                k=n*j+i;l=n*j+(i+1)%n
                faces.append((k-n,l-n,l,k))
    faces.append(tuple(range(len(verts)-n,len(verts))))
    g.mesh(verts,faces,wood)
    if lod:return
    for i in range(7):
        a=tau*i/7+r.uniform(-.2,.2)
        length=r.uniform(.62,1.05);bend=r.uniform(-.36,.36)
        v=[];f=[]
        for j,(d,w,z) in enumerate([(.10,.126,.84),(.228,.112,.43),(.34,.103,.249),(.51,.077,.126),(.72,.059,.085),(1,.022,-.024)]):
            b=a+bend*d+.055*sin(8*d)
            x,y=d*length*cos(b),d*length*sin(b)
            for k in range(7):
                q=k*pi/6
                v.append((x-w*cos(q)*sin(b),y+w*cos(q)*cos(b),-.056+(z+.056)*sin(q)))
                if j and k:
                    h=j*7+k;f.append((h-8,h-1,h,h-7))
        g.mesh(v,f,wood)
    for j in range(10):
        a=r.random()*tau
        p=None
        for k in range(7):
            z=.14+.42*k;x,y,_=base(z);b=a+.07*sin(3*z+a)
            d=[.32,.249,.221,.211,.217,.211,.224][k]
            q=(x+d*cos(b),y+d*sin(b),z)
            if p:g.cyl(p,q,.015,rough if j%3==1 else wood,5,.022)
            p=q

def leaf(g,x,y,z,dx,dy,vx,vy,dz,l,m):
    # five-edge leaf folded around the midrib
    g.mesh([(x-dx,y-dy,z-dz),(x+vx-.18*dx,y+vy-.18*dy,z-.18*dz-.13*l),
           (x+.73*vx+.48*dx,y+.73*vy+.48*dy,z+.48*dz-.21*l),
           (x+dx,y+dy,z+dz-.17*l),(x-vx+.06*dx,y-vy+.06*dy,z+.06*dz-.16*l),
           (x+.01*dx,y+.01*dy,z+.06*l)],[(0,1,5),(1,2,5),(2,3,5),(3,4,5),(4,0,5)],m)
def pendant(g,x,y,z,seed,mat):
    r=Random(seed);c=r.uniform(1.37,2.68)
    for i in range(r.randrange(3,7)):
        p=(x,y,z);l=r.uniform(.34,1)*c
        for j in range(1,5):
            q=(x+.064*sin(3*j+i)+.034*i,y+.047*cos(j*2+i),z-j*l*.25)
            g.cyl(p,q,.0125-.002*j,mat,4,.011-.002*j);p=q
