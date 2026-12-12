import botany
from math import *
import random
def build(g,kind,seed,lod):
    rng=random.Random(982+seed);u=rng.uniform;ch=rng.choice
    bark=g.mat('树皮','#665343')
    palm=g.mat('棕榈干','#988469')
    whites=bark
    colors=['#254529','#3c6428','#567832','#789334','#9ba93c','#2e5225','#495a23'] if seed%2==0 else ['#233f2a','#34552b','#40652d','#628039','#87a846','#1c4225','#566f32']
    if kind=='flower':colors=['#682d3a','#b5485b','#d65676','#ec81a4','#ffc2cc','#34552b','#83294d']
    leaves=[g.mat('叶片·'+v,v) for v in colors]
    def branch(a,b,r,r2,ma=bark,n=6):g.cyl(a,b,r,ma,n,r2)
    # normalized ten metre saplings
    if kind=='grove':
        branch((0,0,0),(.32,0,5.62),.35,.17,bark,5)
        g.ball((0,0,6.4),(3.87,3.47,3.385),leaves[1],n=6)
        for j in range(8):
            a=2.398*j
            g.ball((2.64*cos(a),2.7*sin(a),u(5.4,8.2)),(u(1.8,2.34),2.28,u(1.74,2.53)),ch(leaves[:4]),n=5)
        for j in range(18):
            a=2.398*j+u(-.4,.4)
            d=u(2.46,3.86) if j<12 else u(.48,2.52)
            z=u(5.49,7.94) if j<12 else u(8.15,9.21)
            x,y=d*cos(a),d*sin(a)
            v=[(x+u(.75,1.56)*cos(a+i*tau/5),y+u(.75,1.56)*sin(a+i*tau/5),z+u(-.36,.36)) for i in range(5)]
            v.extend([(x-.27,y+.38,z-1.28),(x+.27,y-.31,z+u(.74,1.38))])
            for i in range(5):
                g.face([v[(i+1)%5],v[i],v[5]],ch(leaves[:3]))
                g.face([v[i],v[(i+1)%5],v[6]],ch(leaves[1:4]))
        return
    if kind=='palm':
        p=(0,0,0)
        for i in range(12):
            q=(.24*sin(.34*i),-.024*i,.701*(i+1))
            branch(p,q,.155+.053*(i==0),.146,whites if i<0 else palm,9)
            if lod==0:branch(q,(q[0],q[1],q[2]+.053),.16,.157,bark,9)
            p=q
        for j in range(23):
            a=j*2.399; slope=j*.127-.78
            L=u(2.52,3.47);dx,dy=cos(a),sin(a)
            def pt(t,k=0):
                s=max(0,sin(t*pi))**.58
                d=L*(cos(slope*.68)*t+.154*abs(k)*s)
                return p[0]+dx*d-k*dy*s*.53,p[1]+dy*d+k*dx*s*.53,p[2]+L*(sin(slope)*t-.67*t*t)-abs(k)*s*.41
            if lod<2:
                for i in range(5):branch(pt(i/5),pt((i+1)/5),.044,.031,leaves[3],4)
            n=[43,15,4][lod]
            for i in range(n):
                t=i/n
                for k in [-1,1]:
                    f=k*u(.71,1.24)
                    g.face([pt(t),pt(t+u(.04,.38)/n,f),pt(t+u(.42,.81)/n,f*.91),pt(t+1/n)],ch(leaves[1:5]) if j>13 else ch(leaves[:3]))
        return
    bush=kind=='bush'
    o=(0,0,0);p=(u(-.39,.39),u(-.39,.39),3.42 if not bush else 1)
    if not bush:
        botany.trunk(g,p,seed,lod,bark)
    def clump(x,y,z,w):
        index=int(u(1,3.8))
        if lod==2:
            g.ball((x,y,z),(w*.92,w*.92,.74*w),leaves[index],n=5)
            for i in range(14):
                a=i*2.399;t=u(-.62,.76);dx=cos(a)*w;dy=sin(a)*w
                k=sqrt(1-t*t)
                X=x+k*dx*.73;Y=y+k*dy*.73;Z=z+t*w*.77
                g.face([(X-.31*dx-.28*dy,Y-.31*dy+.28*dx,Z-.27*w),(X+.29*dx-.14*dy,Y+.29*dy+.14*dx,Z-.05*w),(X+.18*dx+.36*dy,Y+.18*dy-.36*dx,Z+.06*w),(X-.08*dx+.09*dy,Y-.08*dy-.09*dx,Z+.334*w)],ch(leaves[:5]))
            return
        count=(553 if not bush else 132) if lod==0 else 147
        for j in range(count):
            a=u(0,6.283);t=u(-1,1);s=sqrt(1-t*t);d=w*rng.random()**.36
            X=x+d*cos(a)*s;Y=y+d*sin(a)*s;Z=z+d*t*.79
            l=w*((u(.058,.129) if not bush else u(.056,.146)) if lod==0 else u(.136,.285))
            a+=u(-1.6,1.6);v=u(-.8,.65);wid=l*u(.33,.625)
            dx,dy=l*cos(a),l*sin(a);vx,vy=-sin(a)*wid,cos(a)*wid
            k=min(4,max(0,int(index+u(-1.35,1.3)+t*1.56)))
            if rng.random()<.11:k=ch((5,6))
            if not bush:
                rr=.17*sin(a*5+Z*2)+.075*sin(a*14+Y)
                X+=rr;Z+=.7*rr;Y+=.16*sin(a*3+X)
                if lod==0 and j%8==1:
                    X+=(X-x)*.19;Y+=(Y-y)*.19;Z+=(Z-z)*.19
            if lod==0:
                botany.leaf(g,X,Y,Z,dx,dy,vx,vy,v*l,l,leaves[k])
                if kind=='flower' and j%14==1:
                    for b in range(5):
                        ca,sa=cos(b*1.257),sin(b*1.257)
                        g.face([(X,Y,Z),(X+.052*ca-.05*sa,Y+.052*sa+.05*ca,Z+.027),(X+.109*ca,Y+.109*sa,Z+.058),(X+.05*ca+.04*sa,Y+.05*sa-.04*ca,Z+.046)],leaves[3+b%2])
                continue
            g.face([(X-dx,Y-dy,Z-v*l),(X+vx,Y+vy,Z+.09*l),(X+dx,Y+dy,Z+v*l),(X-vx,Y-vy,Z-.19*l)],leaves[k])
    N=10 if bush else 12
    for i in range(N):
        a=i*2.4+u(-.29,.29);h=i/N
        L=(1.09+3.23*sqrt(1-h))*u(.74,1.18)
        q=(cos(a)*L*.54,sin(a)*L*.54,(1.6 if bush else 4.28)+h*2.86)
        end=(cos(a)*L,sin(a)*L,(3 if bush else 5.93)+h*(5 if bush else 3)+u(-.5,.4))
        start=tuple(p[k]*rng.uniform(.75,1.03) if k==2 else p[k] for k in range(3))
        start=(start[2]/p[2]*p[0],start[2]/p[2]*p[1],start[2])
        if bush:start=(0,0,.02)
        m=(q[0]*.53+u(-.35,.35),q[1]*.53+u(-.35,.35),q[2]*.54+start[2]*.46+u(-.35,.2))
        branch(start,m,.144,.098);branch(m,q,.098,.062);branch(q,end,.062,.016)
        if lod==0 and not bush and i in (0,2,5) and kind=='tree':
            botany.pendant(g,*q,i+seed*12,bark)
        clump(*end,u(1.66,2.44) if not bush else u(2.7,3.86))
        if lod<2:
            for j in range(2):
                t=a+(-1 if j==0 else 1)*u(.25,.6)
                B=(cos(t)*L*.81,sin(t)*L*.81,end[2]+u(-1,.76))
                branch(q,B,.047,.018,bark,5)
                if lod==0 and not bush:
                    for k in range(7):
                        f=k/8.;s=tuple(B[n]*f+q[n]*(1-f) for n in range(3))
                        w=(s[0]+u(-1.06,1.06),s[1]+u(-1.06,1.06),s[2]+u(.36,1.42))
                        branch(s,w,.027,.007,bark,4)
                clump(*B,u(1.18,1.87) if not bush else 2.94)
    clump(0,0,8.86 if not bush else 7.92,2.09 if not bush else 3.1)
